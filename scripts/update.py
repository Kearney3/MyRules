"""Fetch immutable upstream snapshots, validate everything before writing."""
import hashlib
import ipaddress
import json
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import downloads
import firefly
from profiles import CUSTOM, profiles

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [('Loyalsoldier/surge-rules', 'release'), ('privacy-protection-tools/anti-AD', 'master'),
           ('MetaCubeX/meta-rules-dat', 'meta'), ('easylist/easylist', 'master'),
           ('LM-Firefly/Rules', 'master'), ('SukkaW/Surge', 'master')]
MUSIC_FILE = 'Domestic-Services/NeteaseMusic.list'
DOWNLOAD_FILES = {'sukka-software': ('Source/domainset/download.conf', 28),
                  'sukka-domestic': ('Source/domainset/domestic_cdn_download.conf', 12)}
FILES = {**DOWNLOAD_FILES, 'netease-music': (MUSIC_FILE, 7), 'netease-music-ip': (MUSIC_FILE, 20),
         'privacy': ('easyprivacy/easyprivacy_trackingservers_general.txt', 300),
         'private': ('private.txt', 60), 'china': ('direct.txt', 60000),
         'global': ('proxy.txt', 15000), 'china-ip': ('cncidr.txt', 3000),
         'telegram-ip': ('telegramcidr.txt', 8), 'ads': ('anti-ad-surge.txt', 60000)}
GEOSITES = {'onedrive': 7, 'github': 30, 'microsoft': 400, 'apple': 900, 'youtube': 90,
            'spotify': 14, 'netflix': 14, 'telegram': 10, 'google': 450,
            'tiktok': 20, 'disney': 100, 'bilibili': 25, 'speedtest': 10, 'category-games': 600}
# Reuse the same pinned snapshot for standalone services and aggregate routes.
BUNDLES = {
    'download': tuple(DOWNLOAD_FILES),
    'game-download': ('category-game-platforms-download',),
    'games-cn': ('category-games-cn', 'category-games@cn', 'category-games'),
    'ai': ('openai', 'anthropic', 'google-gemini', 'perplexity', 'xai'),
    'chat': ('telegram', 'whatsapp', 'signal', 'discord'),
    'china-media': ('bilibili', 'iqiyi', 'youku', 'douyu', 'huya', 'netease-music'),
    'media': ('youtube', 'netflix', 'spotify', 'disney', 'tiktok', 'hulu', 'hbo', 'primevideo'),
}
COMPONENTS = {'category-game-platforms-download': 250, 'category-games-cn': 180,
              'category-games@cn': 15, 'openai': 15, 'anthropic': 10, 'google-gemini': 25, 'perplexity': 2, 'xai': 2,
              'whatsapp': 6, 'signal': 4, 'discord': 15, 'iqiyi': 10, 'youku': 15,
              'douyu': 3, 'huya': 1, 'hulu': 20, 'hbo': 30, 'primevideo': 10}
