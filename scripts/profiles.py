from pathlib import Path
import yaml

BASE = 'https://raw.githubusercontent.com/Kearney3/MyRules/main/rules'
SUB = 'https://example.invalid/subscription'
ROUTES = [('private', 'DIRECT'), ('lan-ip', 'DIRECT'), ('ai', 'AI'),
          ('media', '影音'), ('chat', '通讯'), ('telegram-ip', '通讯'),
          ('global', '海外'), ('china', '大陆'), ('china-ip', '大陆')]


def groups(domestic):
    choices = ['节点', 'DIRECT'] if domestic else ['DIRECT', '节点']
    return {'大陆': ['DIRECT', '节点'], '海外': choices,
            **{k: ['海外', '节点', 'DIRECT'] for k in ['AI', '影音', '通讯']}}


def ini(domestic, loon):
    lines = ['# 请先替换 example.invalid 订阅地址', '[General]', 'dns-server = system', '']
    if loon:
        lines += ['[Remote Proxy]', f'Subs = {SUB},enabled=true', '',
                  '[Proxy Group]', '节点 = select,Subs']
    else:
        lines += ['[Proxy Group]', f'节点 = select,policy-path={SUB},update-interval=86400']
    lines.extend(f"{k} = select,{','.join(v)}" for k, v in groups(domestic).items())
    lines += ['', '[Remote Rule]' if loon else '[Rule]']
    for name, policy in ROUTES:
        url = f'{BASE}/list/{name}.list'
        lines.append(f'{url},policy={policy},tag={name},enabled=true' if loon else
                     f'RULE-SET,{url},{policy},update-interval=86400')
    if loon:
        lines += ['', '[Rule]']
    return '\n'.join(lines + ['FINAL,海外', ''])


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
                           'proxy-groups': [dict(name='节点', type='select', use=['Subs'])] +
                           [dict(name=k, type='select', proxies=v) for k, v in groups(domestic).items()],
                           'rule-providers': providers, 'rules': rules + ['MATCH,海外']},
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
