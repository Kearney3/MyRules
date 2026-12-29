"""Check actual client-visible names, order, references and refresh settings."""
import yaml
from profiles import profiles, routes, groups, regions

for path, body in profiles().items():
    full = '/full/' in path
    active = regions(full)
    loon = '/loon/' in path
    if path.endswith('.yaml'):
        doc = yaml.safe_load(body)
        names = [g['name'] for g in doc['proxy-groups']]
        choices = {g['name']: g['proxies'] for g in doc['proxy-groups'] if 'proxies' in g}
        targets = [r.split(',')[2] for r in doc['rules'][:-1]]
        assert doc['rules'][-1] == 'MATCH,🐟 漏网之鱼'
        assert all(p['interval'] == 21600 for p in doc['rule-providers'].values())
    else:
        rows = body.split('[Proxy Group]\n')[1].split('\n\n')[0].splitlines()
        names = [r.split(' = ')[0] for r in rows]
        choices = {r.split(' = ')[0]: r.split(',')[1:-1 if loon else -2]
                   for r in rows if ' = select,' in r and '全部节点 = ' not in r}
        if loon:
            assert '节点筛选' not in body
            for region in active:
                assert f'\n{region} = NameRegex,' in body and f' = url-test,{region},' in body
            targets = [r.split('policy=')[1].split(',')[0] for r in body.splitlines() if ',policy=' in r]
        else:
            assert body.count('include-other-group=🗂️ 全部节点,') == len(active) + 2
            targets = [r.split(',')[2] for r in body.splitlines() if r.startswith('RULE-SET,')]
            assert body.count('update-interval=21600') == len(targets)
        assert 'FINAL,🐟 漏网之鱼' in body
    assert names[-len(active)-5:-len(active)-2] == ['🧭 HTTPDNS', '🐟 漏网之鱼', '🗂️ 全部节点']
    if '/surge/' in path:
        assert ',category=最终分流,' in rows[-len(active)-4]
    assert choices['🚀 节点选择'][0] == '⚡ 自动选择'
    assert choices['🚀 节点选择'][2] == 'DIRECT' and choices['🚀 节点选择'].count('DIRECT') == 1
    assert names[0] == '🚀 节点选择' and names[-len(active)-3:-len(active)] == ['🗂️ 全部节点','⚡ 自动选择','🔁 故障转移']
    from profiles import LABELS, label
    assert names == [v for k,v in LABELS.items() if k in groups('/cn.' in path,full) or k in active or k in ('全部节点','自动选择','故障转移')]
    assert names[-len(active):] == [label(k) for k in active]
    assert sum(map(len, choices.values())) == (118 if full else 65)
    assert all(v.count('DIRECT') == 1 for v in choices.values())
    def visit(name, ancestors=()):
        assert name not in ancestors
        for option in choices.get(name, []):
            assert option in names or option in ('DIRECT', 'REJECT') or (option == 'PASS' and '/clash/' in path)
            visit(option, (*ancestors, name))
    for name in choices:
        visit(name)
    assert len(set(names)) == len(names) and all(ord(n[0]) >= 0x2000 and ' ' in n for n in names)
    assert targets == [label(p) for _,p in routes(full)]
    assert choices == {label(k):list(map(label,v)) for k,v in groups('/cn.' in path,full,mihomo='/clash/' in path).items()}
print('All 16 client layouts and rule targets passed')
