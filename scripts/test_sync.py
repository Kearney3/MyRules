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
        update.build(feeds={})
        ini = root / 'rules/list/ai.list'
        clash = root / 'rules/yaml/ai.yaml'
        assert 'DOMAIN-SUFFIX,host0.example.org' in ini.read_text()
        fetch.return_value = source.replace('+.host0.', 'new.')
        update.build(feeds={})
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
                update.build(feeds={})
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
        update.build(feeds={})
        fetch.assert_called_once_with('https://raw.githubusercontent.com/LM-Firefly/Rules/' +
                                      'b' * 40 + '/Domestic-Services/NeteaseMusic.list')
        domain_file = root / 'rules/yaml/china-media.yaml'
        ip_file = root / 'rules/list/netease-music-ip.list'
        values = yaml.safe_load(domain_file.read_text())['payload']
        assert 'exact.example.org' in values and '+.music.163.com' in values
        assert '+.163yun.com' not in values and not any('/32' in entry for entry in values)
        assert ip_file.read_text().splitlines()[0] == 'IP-CIDR,39.105.63.0/32,no-resolve'
        fetch.return_value = music.replace('exact.', 'other.').replace('39.105.63.', '39.105.64.')
        update.build(feeds={})
        assert 'exact.example.org' not in domain_file.read_text() and 'other.example.org' in domain_file.read_text()
        assert '39.105.63.' not in ip_file.read_text() and '39.105.64.' in ip_file.read_text()
        for bad in ['DOMAIN-SUFFIX,163.com', 'IP-CIDR,1.1.1.0/24,no-resolve',
                    'IP-CIDR,127.0.0.1/32,no-resolve', 'FINAL,DIRECT']:
            fetch.return_value = music + bad
            try:
                update.build(feeds={})
            except ValueError:
                pass
            else:
                raise AssertionError('unsafe music rule accepted')
            assert 'other.example.org' in domain_file.read_text() and '39.105.64.' in ip_file.read_text()
print('NetEase Music domain and IP synchronization passed')

# The previous merged count must never be used to validate the primary source.
with TemporaryDirectory() as temp:
    root = Path(temp)
    shutil.copytree(update.ROOT / 'custom', root / 'custom')
    primary = ''.join(f'+.base{i}.org\n' for i in range(35))
    supplement = ''.join(f'DOMAIN,extra{i}.net\n' for i in range(25)).encode()
    feeds = {'github': ('PROXY/Github.list',)}
    with (patch.object(update, 'ROOT', root),
          patch.object(update, 'revision', return_value='c' * 40),
          patch.object(update, 'FILES', {'github': update.FILES['github']}),
          patch.object(update, 'BUNDLES', {}),
          patch.object(update, 'fetch', return_value=primary),
          patch.object(update.firefly, 'snapshot', return_value={'PROXY/Github.list': supplement}) as lm):
        update.build(feeds=feeds)
        manifest = root / 'rules/manifest.json'
        stats = json.loads(manifest.read_text())['github']
        assert stats['base_count'] == 35 and stats['count'] == 60
        lm.return_value = {'PROXY/Github.list': supplement.replace(b'extra0.', b'new.')}
        update.build(feeds=feeds)
        outputs = [root / 'rules/list/github.list', root / 'rules/yaml/github.yaml']
        for path in outputs:
            assert 'new.net' in path.read_text() and 'extra0.net' not in path.read_text()
        saved = {p:p.read_bytes() for p in [*outputs, manifest]}
        lm.return_value = {'PROXY/Github.list': b'DOMAIN,broken.net\n'}
        try:
            update.build(feeds=feeds)
        except ValueError:
            pass
        else:
            raise AssertionError('truncated LM-Firefly list accepted')
        assert all(p.read_bytes() == data for p, data in saved.items())
print('Combined primary and supplemental refresh passed')

