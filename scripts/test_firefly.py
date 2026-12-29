"""Validate the pinned supplements and their effect on existing service policies."""
import hashlib
import io
import json
import tarfile
from unittest.mock import patch

import firefly
from profiles import ROUTES
from update import ROOT

sample = b"""# example
DOMAIN,one.example.com
DOMAIN-SUFFIX,music.example.net
DOMAIN-SUFFIX,sg
DOMAIN-SUFFIX,gov.tw
DOMAIN-SUFFIX,co.uk
DOMAIN-SUFFIX,example.corn
DOMAIN-SUFFIX,auth0.com
DOMAIN-SUFFIX,amazonaws.com
DOMAIN-KEYWORD,example
DOMAIN-REGEX,example.*
IP-CIDR,119.29.29.29/32,no-resolve
USER-AGENT,SomeApp*
PROCESS-NAME,someapp
"""
assert firefly.domains(sample, 'ai') == {
    'DOMAIN,one.example.com': 'one.example.com',
    'DOMAIN-SUFFIX,music.example.net': '+.music.example.net'}
for malformed in (b'FINAL,DIRECT', b'DOMAIN,bad,REJECT', b'DOMAIN-SUFFIX,*.example.org'):
    try:
        firefly.domains(malformed, 'media')
    except ValueError:
        continue
    raise AssertionError(malformed)

sha = 'f' * 40
feeds = {'ai': ('test.list',)}
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz') as archive:
    for name in ['test.list', 'unrelated.list']:
        item = tarfile.TarInfo(f'Rules-{sha}/{name}')
        item.size = len(sample)
        archive.addfile(item, io.BytesIO(sample))
with patch('firefly.subprocess.check_output', return_value=buf.getvalue()):
    files = firefly.snapshot(sha, feeds)
    assert files == {'test.list': sample}
    try:
        firefly.snapshot(sha, {'ai': ('missing.list',)})
    except ValueError:
        pass
    else:
        raise AssertionError('missing file accepted')


def apply(text, previous):
    base = {'ai': {}, 'onedrive': {'DOMAIN-SUFFIX,onedrive.live.com': '+.onedrive.live.com'}}
    meta = firefly.merge(base, feeds, {'test.list': text}, sha, previous)
    return base['ai'], meta


before, old = apply(sample + b'DOMAIN-SUFFIX,live.com\n', {})
assert 'DOMAIN-SUFFIX,live.com' not in before
after, _ = apply(sample.replace(b'one.', b'two.') + b'DOMAIN,onedrive.live.com\n', old)
assert 'DOMAIN,one.example.com' not in after and 'DOMAIN,two.example.com' in after
assert 'DOMAIN,onedrive.live.com' not in after
for bad in [b'', b'DOMAIN,new.example.com', sample * 2 + b'DOMAIN,x.net\nDOMAIN,y.net\nDOMAIN,z.net']:
    try:
        apply(bad, old)
    except ValueError:
        continue
    raise AssertionError('unexpected change not rejected')

manifest = json.loads((ROOT / 'rules/manifest.json').read_text())
assert set(firefly.FEEDS) <= dict(ROUTES).keys()
sources = set()
for target, paths in firefly.FEEDS.items():
    entry = manifest[target]
    assert set(entry['firefly']) == set(paths)
    assert entry['count'] == entry['base_count'] + sum(s['added'] for s in entry['firefly'].values())
    payload = (ROOT / f'rules/list/{target}.list').read_text().rstrip('\n')
    assert hashlib.sha256(payload.encode()).hexdigest() == entry['merged_sha256']
    for path, source in entry['firefly'].items():
        assert source['source'].endswith('/' + path)
        assert 0 <= source['added'] <= source['count'] and source['count'] > 0
        sources.add(source['source'].removesuffix(path))
assert len(sources) == 1 and manifest['netease-music-ip']['source'].startswith(next(iter(sources)))
print('Pinned Firefly lists, precedence, changes and integrity passed')