GEOSITES.update(COMPONENTS)
FILES.update({k: (f'geo/geosite/{k}.list', minimum) for k, minimum in GEOSITES.items()})
# Only the domain half is merged. IP providers need their own behavior and no-resolve.
BUNDLE_ONLY = set(COMPONENTS) | set(DOWNLOAD_FILES) | {'netease-music'}
LOCAL = {
    # Dedicated patch/content endpoints only. Never group a whole shared CDN here.
    'game-download': ('steamcontent.com steamcontent.tnkjmec.com content.steampowered.com '
                      'content-origin.steampowered.com client-update.queniuqe.com '
                      'client-update.akamai.steamstatic.com client-update.steamstatic.com '
                      'dl.steam.ksyna.com st.dl.pinyuncloud.com steam.apac.qtlglb.com '
                      'steam.cdn.on.net steam.cdn.orcon.net.nz steam.cdn.slingshot.co.nz steam.cdn.webra.ru '
                      'content.steamchina.com wmsjsteam.com download.epicgames.com '
                      'download.xbox.com packagespc.xboxlive.com cdn.blizzard.com dist.blizzard.com '
                      'dyn.riotcdn.net riotgamespatcher-a.akamaihd.net cdn-patch.swtor.com '
                      'download.dm.origin.com cdn.wup.shop.nintendo.net cdn.nintendo.net '
                      'autopatchcn.yuanshen.com autopatchcn.bhsr.com autopatchcn.juequling.com '
                      'autopatchcn.bh3.com autopatchhk.yuanshen.com autopatchos.starrails.com '
                      'gdl.netease.com'),
    'games-cn': ('battlenet.com.cn blizzard.cn blizzardgames.cn blzstatic.cn bnet.163.com '
                 'wowchina.com mihoyocloud.com biligame.cn game.qq.com lol.qq.com cf.qq.com '
                 'pvp.qq.com dnf.qq.com speed.qq.com wegame.qq.com game.163.com'),
    'privacy-extra': ('google-analytics.com analytics.google.com app-measurement.com '
                      'analytics.facebook.com analytics.tiktok.com api.mixpanel.com '
                      'api-js.mixpanel.com api.segment.io cdn.segment.com stats.g.doubleclick.net '
                      'hm.baidu.com hmma.baidu.com cnzz.com w.cnzz.com log.umeng.com '
                      'alog.umeng.com ulogs.umeng.com tracking.miui.com data.mistat.xiaomi.com'),
    'hijack': ('17gouwuba.com 186078.com 189zj.cn 285680.com 4009997658.com 4336wang.cn '
               '51chumoping.com 51mld.cn 51mypc.cn 58mingri.cn 58mingtian.cn 6d63d3.com '
               '91veg.com 9s6q.cn gouwubang.com cishantao.com ishop789.com pinzhitmall.com '
               'qutaobi.com taoggou.com tcxshop.com tt114.net urlaw.cn urlet.cn yitaopt.com'),
    'httpdns': ('httpdns-api.aliyuncs.com httpdns-sc.aliyuncs.com httpdns.alicdn.com '
                'httpdns.bilivideo.com httpdns.c.cdnhwc2.com httpdns.meituan.com '
                'httpdns.music.163.com httpdns.n.netease.com httpdns-sdk.n.netease.com '
                'music.httpdns.c.163.com lofter.httpdns.c.163.com httpdns.volcengineapi.com '
                'httpdns.push.oppomobile.com httpdns.ocloud.oppomobile.com httpdns.browser.miui.com '
                'httpdns.baidu.com httpdns.baidubce.com httpsdns.baidu.com httpdns.pro '
                'httpdns.bcelive.com dns.jd.com dns.weibo.cn dns.weixin.qq.com '
                'dns.weixin.qq.com.cn aedns.weixin.qq.com'),
    'httpdns-ip': '119.29.29.98/32 119.29.29.99/32 203.107.1.1/32 203.107.1.33/32',

    # Local supplements are dedicated endpoints, not whole vendor domains.
    'download': (
        'swdownload.apple.com swscan.apple.com gdmf.apple.com osrecovery.apple.com '
        'swcdn.apple.com swdist.apple.com updates.cdn-apple.com updates-http.cdn-apple.com '
        'appldnld.apple.com oscdn.apple.com mesu.apple.com iosapps.itunes.apple.com '
        'osxapps.itunes.apple.com download.developer.apple.com '
        'download.microsoft.com windowsupdate.com windowsupdate.microsoft.com '
        'delivery.mp.microsoft.com dl.delivery.mp.microsoft.com download.windowsupdate.com '
        'officecdn.microsoft.com.edgesuite.net officecdn.microsoft.com officecdnmac.microsoft.com '
        'msedge.sf.dl.delivery.mp.microsoft.com msedge.b.tlu.dl.delivery.mp.microsoft.com '
        'msedge.api.cdp.microsoft.com update.microsoft.com definitionupdates.microsoft.com '
        'download.sysinternals.com vscode.download.prss.microsoft.com '
        'dl.google.com dl.l.google.com dl-ssl.google.com gvt1.com gvt1-cn.com '
        'ota.googlezip.net ota-cache1.googlezip.net update.googleapis.com '
        'download.nvidia.com download.nvidia.cn download.amd.com drivers.amd.com '
        'drivers.amd.com.edgesuite.net downloadmirror.intel.com download.lenovo.com '
        'downloads.dell.com dl.dell.com ftp.hp.com dlcdnets.asus.com dlcdnet.asus.com '
        'download.msi.com download.gigabyte.com '
        'download.mozilla.org download-installer.cdn.mozilla.net archive.mozilla.org '
        'download-origin.cdn.mozilla.net download.adobe.com armdl.adobe.com '
        'ardownload2.adobe.com download.opera.com autoupdate.opera.com '
        'get.videolan.org download.videolan.org downloads.videolan.org '
        'releases.ubuntu.com archive.ubuntu.com deb.debian.org mirrors.tuna.tsinghua.edu.cn '
        'mirrors.ustc.edu.cn mirrors.aliyun.com mirrors.cloud.tencent.com '
        'bigota.d.miui.com hugeota.d.miui.com update.miui.com fota-cloud-dn.ospserver.net'),
    'china-media': ('b22.top v.qq.com video.qq.com v.smtcdns.com video.gtimg.com vv.video.qq.com '
                    'wetv.vip mgtv.com hunantv.com hitv.com y.qq.com '
                    'music.qq.com qqmusic.qq.com kugou.com kuwo.cn ximalaya.com huyacdn.com '
                    'cctv.com cntv.cn yangshipin.cn cctvpic.com tv.sohu.com pptv.com le.com'),
    'ai': 'generativelanguage.googleapis.com',
    'lan-ip': '10.0.0.0/8 100.64.0.0/10 127.0.0.0/8 169.254.0.0/16 172.16.0.0/12 192.168.0.0/16 ::1/128 fc00::/7 fe80::/10'
}


