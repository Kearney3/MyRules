"""Regression checks for service precedence, regional selection and fallback."""
import re
import yaml
from test_support import logical_profiles as profiles
from profiles import ROUTES, MERGE, ICONS
from update import ROOT

download_hosts = {
'下载服务': '''iosapps.itunes.apple.com osxapps.itunes.apple.com iosapps.itunes.g.aaplimg.com updates-http.cdn-apple.com updates.cdn-apple.com swcdn.apple.com swscan.apple.com swdist.apple.com gdmf.apple.com download.developer.apple.com
dl.delivery.mp.microsoft.com tlu.dl.delivery.mp.microsoft.com download.windowsupdate.com update.microsoft.com officecdn.microsoft.com officecdn.microsoft.com.edgesuite.net msedge.sf.dl.delivery.mp.microsoft.com download.visualstudio.microsoft.com edgeupdates.microsoft.com
dl.google.com dl-ssl.google.com dl.l.google.com redirector.gvt1.com r1---sn-a5mekn7r.gvt1.com ota.googlezip.net ota-cache1.googlezip.net update.googleapis.com edgedl.me.gvt1.com
us.download.nvidia.com drivers.amd.com downloadmirror.intel.com dlcdnets.asus.com download.lenovo.com downloads.dell.com download.mozilla.org updates-cdn.bravesoftware.com download.jetbrains.com download.docker.com downloads.slack-edge.com'''.split(),
'苹果服务': 'apps.apple.com appleid.apple.com account.apple.com buy.itunes.apple.com auth.itunes.apple.com entitlements.itunes.apple.com gs.apple.com music.apple.com'.split(),
'微软服务': 'apps.microsoft.com login.live.com login.microsoftonline.com storeedgefd.dsx.mp.microsoft.com displaycatalog.mp.microsoft.com purchase.mp.microsoft.com licensing.mp.microsoft.com'.split(),
'Google': 'play.google.com accounts.google.com pay.google.com payments.google.com oauth2.googleapis.com play.googleapis.com android.apis.google.com android.clients.google.com mail.google.com'.split(),
'GitHub':['github.com','release-assets.githubusercontent.com'],
'通讯':['app.slack.com','discord.com'],
'YouTube':['www.youtube.com','r1.googlevideo.com']}

game_hosts = {
    '大陆': ['www.wegame.com.cn', 'www.mihoyo.com', 'www.kurogame.com', 'www.steamchina.com',
           'www.dungeonkeeper.cn', 'www.battlenet.com.cn', 'www.biligame.com', 'www.taptap.cn', 'www.nintendoswitch.com.cn'],
    '游戏服务': ['store.steampowered.com', 'steamcommunity.com', 'login.steampowered.com',
               'store.epicgames.com', 'www.hoyoverse.com', 'www.kurogames.net', 'www.battle.net',
               'www.dungeonkeeper.com', 'www.playstation.com', 'www.taptap.com', 'recommendations-api.gog.com'],
    '下载服务': ['alibaba.cdn.steampipe.steamcontent.com', 'steampipe.akamaized.net', 'dl.steam.ksyna.com',
               'cdn-ali.content.steamchina.com', 'client-update.queniuqe.com', 'download.epicgames.com',
               'gamedownloads-rockstargames-com.akamaized.net', 'assets1.xboxlive.cn', 'xvcf1.xboxlive.com',
               'gs2.ww.prod.dl.playstation.net', 'autopatchcn.yuanshen.com', 'riotgamespatcher-a.akamaihd.net',
               'blzdist-wow.necdn.leihuo.netease.com', 'us.cdn.blizzard.com', 'download2.epicgames.com'],
}
samples = {**{host:policy for policy, hosts in game_hosts.items() for host in hosts},
           'www.cursor.com':'AI', 'huggingface.co':'AI', 'elevenlabs.io':'AI',
           'api.groq.com':'AI', 'www.miguvideo.com':'国内媒体', 'www.acfun.cn':'国内媒体',
           'www.twitch.tv':'影音', 'player.vimeo.com':'影音', 'www.dazn.com':'影音',
           'tidal.com':'影音', 'www.kkbox.com':'影音', 'abema.tv':'影音', 'slack.com':'通讯',
           'app.slack.com':'通讯', 'githubcopilot.com':'GitHub',
           'onedrive.live.com':'OneDrive','a.1drv.ms':'OneDrive','storage.live.com':'OneDrive',
           'contoso.sharepoint.com':'微软服务','login.microsoftonline.com':'微软服务', 'www.apple.com':'苹果服务',
           'www.icloud.com':'苹果服务', 'www.bilibili.com':'Bilibili', 'v.qq.com':'国内媒体',
           'www.youtube.com':'YouTube', 'r1.googlevideo.com':'YouTube',
           'open.spotify.com':'Spotify', 'www.netflix.com':'Netflix', 't.me':'Telegram',
           'github.com':'GitHub', 'raw.githubusercontent.com':'GitHub', 'demo.github.io':'GitHub', 'www.disneyplus.com':'Disney+',
           'mail.google.com':'Google', 'www.tiktok.com':'TikTok', 'www.speedtest.net':'Speedtest',
           'dl.google.com':'下载服务', 'download.windowsupdate.com':'下载服务',
           'store.steampowered.com':'游戏服务','www.epicgames.com':'游戏服务', 'gemini.google.com':'AI', 'discord.com':'通讯',
           'www.hulu.com':'Disney+', 'www.hbo.com':'影音', 'www.primevideo.com':'影音',
           'www.iqiyi.com':'国内媒体', 'signal.org':'通讯', 'claude.ai':'AI'}
