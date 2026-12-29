"""Conservative domain supplements from one pinned LM-Firefly/Rules archive."""
import hashlib
import io
import re
import subprocess
import tarfile

from publicsuffixlist import PublicSuffixList


def paths(folder, names):
    return tuple(f'{folder}/{name}.list' for name in names.split())


# Order matters: specialist lists precede umbrella lists. Keep Copilot with GitHub.
FEEDS = {
    'github': ('PROXY/Github.list',),
    'ai': paths('AI-Oversea', '''AIServices-Oversea Anthropic ByteDanceAIOverseas Cerebras
        Comfy Cursor ElevenLabs GoogleDeepMind Groq HuggingFace JetBrainsAI Manus MetaAI
        OpenAI Perplexity Poe Windsurf XAI YouMind'''),
    'youtube': ('Global-Services/YouTube.list',),
    'spotify': ('Global-Services/Spotify.list',),
    'netflix': ('Global-Services/Netflix.list',),
    'telegram': ('PROXY/Telegram.list',),
    'bilibili': ('Domestic-Services/BiliBili.list', 'Global-Services/BiliBiliHMT.list'),
    'disney': ('Global-Services/Disney.list',),
    'tiktok': ('Global-Services/TikTok.list',),
    'speedtest': ('SpeedTest.list',),
    'category-games': ('Game.list',),
    'chat': paths('PROXY', 'Discord Slack'),
    'china-media': paths('Domestic-Services', '''AcFun BaoFengYingYin BesTV CCTV CETV CIBN
        Dandanplay DouYu Funshion HibyMusic HuYa HuaShuTV HunanTV iQIYI Ku6 KuKeMusic
        KuaiShou Kugou&Kuwo LeTV Migu PPTV SMG TaiheMusic XiMaLaYa Youku&Tudou'''),
    'media': ('PROXY/Twitch.list',) + paths('Global-Services', '''AbemaTV All4 AmazonPrimeVideo
        ATTWatchTV Bahamut BBC CBS CWSeed CableTV DAZN Dailymotion Deezer DiscoveryPlus
        Fox FuboTV HBO HamiVideo Hulu ITV JOOX KKBOX LiTV LineTV MOOV MeWatch My5 NBC
        NaverTV Niconico PBS Pandora Qobuz RTHK SkyGO SoundCloud TIDAL TVB TVER VidolTV
        Viki Vimeo ViuTV ZeeTV iQIYI-Intl'''),
    'google': ('PROXY/Google.list',),
    'apple': ('Apple.list',),
    'microsoft': ('Microsoft.list',),
    'china': ('Domestic.list',),
    'global': ('Developer.list',) + paths('PROXY', '''Adobe Amazon Apkpure Atlassian Bitwarden
        Bloomberg DigitalOcean Docker Dropbox Duckduckgo Facebook Gitlab HashiCorp IBM
        Imgur Jetbrains MEGA Mozilla Notion Nvidia Oracle PayPal Pinterest Pixiv Protonmail
        Reddit Salesforce Shopify Snap Stackexchange Twitter Vercel Wikimedia Wordpress
        Yahoo Zendesk Zoho'''),
}

# Shared infrastructure should not acquire an app-specific route.
SHARED = set('''auth0.com stripe.com sentry.io challenges.cloudflare.com cloudflare.com
    statsigapi.net featuregates.org arkoselabs.com datadoghq.com browser-intake-datadoghq.com
    intercom.io optimizely.com kochava.com app-measurement.com amazonaws.com amazon.com
    media-amazon.com ssl-images-amazon.com akamai.net akamaihd.net akamaized.net cloudfront.net
    fastly.net cloudinary.com azureedge.net azurefd.net blob.core.windows.net livekit.cloud
    doubleclick.net adobedtm.com nr-data.net braze.com conviva.com flashtalking.com
    demdex.net newrelic.com vercel.app netlify.app github.io pages.dev workers.dev schema.org localytics.com app-measurement.net
    163yun.com hz.netease.com mam.netease.com yun-app.net'''.split())
IGNORED = {'IP-CIDR', 'IP-CIDR6', 'DOMAIN-KEYWORD', 'DOMAIN-REGEX', 'PROCESS-NAME', 'USER-AGENT'}
PSL = PublicSuffixList(accept_unknown=False)