def fetch(url, api=False):
    cmd = ['curl', '-fsSL', '--retry', '3', '--max-time', '90', '--max-filesize', '16000000']
    if api and os.getenv('GH_TOKEN'):
        cmd += ['-H', 'Authorization: Bearer ' + os.environ['GH_TOKEN']]
    return subprocess.check_output(cmd + [url]).decode()


def revision(source):
    repo, branch = source
    sha = json.loads(fetch(f'https://api.github.com/repos/{repo}/commits/{branch}', True))['sha']
    if not re.fullmatch('[0-9a-f]{40}(?:[0-9a-f]{24})?', sha):
        raise ValueError(repo)
    return sha


def music_parts(raw):
    """Split LM-Firefly's mixed list without making shared NetEase services media."""
    domains, networks = [], []
    for row in raw.lstrip('\ufeff').splitlines():
        row = row.strip()
        if not row or row.startswith(('#', 'USER-AGENT,')):
            continue
        kind, value = row.split(',', 1)
        if kind in ('DOMAIN', 'DOMAIN-SUFFIX'):
            value = value.lower()
            if not re.fullmatch(r'[a-z0-9_-]+(?:\.[a-z0-9_-]+)+', value):
                raise ValueError(row)
            if value in {'163yun.com', 'hz.netease.com', 'mam.netease.com', 'yun-app.net'}:
                continue
            if value in {'163.com', '126.com', '126.net', 'netease.com', 'ourdvs.com', '163jiasu.com'}:
                raise ValueError(row)
            domains.append(('.' if kind == 'DOMAIN-SUFFIX' else '') + value)
        elif kind in ('IP-CIDR', 'IP-CIDR6'):
            net = ipaddress.ip_network(value.removesuffix(',no-resolve'))
            if not net.is_global or net.is_multicast or net.num_addresses > 2:
                raise ValueError(row)
            networks.append(f'{kind},{net}')
        else:
            raise ValueError(row)
    return {'netease-music': '\n'.join(domains), 'netease-music-ip': '\n'.join(networks)}


