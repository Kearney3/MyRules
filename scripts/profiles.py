from pathlib import Path
import yaml

BASE = 'https://raw.githubusercontent.com/Kearney3/MyRules/main/rules'
SUB = 'https://example.invalid/subscription'
ROUTES = [('private', 'DIRECT'), ('lan-ip', 'DIRECT'), ('ads', '广告过滤'),
          ('ai', 'AI'),
          ('github', 'GitHub'), ('youtube', 'YouTube'), ('spotify', 'Spotify'),
          ('netflix', 'Netflix'), ('telegram', 'Telegram'), ('telegram-ip', 'Telegram'),
          ('china-media', '国内媒体'), ('apple', '苹果服务'), ('microsoft', '微软服务'),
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


def groups(domestic):
    defaults = {'大陆': 'DIRECT', '海外': '节点' if domestic else 'DIRECT',
                '微软服务': 'DIRECT', '苹果服务': 'DIRECT', '国内媒体': '大陆',
                'GitHub': '海外', 'AI': '海外', '影音': '海外', 'YouTube': '影音',
                'Spotify': '影音', 'Netflix': '影音', '通讯': '海外', 'Telegram': '通讯'}
    result = {'节点': ['全部节点', *REGIONS]}
    for name, first in defaults.items():
        options = [first, '节点', 'DIRECT', *REGIONS]
        if first in ['影音', '通讯']:
            options.insert(1, '海外')
        result[name] = list(dict.fromkeys(options))
    result['兜底'] = ['海外', 'DIRECT'] if domestic else ['DIRECT', '海外']
    result['兜底'].extend(['节点', *REGIONS])
    result['广告过滤'] = ['REJECT', 'DIRECT', '兜底']
    return result


def ini(domestic, loon):
    lines = ['# 请先替换 example.invalid 订阅地址', '[General]', 'dns-server = system', '']
    if loon:
        lines += ['[Remote Proxy]', f'Subs = {SUB},enabled=true', '', '[Remote Filter]']
        lines.extend(f'{name}筛选 = NameRegex,Subs,FilterKey="{pattern}"'
                     for name, pattern in REGIONS.items())
        lines += ['', '[Proxy Group]', '全部节点 = select,Subs']
        lines.extend(f'{name} = select,{name}筛选' for name in REGIONS)
    else:
        lines += ['[Proxy Group]', f'全部节点 = select,policy-path={SUB},update-interval=86400']
        lines.extend(f'{name} = select,include-other-group=全部节点,policy-regex-filter="{pattern}"'
                     for name, pattern in REGIONS.items())
    lines.extend(f"{k} = select,{','.join(v)}" for k, v in groups(domestic).items())
    lines += ['', '[Remote Rule]' if loon else '[Rule]']
    for name, policy in ROUTES:
        url = f'{BASE}/list/{name}.list'
        lines.append(f'{url},policy={policy},tag={name},enabled=true' if loon else
                     f'RULE-SET,{url},{policy},update-interval=86400')
    if loon:
        lines += ['', '[Rule]']
    return '\n'.join(lines + ['FINAL,兜底' if loon else 'FINAL,兜底,dns-failed', ''])


def clash(domestic, scene):
    providers, rules = {}, []
    for name, policy in ROUTES:
        ip = name.endswith('-ip')
        providers[name] = dict(type='http', behavior='ipcidr' if ip else 'domain',
                               url=f'{BASE}/yaml/{name}.yaml',
                               path=f'./ruleset/myrules-{name}.yaml', interval=86400)
        rules.append(f'RULE-SET,{name},{policy}' + (',no-resolve' if ip else ''))
    nodes = dict(type='http', url=SUB, interval=86400, path=f'./providers/myrules-{scene}.yaml',
                 **{'health-check': dict(enable=True, url='https://www.gstatic.com/generate_204', interval=600)})
    return yaml.safe_dump({'mode': 'rule', 'proxy-providers': {'Subs': nodes},
                           'proxy-groups': [dict(name='全部节点', type='select', use=['Subs'])] +
                           [dict(name=k, type='select', use=['Subs'], filter=v) for k, v in REGIONS.items()] +
                           [dict(name=k, type='select', proxies=v) for k, v in groups(domestic).items()],
                           'rule-providers': providers, 'rules': rules + ['MATCH,兜底']},
                          allow_unicode=True, sort_keys=False)


def profiles():
    files = {}
    for scene in ['cn', 'abroad']:
        domestic = scene == 'cn'
        for client in ['loon', 'surge', 'clash', 'stash']:
            is_ini = client in ['loon', 'surge']
            ext = 'conf' if is_ini else 'yaml'
            files[f'profiles/{client}/{scene}.{ext}'] = (ini(domestic, client == 'loon') if is_ini
                                                         else clash(domestic, scene))
    return files


if __name__ == '__main__':
    for filename, body in profiles().items():
        path = Path(__file__).resolve().parents[1] / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body)