def snapshot(sha, feeds):
    wanted = {path for paths in feeds.values() for path in paths}
    if not wanted:
        return {}
    url = f'https://codeload.github.com/LM-Firefly/Rules/tar.gz/{sha}'
    data = subprocess.check_output(['curl', '-fsSL', '--max-time', '90', '--retry', '3',
                                    '--max-filesize', '24000000', url])
    files = {}
    # Read only named regular files. Never unpack repo contents onto the runner.
    with tarfile.open(fileobj=io.BytesIO(data), mode='r|gz') as archive:
        for entry in archive:
            path = entry.name.removeprefix(f'Rules-{sha}/')
            if path not in wanted:
                continue
            if not entry.isfile() or entry.size > 4_000_000 or path in files:
                raise ValueError(f'invalid LM-Firefly member: {path}')
            files[path] = archive.extractfile(entry).read()
    if missing := wanted - files.keys():
        raise ValueError(f'missing LM-Firefly lists: {sorted(missing)}')
    return files


def parents(host):
    parts = host.split('.')
    return ('.'.join(parts[i:]) for i in range(len(parts)))


def domains(data, target):
    rules = {}
    section = ''
    for line in data.decode('utf-8-sig').splitlines():
        line = line.strip()
        if line.startswith('##'):
            section = line.lstrip('# >').lower()
        if not line or line.startswith('#'):
            continue
        kind, _, host = line.partition(',')
        if kind in IGNORED:
            continue
        if kind not in ('DOMAIN', 'DOMAIN-SUFFIX') or not host or ',' in host:
            raise ValueError(f'unsupported LM-Firefly rule: {line}')
        host = host.encode('idna').decode('ascii').lower()
        if not re.fullmatch(r'[a-z0-9_-]+(?:\.[a-z0-9_-]+)*', host) or len(host) > 253:
            raise ValueError(f'invalid LM-Firefly domain: {line}')
        if '.' not in host or not PSL.privatesuffix(host) or host.rsplit('.', 1)[1].isdigit():
            continue
        if any(p in SHARED for p in parents(host)):
            continue
        if target == 'apple' and (section == 'beats' or host == 'iphonecase2013.com'):
            continue
        if target == 'google' and section in ('google-ads', 'youtube'):
            continue
        if target == 'tiktok' and (section == 'capcut' or host.startswith('trae-') or
                                    host in {'snssdk.com', 'ipstatp.com', 'sgpstatp.com'}):
            continue
        if target == 'speedtest' and not re.search(r'speedtest|speed-test|ookla|bandwidthtest', host):
            continue
        if target == 'global' and host.endswith('.cn'):
            continue
        rules[f'{kind},{host}'] = ('+.' if kind == 'DOMAIN-SUFFIX' else '') + host
    return rules


def merge(parsed, feeds, files, sha, old):
    """Add unclaimed domains. Never replace an existing specific service route."""
    info = {}
    broad = {'china', 'global'}
    # Match base services before generic regional policies. A new suffix must
    # not capture an existing child of a different specialist policy.
    service = set()
    children = set()
    # Download hosts match first. A child like downloads.cursor.com must not
    # suppress its parent service (cursor.com) during the supplemental merge.
    for name in feeds.keys() | {'onedrive'}:
        if name not in broad:
            service.update(parsed.get(name, {}))
    for row in service:
        children.update(parents(row.split(',')[1]))
    china = parsed.get('china', {})
    cn_parents = {p for row in china for p in parents(row.split(',')[1])}

    def covered(host, rules):
        return 'DOMAIN,' + host in rules or any('DOMAIN-SUFFIX,' + p in rules for p in parents(host))

    for target, paths_ in feeds.items():
        out = parsed[target]
        details = info[target] = {'base_count': len(out), 'firefly': {}}
        for path in paths_:
            raw = files[path]
            batch = domains(raw, target)
            previous = old.get(target, {}).get('firefly', {}).get(path, {}).get('count')
            count = len(batch)
            if not count or (previous and not .8 * previous <= count <= 1.3 * previous):
                raise ValueError(f'{path}: suspicious domain count {previous} -> {count}')
            start = len(out)
            for row, value in batch.items():
                host = value.removeprefix('+.')
                suffix = value.startswith('+.')
                if covered(host, service) or (suffix and host in children):
                    continue
                if target in broad and covered(host, out):
                    continue
                if target == 'china' and covered(host, parsed.get('global', {})):
                    continue
                if target == 'global' and (covered(host, china) or (suffix and host in cn_parents)):
                    continue
                out[row] = value
                if target == 'china':
                    cn_parents.update(parents(host))
                elif target != 'global':
                    service.add(row)
                    children.update(parents(host))
            details['firefly'][path] = {
                'source': f'https://raw.githubusercontent.com/LM-Firefly/Rules/{sha}/{path}',
                'sha256': hashlib.sha256(raw).hexdigest(), 'count': count, 'added': len(out)-start}
    return info