regions = {'香港节点':'HK 01', '台湾节点':'台北 2', '日本节点':'🇯🇵 Tokyo',
           '韩国节点':'首尔 3', '新加坡节点':'SG01', '美国节点':'Los Angeles',
           '英国节点':'London', '大陆节点':'上海 01'}
for filename, body in profiles().items():
    if not filename.endswith('.yaml'):
        continue
    doc = yaml.safe_load(body)
    assert doc['rule-providers']['netease-music-ip']['behavior'] == 'ipcidr'
    assert 'RULE-SET,netease-music-ip,国内媒体,no-resolve' in doc['rules']
    groups = {g['name']:g for g in doc['proxy-groups']}
    for service in set(samples.values()):
        if '/full/' not in filename:
            service = MERGE.get(service, service)
        assert service in groups, service
        assert {'DIRECT', '节点'} <= set(groups[service]['proxies'])
    for k in ('自动选择', '故障转移'):
        pattern = groups[k]['filter']
        assert all(re.search(pattern,n) for n in ['HK01','USA','Russia','VPS 私人','Tokyo','香港 CN2 GIA'])
        assert not any(re.search(pattern,n) for n in ['CN01','上海 01','回国 2','剩余流量 1GB','套餐到期'])
    assert re.search(groups['全部节点']['filter'], '回国 2')
    assert not re.search(groups['全部节点']['filter'], '剩余流量 1GB')
    for region, node in regions.items():
        if '/full/' not in filename and region in ('韩国节点','英国节点'):
            assert region not in groups
            continue
        assert region in groups['节点']['proxies']
        pattern = groups[region]['filter']
        assert [n for n in [*regions.values(), 'Russia', 'Australia', 'Business', '未知线路'] if re.search(pattern,n)] == [node]
    assert groups['国内媒体']['proxies'][0] == '大陆'
    assert groups['节点']['proxies'][0] == '自动选择'
    assert groups['全部节点']['include-all'] is True
assert ('telegram-ip','Telegram') in ROUTES
pending = {**samples, **{h:p for p, hosts in download_hosts.items() for h in hosts}, 'api.iplay.163.com':'国内媒体', 'music.163.com.163jiasu.com':'国内媒体',
           'netease.ugcvideoss.ourdvs.com':'国内媒体', 'interface3.music.163.com':'国内媒体',
           'music.163.com':'国内媒体', 'm801.music.126.net':'国内媒体',
           'mail.163.com':'大陆', 'mail.126.com':'大陆', 'www.163yun.com':'大陆',
           'ads.music.126.net':'广告过滤', 'dns.jd.com':'HTTPDNS', 'httpdns.music.163.com':'HTTPDNS',
           '17gouwuba.com':'防劫持', 'www.google-analytics.com':'隐私保护',
           'ads.youtube.com':'广告过滤'}
for name, policy in ROUTES:
    if name.endswith('-ip') or name.startswith('custom-'):
        continue
    rows = set((ROOT / f'rules/list/{name}.list').read_text().splitlines())
    for host, expected in list(pending.items()):
        labels = host.split('.')
        if 'DOMAIN,' + host in rows or any('DOMAIN-SUFFIX,' + '.'.join(labels[i:]) in rows for i in range(len(labels))):
            assert policy == expected, (host, policy, expected)
            del pending[host]
assert not pending, pending
assert ('netease-music-ip', '国内媒体') in ROUTES
assert ROUTES.index(('netease-music-ip','国内媒体')) < ROUTES.index(('china-ip','大陆'))
print('Service and region checks passed')

# The standalone override must carry the same choices as the four templates.
import json
from profiles import LABELS, FILTERS, CORE, PRIORITY, AUTO, VALID, CUSTOM, groups as policy_groups
source = (ROOT / 'scripts/override.js').read_text()
for key, expected in [('labels', LABELS), ('icons', ICONS), ('merge', MERGE), ('regions', FILTERS), ('coreRegions', CORE),
                      ('validNode', VALID), ('autoNode', AUTO), ('priorityRegions', PRIORITY), ('domestic', policy_groups(True, mihomo=True)),
                      ('abroad', policy_groups(False, mihomo=True)), ('routes', [list(r) for r in ROUTES])]:
    actual = json.loads(source.split('const ' + key + ' = ', 1)[1].split(';', 1)[0])
    assert actual == expected, key
    if key == 'labels':
        assert list(actual) == list(expected)

# Catch-all routing stays independent of the overseas group. Ads precede services.
assert ROUTES[:7] == [('private', 'DIRECT'), ('lan-ip', 'DIRECT'), *CUSTOM]
for filename, body in profiles().items():
    first = '海外' if '/cn.' in filename else 'DIRECT'
    if filename.endswith('.conf'):
        assert '广告过滤 = select,REJECT,DIRECT,兜底' in body
        assert f'兜底 = select,{first},' in body
        end = 'FINAL,兜底,dns-failed' if '/surge/' in filename else 'FINAL,兜底'
        assert body.splitlines()[-1] == end and body.count('FINAL,') == 1
        assert body.index('/lan-ip.list') < body.index('/ads.list') < body.index('/ai.list')
    else:
        cfg = yaml.safe_load(body)
        choices = {g['name']:g.get('proxies', []) for g in cfg['proxy-groups']}
        assert choices['广告过滤'] == (['REJECT', 'PASS', 'DIRECT'] if '/clash/' in filename else ['REJECT', 'DIRECT', '兜底'])
        assert choices['兜底'][0] == first and set(choices['兜底']) == {'海外','DIRECT','节点'}
        assert cfg['rules'][-1] == 'MATCH,兜底'
        assert cfg['rules'][12] == 'RULE-SET,ads,广告过滤'
        assert cfg['rule-providers']['ads']['behavior'] == 'domain'
print('Ad filtering and final policy checks passed')
