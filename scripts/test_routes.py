"""Regression checks for service precedence, regional selection and fallback."""
import re
import yaml
from profiles import profiles, ROUTES
from update import ROOT

samples = {'login.microsoftonline.com':'微软服务', 'www.apple.com':'苹果服务',
           'www.icloud.com':'苹果服务', 'www.bilibili.com':'国内媒体', 'v.qq.com':'国内媒体',
           'www.youtube.com':'YouTube', 'r1.googlevideo.com':'YouTube',
           'open.spotify.com':'Spotify', 'www.netflix.com':'Netflix', 't.me':'Telegram',
           'github.com':'GitHub', 'raw.githubusercontent.com':'GitHub', 'demo.github.io':'GitHub', 'www.disneyplus.com':'影音', 'discord.com':'通讯'}
regions = {'香港节点':'HK 01', '台湾节点':'台北 2', '日本节点':'🇯🇵 Tokyo',
           '韩国节点':'首尔 3', '新加坡节点':'SG01', '美国节点':'Los Angeles',
           '英国节点':'London', '大陆节点':'上海 01'}
for body in [v for k,v in profiles().items() if k.endswith('.yaml')]:
    groups = {g['name']:g for g in yaml.safe_load(body)['proxy-groups']}
    for service in set(samples.values()):
        assert service in groups, service
        assert set(regions) <= set(groups[service]['proxies'])
    for region, node in regions.items():
        pattern = groups[region]['filter']
        assert [n for n in [*regions.values(), 'Russia', 'Australia', 'Business', '未知线路'] if re.search(pattern,n)] == [node]
    assert groups['国内媒体']['proxies'][0] == '大陆'
    assert groups['节点']['proxies'][0] == '全部节点'
    assert groups['全部节点']['use'] == ['Subs']
assert ('telegram-ip','Telegram') in ROUTES
pending = samples.copy()
for name, policy in ROUTES:
    if name.endswith('-ip'):
        continue
    rows = set((ROOT / f'rules/list/{name}.list').read_text().splitlines())
    for host, expected in list(pending.items()):
        labels = host.split('.')
        if 'DOMAIN,' + host in rows or any('DOMAIN-SUFFIX,' + '.'.join(labels[i:]) in rows for i in range(len(labels))):
            assert policy == expected, (host, policy, expected)
            del pending[host]
assert not pending, pending
print('Service and region checks passed')

# The standalone override must carry the same choices as the four templates.
import json
from profiles import REGIONS, groups as policy_groups
source = (ROOT / 'scripts/override.js').read_text()
for key, expected in [('regions', REGIONS), ('domestic', policy_groups(True)),
                      ('abroad', policy_groups(False)), ('routes', [list(r) for r in ROUTES])]:
    actual = json.loads(source.split('const ' + key + ' = ', 1)[1].split(';', 1)[0])
    assert actual == expected, key
