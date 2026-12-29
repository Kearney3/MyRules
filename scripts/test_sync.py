"""Exercise upstream changes and failure handling without network access."""
import json
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import yaml
import update

with TemporaryDirectory() as temp:
    root = Path(temp)
    shutil.copytree(update.ROOT / 'custom', root / 'custom')
    source = ''.join(f'+.host{i}.example.org\n' for i in range(20))
    with (patch.object(update, 'ROOT', root),
          patch.object(update, 'revision', return_value='a' * 40),
          patch.object(update, 'FILES', {'openai': update.FILES['openai']}),
          patch.object(update, 'BUNDLES', {'ai': ('openai',)}),
          patch.object(update, 'fetch', return_value=source) as fetch):
        update.build()
        ini = root / 'rules/list/ai.list'
        clash = root / 'rules/yaml/ai.yaml'
        assert 'DOMAIN-SUFFIX,host0.example.org' in ini.read_text()
        fetch.return_value = source.replace('+.host0.', 'new.')
        update.build()
        assert 'DOMAIN,new.example.org\n' in ini.read_text() and 'host0.' not in ini.read_text()
        payload = yaml.safe_load(clash.read_text())['payload']
        assert 'new.example.org' in payload and '+.host0.example.org' not in payload
        assert '+.generativelanguage.googleapis.com' in payload
        manifest = root / 'rules/manifest.json'
        assert json.loads(manifest.read_text())['ai']['sources']['openai']['count'] == 20
        saved = {p: p.read_bytes() for p in (ini, clash, manifest)}
        for bad in ['', source + 'bad,REJECT', ''.join(source.splitlines(True)[:15])]:
            fetch.return_value = bad
            try:
                update.build()
            except ValueError:
                pass
            else:
                raise AssertionError('invalid component accepted')
            assert all(p.read_bytes() == data for p, data in saved.items())
print('Upstream additions, removals, supplements and rejected snapshots passed')

# An upstream music snapshot feeds two formats and must be fetched only once.
with TemporaryDirectory() as temp:
    root = Path(temp)
    shutil.copytree(update.ROOT / 'custom', root / 'custom')
    music = ('\ufeff## Music\nUSER-AGENT,NeteaseMusic*\nDOMAIN-SUFFIX,163yun.com\n'
             'DOMAIN,exact.example.org\nDOMAIN-SUFFIX,music.163.com\n'
             + ''.join(f'DOMAIN-SUFFIX,host{i}.example.org\n' for i in range(7))
             + ''.join(f'IP-CIDR,39.105.63.{i}/32,no-resolve\n' for i in range(20)))
    sources = {k: update.FILES[k] for k in ('netease-music', 'netease-music-ip')}
    with (patch.object(update, 'ROOT', root),
          patch.object(update, 'revision', return_value='b' * 40),
          patch.object(update, 'FILES', sources),
          patch.object(update, 'BUNDLES', {'china-media': ('netease-music',)}),
          patch.object(update, 'fetch', return_value=music) as fetch):
        update.build()
        fetch.assert_called_once_with('https://raw.githubusercontent.com/LM-Firefly/Rules/' +
                                      'b' * 40 + '/Domestic-Services/NeteaseMusic.list')
        domain_file = root / 'rules/yaml/china-media.yaml'
        ip_file = root / 'rules/list/netease-music-ip.list'
        values = yaml.safe_load(domain_file.read_text())['payload']
        assert 'exact.example.org' in values and '+.music.163.com' in values
        assert '+.163yun.com' not in values and not any('/32' in entry for entry in values)
        assert ip_file.read_text().splitlines()[0] == 'IP-CIDR,39.105.63.0/32,no-resolve'
        fetch.return_value = music.replace('exact.', 'other.').replace('39.105.63.', '39.105.64.')
        update.build()
        assert 'exact.example.org' not in domain_file.read_text() and 'other.example.org' in domain_file.read_text()
        assert '39.105.63.' not in ip_file.read_text() and '39.105.64.' in ip_file.read_text()
        for bad in ['DOMAIN-SUFFIX,163.com', 'IP-CIDR,1.1.1.0/24,no-resolve',
                    'IP-CIDR,127.0.0.1/32,no-resolve', 'FINAL,DIRECT']:
            fetch.return_value = music + bad
            try:
                update.build()
            except ValueError:
                pass
            else:
                raise AssertionError('unsafe music rule accepted')
            assert 'other.example.org' in domain_file.read_text() and '39.105.64.' in ip_file.read_text()
print('NetEase Music domain and IP synchronization passed')