def parse(name, raw):
    result = {}
    lines = downloads.select(raw) if name in DOWNLOAD_FILES else raw.splitlines()
    for line in lines:
        if not line or line.startswith('#'):
            continue
        if name.endswith('-ip'):
            net = ipaddress.ip_network(line.split(',')[-1])
            kind = 'IP-CIDR' if net.version == 4 else 'IP-CIDR6'
            if net.prefixlen < 6 or (name in FILES and line != f'{kind},{net}'):
                raise ValueError(line)
            item = str(net)
        else:
            if name == 'privacy':
                # Only unconditional domain anchors. Do not broaden path or third-party filters.
                match = re.fullmatch(r'\|\|([a-zA-Z0-9_-]+(?:\.[a-zA-Z0-9_-]+)+)\^', line)
                if not match:
                    continue
                line = '.' + match[1]
            if name in GEOSITES:
                line = line.removeprefix('+') if line.startswith('+.') else line
            if name == 'ads':
                if not line.startswith('DOMAIN-SUFFIX,'):
                    raise ValueError(line)
                line = '.' + line.split(',', 1)[1]
            kind = 'DOMAIN-SUFFIX' if line.startswith('.') else 'DOMAIN'
            item = line.removeprefix('.').lower()
            if not re.fullmatch(r'[a-z0-9_-]+(?:\.[a-z0-9_-]+)*', item):
                raise ValueError(line)
            if name == 'ads' and '.' not in item:
                raise ValueError(line)
        result[f'{kind},{item}'] = ('+.' if kind == 'DOMAIN-SUFFIX' else '') + item
    return result


# The upstream country lists also contain some international services.
# Keep those and storefront APIs on the normal game route.
GAME_EXCEPTIONS = {
    'games-cn': {'taptap.com', 'bcfmglobal.com', 'tcfmglobal.com', 'proximabeta.com',
                 'gameloop.com', 'midasbuy.com', 'arknights.com'},
    'game-download': {'galaxy-promos.gog.com', 'marketing-sections.gog.com',
                      'recommendations-api.gog.com', 'sections.gog.com'},
}


def game_rules(name, rules):
    filtered = {}
    excluded = GAME_EXCEPTIONS[name]
    suffixes = {v[2:] for v in rules.values() if v.startswith('+.')} - excluded
    for row, value in rules.items():
        host = value.removeprefix('+.')
        if not firefly.PSL.privatesuffix(host) or host in {
                'qq.com', '163.com', 'netease.com', 'akamaihd.net', 'akamaized.net',
                'cloudfront.net', 'amazonaws.com', 'steampowered.com', 'steamcommunity.com',
                'epicgames.com', 'battle.net', 'playstation.net', 'xboxlive.com', 'hoyoverse.com'}:
            raise ValueError(f'overbroad {name} rule: {host}')
        if host in excluded:
            continue
        # A dedicated download suffix can cover hundreds of per-city cache entries.
        if any(p in suffixes for p in firefly.parents(host) if p != host or value == host):
            continue
        filtered[row] = value
    return filtered


def guard(name, count, previous):
    if count < FILES[name][1] or (previous and not 0.8 * previous <= count <= 1.3 * previous):
        raise ValueError(f'{name}: suspicious size {previous} -> {count}')


def custom_data(folder):
    result = {}
    for name, _ in CUSTOM:
        source = folder / (name[7:] + '.list')
        items = []
        for n, raw in enumerate(source.read_text().splitlines(), 1):
            line = raw.strip()
            if not line or line.startswith('#'):
                continue
            kind, _, domain = line.partition(',')
            domain = domain.strip().lower()
            if kind not in ('DOMAIN', 'DOMAIN-SUFFIX') or not re.fullmatch(
                    r'[a-z0-9_-]+(?:\.[a-z0-9_-]+)+', domain):
                raise ValueError(f'{source.name}:{n}: expected DOMAIN or DOMAIN-SUFFIX and a domain')
            items.append(('.' if kind == 'DOMAIN-SUFFIX' else '') + domain)
        # A reserved non-resolving name keeps empty remote sets loadable on all clients.
        result[name] = '\n'.join(items or [f'{name}.myrules.invalid'])
    return result


