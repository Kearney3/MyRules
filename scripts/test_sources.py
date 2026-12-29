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
