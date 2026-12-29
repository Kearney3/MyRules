"""Unconfigured templates and on-demand provider injection must both work."""
from pathlib import Path
import subprocess
import tempfile
import yaml
from profiles import profiles, label, VALID, AUTO

public = profiles()
for name, body in public.items():
    assert '个人节点' not in body and 'example.invalid' not in body, name
    assert 'policy-path=' not in body and 'Subs =' not in body
    if name.endswith('.yaml'):
        cfg = yaml.safe_load(body)
        assert not cfg.get('proxy-providers') and cfg['proxies'] == []
        assert all(g.get('include-all') and 'use' not in g for g in cfg['proxy-groups'] if g['name'] in set(map(label, ('全部节点','自动选择','故障转移','台湾节点'))))
    elif '/loon/' in name:
        assert f'可用节点 = NameRegex,FilterKey="{VALID}"' in body
        assert f'代理线路 = NameRegex,FilterKey="{AUTO}"' in body
        assert 'NameRegex,Subs,' not in body
    else:
        assert '全部节点 = select,include-all-proxies=true,' in body
url = 'https://example.org/nodes?sample=1&demo=2'
for name, body in profiles(url).items():
    assert body.count(url) == 1 and url not in public[name]
    if name.endswith('.yaml'):
        assert yaml.safe_load(body)['proxy-providers']['Subs']['url'] == url
    elif '/loon/' in name:
        assert f'Subs = {url},enabled=true' in body
    else:
        assert 'policy-path='+url in body
        cli = Path('/Applications/Surge.app/Contents/Applications/surge-cli')
        if cli.exists():
            with tempfile.TemporaryDirectory() as tmp:
                f = Path(tmp)/'local.conf'
                f.write_text(body)
                subprocess.run([cli,'-c',f],check=True)
print('Empty and personalized sources passed')

# Match all published scenes with both Stash modes and locally resolved lists.
from profiles import clash

ordered = ['HK2', 'HK1', 'SG1', 'JP1', 'TW1', 'KR1', 'US1', 'UK1', 'FR1']
original = ordered[2:][::-1] + ordered[:2]
snapshot = [dict(name=n, type='http', server='127.0.0.1', port=8080)
            for n in original + ['回国 上海', '剩余流量 1GB']]
for full in (False, True):
    for scene in ('cn', 'abroad'):
        cn = scene == 'cn'
        for stash, smart in [(False, False), (True, False), (True, True)]:
            client = 'stash' if stash else 'clash'
            path = ('profiles/full/' if full else 'profiles/') + f'{client}/{scene}.yaml'
            base = yaml.safe_load(public[path])
            for fixed in (False, True):
                cfg = yaml.safe_load(clash(cn, scene, full, None if fixed else url,
                                           stash=stash, smart=smart, snapshot=snapshot if fixed else None))
                for field in ('rules', 'rule-providers', 'dns'):
                    assert cfg[field] == base[field]
                by_name = {g['name']: g for g in cfg['proxy-groups']}
                assert list(by_name) == [g['name'] for g in base['proxy-groups']]
                for old in base['proxy-groups']:
                    g = by_name[old['name']]
                    if 'proxies' in old:
                        assert g == old
                        continue
                    if not stash:
                        assert g['empty-fallback'] == 'REJECT'
                    else:
                        assert 'empty-fallback' not in g
                    if old['type'] == 'url-test':
                        assert g['type'] == ('smart' if smart else 'url-test')
                    if smart and g['type'] == 'smart':
                        assert not {'url','interval','tolerance','lazy'}.intersection(g)
                    if fixed:
                        assert g['proxies'] and 'include-all' not in g and 'filter' not in g
                        assert '剩余流量 1GB' not in g['proxies']
                backup = by_name[label('故障转移')]
                assert backup['type'] == 'fallback' and backup['interval'] == 300
                if fixed:
                    assert backup['proxies'] == (ordered if cn else original)
                    assert by_name[label('自动选择')]['proxies'] == original
                    assert by_name[label('大陆节点')]['proxies'] == ['回国 上海']
                else:
                    assert cfg['proxy-providers']['Subs']['url'] == url
            home = yaml.safe_load(clash(cn, scene, full, stash=stash, smart=smart, snapshot=snapshot[-2:]))
            for g in home['proxy-groups']:
                if g['name'] in map(label, ['自动选择','故障转移','香港节点']):
                    assert g['type'] == 'select' and g['proxies'] == ['REJECT']
                if g['name'] == label('大陆节点'):
                    assert g['proxies'] == ['回国 上海']
print('Smart compatibility, empty groups and regional order passed')
