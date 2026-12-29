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
