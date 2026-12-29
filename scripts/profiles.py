import json
import re
from pathlib import Path
import yaml

BASE = 'https://raw.githubusercontent.com/Kearney3/MyRules/main/rules'
PROBE = 'https://www.gstatic.com/generate_204'
CUSTOM = [('custom-allow', 'DIRECT'), ('custom-reject', 'REJECT'), ('custom-direct', 'DIRECT'),
          ('custom-proxy', '节点'), ('custom-ai', 'AI')]
ROUTES = [('private', 'DIRECT'), ('lan-ip', 'DIRECT'), *CUSTOM,
          ('httpdns', 'HTTPDNS'), ('httpdns-ip', 'HTTPDNS'), ('hijack', '防劫持'),
          ('privacy', '隐私保护'), ('privacy-extra', '隐私保护'), ('ads', '广告过滤'),
          ('ai', 'AI'),
          ('github', 'GitHub'), ('youtube', 'YouTube'), ('spotify', 'Spotify'),
          ('netflix', 'Netflix'), ('telegram', 'Telegram'), ('telegram-ip', 'Telegram'),
          ('bilibili', 'Bilibili'), ('disney', 'Disney+'), ('tiktok', 'TikTok'),
          ('speedtest', 'Speedtest'), ('download', '下载服务'), ('category-games', '游戏服务'),
          ('google', 'Google'), ('china-media', '国内媒体'), ('apple', '苹果服务'),
          ('onedrive', 'OneDrive'), ('microsoft', '微软服务'),
          ('media', '影音'), ('chat', '通讯'), ('global', '海外'),
          ('china', '大陆'), ('china-ip', '大陆')]

# Bound short codes by non-letters so US does not match "Russia" or "Australia".
CODES = {
    '香港节点': ('HK|HKG', '香港|港島|港岛|Hong[ -]?Kong|🇭🇰'),
    '台湾节点': ('TW|TWN|TPE', '台湾|台灣|臺灣|台北|臺北|高雄|Taiwan|Taipei|🇹🇼'),
    '日本节点': ('JP|JPN|NRT|KIX', '日本|东京|東京|大阪|Japan|Tokyo|Osaka|🇯🇵'),
    '韩国节点': ('KR|KOR|ICN', '韩国|韓國|首尔|首爾|釜山|Korea|Seoul|🇰🇷'),
    '新加坡节点': ('SG|SGP|SIN', '新加坡|狮城|獅城|Singapore|🇸🇬'),
    '美国节点': ('US|USA|LAX|SJC|SEA|NYC', '美国|美國|洛杉矶|洛杉磯|纽约|紐約|西雅图|硅谷|United States|Los Angeles|San Jose|Seattle|New York|🇺🇸'),
    '英国节点': ('UK|GB|GBR|LHR', '英国|英國|伦敦|倫敦|United Kingdom|London|🇬🇧'),
    '大陆节点': ('CN|CHN|SHA|PEK', '中国大陆|中國大陸|大陆|大陸|回国|回國|北京|上海|广州|廣州|深圳|Mainland China|Beijing|Shanghai|Guangzhou|Shenzhen|🇨🇳'),
}
REGIONS = {name: f'(?i)({words}|(^|[^a-z])({codes})([^a-z]|$))'
           for name, (codes, words) in CODES.items()}


OTHER = '(?i)^(?!.*(?:' + '|'.join(x[4:] for x in REGIONS.values()) + ')).+$'
FILTERS = {**REGIONS, '其他节点': OTHER}
EXITS = ['自动选择', '故障转移', '全部节点', *FILTERS]


# Stable keys also identify icons. Insertion order controls the client menu only.
LABELS = {
    '节点': '🚀 节点选择', '大陆': '🇨🇳 中国大陆', '海外': '🌐 国外服务',
    'AI': '🤖 AI 服务', 'GitHub': '🐙 GitHub', 'Google': '🔎 Google',
    '苹果服务': '🍎 苹果服务', '微软服务': '🪟 微软服务', 'OneDrive': '☁️ OneDrive',
    '国内媒体': '📺 国内影音', 'Bilibili': '📹 Bilibili', '影音': '🎬 国外影音',
    'YouTube': '▶️ YouTube', 'Netflix': '🍿 Netflix', 'Spotify': '🎵 Spotify',
    'Disney+': '🏰 Disney+', 'TikTok': '🎶 TikTok', '通讯': '💬 即时通信',
    'Telegram': '✈️ Telegram', '游戏服务': '🎮 游戏服务', '下载测速': '📥 下载测速',
    '下载服务': '📥 下载服务', 'Speedtest': '⏱️ Speedtest',
    '广告过滤': '🚫 广告过滤', '隐私保护': '🛡️ 隐私保护', '防劫持': '🔒 防劫持',
    'HTTPDNS': '🧭 HTTPDNS', '兜底': '🐟 漏网之鱼',
    '香港节点': '🇭🇰 香港节点', '台湾节点': '🇨🇳 台湾节点',
    '日本节点': '🇯🇵 日本节点', '韩国节点': '🇰🇷 韩国节点', '新加坡节点': '🇸🇬 新加坡节点',
    '美国节点': '🇺🇸 美国节点', '英国节点': '🇬🇧 英国节点', '大陆节点': '🇨🇳 大陆节点',
    '其他节点': '🌍 其他节点', '全部节点': '🗂️ 全部节点', '自动选择': '⚡ 自动选择',
    '故障转移': '🔁 故障转移',
}


