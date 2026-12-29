"""Both editions keep every rule and a complete, local icon catalog."""
import json
import struct
from pathlib import Path
import yaml
from profiles import profiles
root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / 'icons/MyRules.json').read_text())['icons']
icons = {item['name']:item['url'] for item in catalog}
assert len(icons) == len(set(icons.values())) == len(catalog) == 41
for url in icons.values():
    assert url.startswith('https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/')
    png = (root/'icons/png'/url.split('/')[-1]).read_bytes()
    assert png.startswith(b'\x89PNG\r\n\x1a\n') and struct.unpack('>II',png[16:24]) == (128,128)
files = profiles()
assert len(files) == 16
used = set()
for path, text in files.items():
    full = '/full/' in path
    if path.endswith('yaml'):
        cfg = yaml.safe_load(text)
        lookup = {g['name']:g['icon'] for g in cfg['proxy-groups']}
        assert len(lookup) == len(cfg['proxy-groups'])
        for rule in cfg['rules']:
            policy = rule.split(',')[2] if rule.startswith('RULE-SET,') else rule.split(',')[1]
            assert policy in lookup or policy in ('REJECT','DIRECT')
    else:
        key = 'img-url=' if '/loon/' in path else 'icon-url='
        lines = text.split('[Proxy Group]\n')[1].split('\n\n')[0].splitlines()
        lookup = {line.split(' = ')[0]:line.split(key)[1].split(',')[0] for line in lines}
        assert len(lines)==len(lookup)
    assert len(lookup) == (40 if full else 30)
    assert all(icons[k]==v for k,v in lookup.items())
    assert {'GitHub','OneDrive','AI','广告过滤','隐私保护','防劫持','HTTPDNS','兜底'} <= lookup.keys()
    used.update(lookup)
assert used == set(icons)
print('Verified all icon URLs and both editions')