# Game storefronts and dedicated patches have different exits even on the same CDN.
with TemporaryDirectory() as temp:
    root = Path(temp)
    shutil.copytree(update.ROOT / 'custom', root / 'custom')
    bundles = {k:update.BUNDLES[k] for k in ('game-download', 'games-cn')}
    inputs = {k:update.FILES[k] for parts in bundles.values() for k in parts}
    fixtures = {path: ''.join(f'node{i}.example.org\n' for i in range(minimum))
                for path, minimum in inputs.values()}
    dl = inputs['category-game-platforms-download'][0]
    cn = inputs['category-games-cn'][0]
    fixtures[dl] += 'patch.example.net\nrecommendations-api.gog.com\ncache1.steamcontent.com\n'
    fixtures[cn] += '+.game.example.com\n'
    fixtures[inputs['category-games'][0]] += '+.sample.cn\n+.sample.com\n'
    with (patch.object(update, 'ROOT', root),
          patch.object(update, 'revision', return_value='d' * 40),
          patch.object(update, 'FILES', inputs), patch.object(update, 'BUNDLES', bundles),
          patch.object(update, 'fetch', side_effect=lambda url: fixtures['geo/' + url.split('/geo/')[1]])):
        update.build(feeds={})
        download = root / 'rules/list/game-download.list'
        domestic = root / 'rules/yaml/games-cn.yaml'
        assert 'DOMAIN,patch.example.net\n' in download.read_text()
        assert 'recommendations-api.gog.com' not in download.read_text()
        assert 'cache1.steamcontent.com' not in download.read_text()
        assert 'DOMAIN-SUFFIX,steamcontent.com\n' in download.read_text()
        assert '+.sample.cn' in domestic.read_text() and '+.sample.com' not in domestic.read_text()
        fixtures[dl] = fixtures[dl].replace('patch.example.net', 'next.example.net')
        fixtures[cn] = fixtures[cn].replace('game.example.com', 'new.example.com')
        update.build(feeds={})
        assert 'next.example.net' in download.read_text() and 'patch.example.net' not in download.read_text()
        assert '+.new.example.com' in domestic.read_text() and '+.game.example.com' not in domestic.read_text()
        saved = download.read_bytes()
        fixtures[dl] += '+.akamaized.net\n'
        try:
            update.build(feeds={})
        except ValueError as error:
            assert 'overbroad' in str(error)
        else:
            raise AssertionError('shared CDN accepted')
        assert saved == download.read_bytes()
print('Game rule refresh, separation and rollback passed')

# A dedicated package host may coexist with a parent domain in a later policy.
with TemporaryDirectory() as temp:
    root = Path(temp)
    shutil.copytree(update.ROOT / 'custom', root / 'custom')
    fixtures = {path: ''.join(f'download{i}.microsoft.com\n' for i in range(minimum))
                for path, minimum in update.DOWNLOAD_FILES.values()}
    software = update.DOWNLOAD_FILES['sukka-software'][0]
    fixtures[software] += ('downloads.cursor.com\n.download.vendor.invalid\n.blob.core.windows.net\n'
                           '.apple.com\n.play.google.com\nlogin.download.google.com\n'
                           'dl.google.com\n.download.prss.microsoft.com\n')
    with (patch.object(update, 'ROOT', root),
          patch.object(update, 'revision', return_value='e' * 40),
          patch.object(update, 'FILES', update.DOWNLOAD_FILES),
          patch.object(update, 'BUNDLES', {'download': tuple(update.DOWNLOAD_FILES)}),
          patch.object(update, 'fetch', side_effect=lambda url: fixtures['Source/' + url.split('/Source/')[1]]),
          patch.object(update.firefly, 'snapshot', return_value={'Cursor.list': b'DOMAIN-SUFFIX,cursor.com'})):
        feeds = {'ai': ('Cursor.list',)}
        update.build(feeds=feeds)
        out = root / 'rules/list/download.list'
        text = out.read_text()
        assert 'DOMAIN,downloads.cursor.com\n' in text
        assert 'DOMAIN-SUFFIX,cursor.com' in (root/'rules/list/ai.list').read_text()
        assert 'DOMAIN-SUFFIX,download.prss.microsoft.com' in text
        assert 'DOMAIN,dl.google.com\n' not in text and 'DOMAIN-SUFFIX,dl.google.com\n' in text
        for host in ('apple.com','play.google.com','login.download.google.com','blob.core.windows.net','download.vendor.invalid'):
            assert ',' + host + '\n' not in text
        fixtures[software] = fixtures[software].replace('downloads.cursor.com','downloads.jetbrains.com')
        update.build(feeds=feeds)
        for path in (out, root/'rules/yaml/download.yaml'):
            assert 'downloads.jetbrains.com' in path.read_text() and 'downloads.cursor.com' not in path.read_text()
        saved = out.read_bytes()
        fixtures[software] = '.google.com\n'
        try:
            update.build(feeds=feeds)
        except ValueError as error:
            assert 'sukka-software' in str(error)
        else:
            raise AssertionError('empty download input accepted')
        assert saved == out.read_bytes()
print('Download sync, exclusions, parent services and rollback passed')