def label(name):
    return name if name in ('DIRECT', 'REJECT') else LABELS[name]


ICON_SET = Path(__file__).resolve().parents[1] / 'icons/MyRules.json'
ICONS = {item['name']: item['url'] for item in json.loads(ICON_SET.read_text())['icons']}
MERGE = {**dict.fromkeys(('YouTube', 'Netflix', 'Spotify', 'TikTok', 'Disney+'), '影音'),
         'Telegram': '通讯', 'Bilibili': '国内媒体', 'Google': '海外', '游戏服务': '海外',
         'Speedtest': '下载测速', '下载服务': '下载测速'}


def routes(full):
    return ROUTES if full else [(k, MERGE.get(v, v)) for k, v in ROUTES]


def category(name):
    if name in ('全部节点', '自动选择', '故障转移'):
        return '节点切换'
    if name == '兜底':
        return '最终分流'
    if name in ('节点', '大陆', '海外'):
        return '常用'
    if name in FILTERS:
        return '地区'
    if name in ('广告过滤', '隐私保护', '防劫持', 'HTTPDNS'):
        return '防护'
    return '服务'


def groups(domestic, full=True):
    defaults = {'大陆': 'DIRECT', '海外': '节点' if domestic else 'DIRECT',
                '微软服务': 'DIRECT', 'OneDrive': '微软服务', '苹果服务': 'DIRECT', '国内媒体': '大陆',
                'Google': '海外', 'TikTok': '影音', 'Disney+': '影音', 'Bilibili': '国内媒体',
                'Speedtest': 'DIRECT', '下载服务': 'DIRECT', '游戏服务': '海外',
                'GitHub': '海外', 'AI': '海外', '影音': '海外', 'YouTube': '影音',
                'Spotify': '影音', 'Netflix': '影音', '通讯': '海外', 'Telegram': '通讯'}
    if not full:
        defaults = {k: v for k, v in defaults.items() if k not in MERGE}
        defaults['下载测速'] = 'DIRECT'
    result = {'节点': EXITS}
    for name, first in defaults.items():
        options = [first, '节点', 'DIRECT', *EXITS]
        if first in ['影音', '通讯']:
            options.insert(1, '海外')
        result[name] = list(dict.fromkeys(options))
    result['兜底'] = ['海外', 'DIRECT'] if domestic else ['DIRECT', '海外']
    result['兜底'].extend(['节点', *EXITS])
    for name in ('广告过滤', '隐私保护', '防劫持', 'HTTPDNS'):
        result[name] = ['REJECT', 'DIRECT', '兜底']
    return result


LAN_DNS = ('lan', 'local', 'home.arpa', 'home', 'router.asus.com', 'routerlogin.net',
           'orbilogin.com', 'router.synology.com', 'miwifi.com', 'tplogin.cn',
           'tplinklogin.net', 'melogin.cn', 'falogin.cn', 'linksyssmartwifi.com')
ALI = ('taobao.com', 'tmall.com', 'jd.com', 'qq.com', 'tencent.com', 'alicdn.com',
       'aliyun.com', 'weixin.com', 'bilibili.com', 'bilivideo.com')
TENCENT = ('163.com', '126.com', '126.net', '127.net', 'netease.com', 'mi.com',
           'xiaomi.com', 'dl.google.com', 'dl.l.google.com')


def dns_settings(domestic):
    ips = ['223.5.5.5', '1.12.12.12'] if domestic else ['1.1.1.1', '8.8.8.8']
    upstream = [f'https://{ip}/dns-query' for ip in ips]
    policy = {name: 'system' for name in LAN_DNS}
    if domestic:
        policy.update(dict.fromkeys(ALI, upstream[0]))
        policy.update(dict.fromkeys(TENCENT, upstream[1]))
    return ips, upstream, policy


def ini_dns(domestic, loon):
    ips, upstream, policy = dns_settings(domestic)
    key = 'doh-server' if loon else 'encrypted-dns-server'
    lines = ['dns-server = ' + ','.join(ips if not domestic else ['223.5.5.5', '119.29.29.29']),
             key + ' = ' + ','.join(upstream), 'hijack-dns = *:53']
    if not loon:
        lines += ['encrypted-dns-skip-cert-verification = false',
                  'encrypted-dns-follow-outbound-mode = false', 'exclude-simple-hostnames = true']
    lines += ['', '[Host]']
    for name, resolver in policy.items():
        if '.' in name:
            lines.append(f'{name} = server:{resolver}')
        lines.append(f'*.{name} = server:{resolver}')
    return lines


def yaml_dns(domestic):
    _, upstream, policy = dns_settings(domestic)
    return {'enable': True, 'default-nameserver': list(upstream),
            'nameserver': upstream, 'proxy-server-nameserver': list(upstream),
            'nameserver-policy': {'+.' + name: dns for name, dns in policy.items()}}


