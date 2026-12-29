"""Offline validation of published outputs. Optional native checks on installed clients."""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
import yaml
from profiles import profiles, routes, SUB
from update import ROOT, guard, parse

for name, meta in json.loads((ROOT / 'rules/manifest.json').read_text()).items():
    rows = (ROOT / f'rules/list/{name}.list').read_text().splitlines()
    values = yaml.load((ROOT / f'rules/yaml/{name}.yaml').read_text(),
                       Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))['payload']
    assert len(rows) == len(values) == meta['count'] > 0
    for row, value in zip(rows, values):
        if name.endswith('-ip'):
            kind = 'IP-CIDR6' if ':' in value else 'IP-CIDR'
            assert row == f'{kind},{value},no-resolve'
        else:
            assert row == ('DOMAIN-SUFFIX,' + value[2:] if value.startswith('+.') else 'DOMAIN,' + value)
    if name == 'china':
        assert '+.baidu.com' in values
    if name == 'global':
        assert '+.github.com' in values

for bad in [lambda: guard('china', 70000, 108000), lambda: guard('ads', 0, 0),
            lambda: parse('global', 'bad,REJECT'), lambda: parse('china-ip', 'IP-CIDR,0.0.0.0/0')]:
    try:
        bad()
    except ValueError:
        continue
    raise AssertionError('invalid upstream accepted')

surge = Path('/Applications/Surge.app/Contents/Applications/surge-cli')
for filename, body in profiles().items():
    path = ROOT / filename
    assert path.read_text() == body and body.count(SUB) == 1
    full = '/full/' in filename
    expected = routes(full)
    cn = path.stem == 'cn'
    first = '节点' if cn else 'DIRECT'
    if path.suffix == '.conf':
        assert f'海外 = select,{first},' in body and body.endswith('FINAL,兜底\n' if 'loon' in filename else 'FINAL,兜底,dns-failed\n')
        assert body.count(' = select,') == (29 if full else 19) and body.count(' = url-test,') == 10 and body.count(' = fallback,') == 1
        for name, policy in expected:
            assert (f'/{name}.list,policy={policy},' if 'loon' in filename else
                    f'/{name}.list,{policy},') in body
        if 'surge' in filename and surge.exists():
            subprocess.run([surge, '-c', path], check=True)
        continue
    doc = yaml.safe_load(body)
    groups = {g['name']: g for g in doc['proxy-groups']}
    assert len(groups) == (40 if full else 30) and groups['海外']['proxies'][0] == first
    assert groups['大陆']['proxies'][0] == 'DIRECT'
    assert doc['rules'][-1] == 'MATCH,兜底'
    assert all(p in groups or p in ('DIRECT', 'REJECT') for g in groups.values() for p in g.get('proxies', []))
    assert [r.split(',')[1:3] for r in doc['rules'][:-1]] == [list(r) for r in expected]
    for name, policy in expected:
        assert policy in groups or policy in ('DIRECT', 'REJECT')
        assert (ROOT / f'rules/list/{name}.list').is_file()
        assert doc['rule-providers'][name]['url'].endswith(f'/{name}.yaml')
    if shutil.which('mihomo'):
        with tempfile.TemporaryDirectory() as tmp:
            for name, provider in doc['rule-providers'].items():
                target = Path(tmp) / provider['path']
                target.parent.mkdir(exist_ok=True)
                shutil.copy(ROOT / f'rules/yaml/{name}.yaml', target)
            sub = Path(tmp) / doc['proxy-providers']['Subs']['path']
            sub.parent.mkdir(exist_ok=True)
            sub.write_text('proxies: [{name: Test, type: http, server: 127.0.0.1, port: 9999}]\n')
            shutil.copy(path, Path(tmp) / 'config.yaml')
            subprocess.run(['mihomo', '-t', '-d', tmp], check=True, timeout=30)
print('All offline checks passed')
