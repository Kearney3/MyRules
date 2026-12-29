"""Both editions keep every rule and a complete, local icon catalog."""
import json
import struct
from pathlib import Path
import yaml
from profiles import LABELS, profiles, label
root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / 'icons/MyRules.json').read_text())['icons']
icons = {item['name']:item['url'] for item in catalog}
assert len(icons) == len(catalog) >= 120
assert len(set(icons.values())) == len(catalog)-1
assert list(icons)[:len(LABELS)] == list(LABELS.values()), 'Catalog must match menu labels, emoji and order'
assert not set(LABELS).intersection(icons)
assert icons[label('台湾节点')] == icons[label('大陆节点')]
assert icons['🐟 漏网之鱼'].endswith('/fish.png')
# Independent menu-order check catches swapped artwork even if every client agrees.
expected = ('rocket china world robot github google apple microsoft onedrive china-media '
            'bilibili media youtube netflix spotify disney tiktok chat telegram games '
            'inbox download speedtest ads shield lock compass fish hk cn '
            'jp kr sg us gb cn earth folders auto fallback').split()
assert [Path(icons[n]).stem for n in LABELS.values()] == expected
for old, new in {'final':'fish', 'nodes':'rocket', 'ai':'robot', 'manual':'folders',
                 'privacy':'shield', 'hijack':'lock', 'httpdns':'compass', 'others':'earth',
                 'mainland':'china', 'transfer':'inbox'}.items():
    assert (root/f'icons/png/{old}.png').read_bytes() == (root/f'icons/png/{new}.png').read_bytes()
    assert any(url.endswith('/'+new+'.png') for url in icons.values())
assert (root/'icons/png/tw.png').read_bytes() == (root/'icons/png/cn.png').read_bytes()
assert '个人节点' not in icons
artwork = set()
for url in icons.values():
    assert url.startswith('https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/')
    png = (root/'icons/png'/url.split('/')[-1]).read_bytes()
    artwork.add(png)
    assert png.startswith(b'\x89PNG\r\n\x1a\n') and struct.unpack('>II',png[16:24]) == (128,128)
assert len(artwork) == len(set(icons.values()))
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
    assert len(lookup) == (39 if full else 29)
    assert all(icons[k]==v for k,v in lookup.items())
    assert set(map(label, ('GitHub','OneDrive','AI','广告过滤','隐私保护','防劫持','HTTPDNS','兜底'))) <= lookup.keys()
    used.update(lookup)
assert len(used) == 40 and used == set(LABELS.values()) <= set(icons)
print('Verified all icon URLs and both editions')