def ini(domestic, loon, full=False, subscription=None):
    lines = ['# 在本地添加节点或订阅后使用。', '[General]', *ini_dns(domestic, loon), '',
             '[Proxy]', '# 在此添加本地节点', '']
    if loon:
        lines += ['[Remote Proxy]']
        if subscription:
            lines.append(f'Subs = {subscription},enabled=true')
        lines += ['', '[Remote Filter]', '可用节点 = NameRegex,FilterKey=".*"']
        lines.extend(f'{name} = NameRegex,FilterKey="{pattern}"'
                     for name, pattern in FILTERS.items())
        lines.append('')
        members = '可用节点'
        source = '可用节点'
    else:
        members = 'include-all-proxies=true'
        if subscription:
            members += f',policy-path={subscription},update-interval=86400'
        source = 'include-other-group=' + label('全部节点')
    test = f'url={PROBE},interval=300'
    definitions = {'全部节点': f'select,{members}', '自动选择': f'url-test,{source},{test},tolerance=80',
                   '故障转移': f'fallback,{source},{test}'}
    for name, pattern in FILTERS.items():
        members = name if loon else f'{source},policy-regex-filter="{pattern}"'
        definitions[name] = f'url-test,{members},{test},tolerance=80'
    for name, options in groups(domestic, full).items():
        definitions[name] = 'select,' + ','.join(map(label, options))
    lines.append('[Proxy Group]')
    for name in sorted(definitions, key=list(LABELS).index):
        icon = (f'img-url={ICONS[name]}' if loon else
                f'category={category(name)},icon-url={ICONS[name]}')
        lines.append(f'{label(name)} = {definitions[name]},{icon}')
    lines += ['', '[Remote Rule]' if loon else '[Rule]']
    for name, policy in routes(full):
        url = f'{BASE}/list/{name}.list'
        lines.append(f'{url},policy={label(policy)},tag={name},enabled=true' if loon else
                     f'RULE-SET,{url},{label(policy)},update-interval=21600')
    if loon:
        lines += ['', '[Rule]']
    return '\n'.join(lines + ['FINAL,' + label('兜底') + ('' if loon else ',dns-failed'), ''])


def clash(domestic, scene, full=False, subscription=None):
    providers, rules = {}, []
    for name, policy in routes(full):
        ip = name.endswith('-ip')
        providers[name] = dict(type='http', behavior='ipcidr' if ip else 'domain',
                               url=f'{BASE}/yaml/{name}.yaml',
                               path=f'./ruleset/myrules-{name}.yaml', interval=21600)
        rules.append(f'RULE-SET,{name},{label(policy)}' + (',no-resolve' if ip else ''))
    nodes = {'proxies': [], 'proxy-providers': {}}
    if subscription:
        nodes['proxy-providers']['Subs'] = {
            'type': 'http', 'url': subscription, 'interval': 86400,
            'path': f'./providers/myrules-{scene}.yaml',
            'health-check': dict(enable=True, url=PROBE, interval=300)}
    selectors = [dict(name='全部节点', type='select', **{'include-all': True})]
    for name, pattern in {'自动选择': '', '故障转移': '', **FILTERS}.items():
        group = {'name': name, 'include-all': True, 'url': PROBE, 'interval': 300,
                 'type': 'fallback' if name == '故障转移' else 'url-test'}
        if pattern:
            group['filter'] = pattern
        if group['type'] == 'url-test':
            group['tolerance'] = 80
        selectors.append(group)
    selectors.extend(dict(name=k, type='select', proxies=v) for k, v in groups(domestic, full).items())
    selectors.sort(key=lambda g: list(LABELS).index(g['name']))
    for item in selectors:
        item['icon'] = ICONS[item['name']]
        item['name'] = label(item['name'])
        if 'proxies' in item:
            item['proxies'] = list(map(label, item['proxies']))
    output = yaml.safe_dump({'mode': 'rule', 'dns': yaml_dns(domestic), **nodes,
                           'proxy-groups': selectors,
                           'rule-providers': providers, 'rules': rules + ['MATCH,' + label('兜底')]},
                          allow_unicode=True, sort_keys=False, width=4096)
    # PyYAML escapes astral characters even with allow_unicode enabled.
    return re.sub(r'(?<!\\)\\U(0001[0-9A-F]{4})', lambda m: chr(int(m[1], 16)), output)


def profiles(subscription=None):
    files = {}
    for scene in ['cn', 'abroad']:
        domestic = scene == 'cn'
        for client in ['loon', 'surge', 'clash', 'stash']:
            is_ini = client in ['loon', 'surge']
            ext = 'conf' if is_ini else 'yaml'
            for full in (False, True):
                folder = 'profiles/full' if full else 'profiles'
                files[f'{folder}/{client}/{scene}.{ext}'] = (
                    ini(domestic, client == 'loon', full, subscription) if is_ini else clash(domestic, scene, full, subscription))
    return files


if __name__ == '__main__':
    for filename, body in profiles().items():
        path = Path(__file__).resolve().parents[1] / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)