def build(*, feeds=firefly.FEEDS):
    manifest = ROOT / 'rules/manifest.json'
    old = json.loads(manifest.read_text()) if manifest.exists() else {}
    with ThreadPoolExecutor(6) as pool:
        refs = list(pool.map(revision, SOURCES))
        extra = pool.submit(firefly.snapshot, refs[4], feeds)
        urls = {}
        for name, (filename, _) in FILES.items():
            i = 2 if name in GEOSITES else {'ads': 1, 'privacy': 3, 'netease-music': 4,
                                             'netease-music-ip': 4}.get(name, 0)
            if name in DOWNLOAD_FILES:
                i = 5
            urls[name] = f'https://raw.githubusercontent.com/{SOURCES[i][0]}/{refs[i]}/{filename}'
        # Both NetEase outputs must use exactly the same bytes and provenance.
        unique = list(dict.fromkeys(urls.values()))
        snapshots = dict(zip(unique, pool.map(fetch, unique)))
        data = {name: snapshots[url] for name, url in urls.items()}
    music = music_parts(data['netease-music']) if 'netease-music' in data else {}
    for name, words in LOCAL.items():
        data[name] = '\n'.join(('' if name.endswith('-ip') else '.') + w for w in words.split())
    data.update(custom_data(ROOT / 'custom'))
    output = profiles()
    meta = {}
    parsed = {}
    for name, raw in data.items():
        rules = parsed[name] = parse(name, music.get(name, raw))
        if name in FILES:
            previous = old.get(name, {})
            guard(name, len(rules), previous.get('base_count', previous.get('count')))
    for name, parts in BUNDLES.items():
        rules = parsed.setdefault(name, {})
        for part in parts:
            if name == 'games-cn' and part == 'category-games':
                # Some Chinese game sites only appear in the general catalog.
                rules.update((row, v) for row, v in parsed[part].items() if v.endswith('.cn'))
            else:
                rules.update(parsed[part])
        if name in GAME_EXCEPTIONS:
            parsed[name] = game_rules(name, rules)
        elif name == 'download':
            suffixes = {v[2:] for v in rules.values() if v.startswith('+.')}
            parsed[name] = {row: v for row, v in rules.items()
                            if not any(p in suffixes for p in firefly.parents(v.removeprefix('+.'))
                                       if v != '+.' + p)}
    base_counts = {name: len(rows) for name, rows in parsed.items()}
    additions = firefly.merge(parsed, feeds, extra.result(), refs[4], old)
    for name, rules in parsed.items():
        if name in BUNDLE_ONLY:
            continue
        raw = data.get(name, '')
        meta[name] = dict(source=urls.get(name, f'custom/{name[7:]}.list' if name.startswith('custom-') else 'scripts/update.py'), count=len(rules),
                          sha256=hashlib.sha256(raw.encode()).hexdigest())
        if name in BUNDLES:
            sources = {}
            for part in BUNDLES[name]:
                source = dict(source=urls[part], count=base_counts[part],
                              sha256=hashlib.sha256(data[part].encode()).hexdigest())
                previous = old.get(name, {}).get('sources', {}).get(part, {})
                guard(part, source['count'], previous.get('count'))
                sources[part] = source
            meta[name] = dict(sources=sources, count=len(rules),
                              sha256=hashlib.sha256('\n'.join(rules).encode()).hexdigest())
            if raw:
                meta[name]['supplement'] = 'scripts/update.py'
        if name in additions:
            meta[name].update(additions[name])
            meta[name]['merged_sha256'] = hashlib.sha256('\n'.join(rules).encode()).hexdigest()
        output[f'rules/list/{name}.list'] = ''.join(x + (',no-resolve' if name.endswith('-ip') else '') + '\n' for x in rules)
        output[f'rules/yaml/{name}.yaml'] = 'payload:\n' + ''.join(f"  - '{x}'\n" for x in rules.values())
        print(name, len(rules))
    output['rules/manifest.json'] = json.dumps(meta, indent=2, sort_keys=True) + '\n'
    for path, content in output.items():
        target = ROOT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)


if __name__ == '__main__':
    build()
