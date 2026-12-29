"""Validate scene-specific DNS, protection order and override parity."""
import json
import ipaddress
from pathlib import Path
import yaml
from test_support import logical_profiles as profiles
from profiles import ROUTES

controls = {'httpdns': 'HTTPDNS', 'httpdns-ip': 'HTTPDNS', 'hijack': '防劫持',
            'privacy': '隐私保护', 'privacy-extra': '隐私保护', 'ads': '广告过滤'}
assert ROUTES[7:13] == list(controls.items())
assert ROUTES.index(('onedrive','OneDrive')) < ROUTES.index(('microsoft','微软服务'))
js = (Path(__file__).parent / 'override.js').read_text()
for filename, text in profiles().items():
    cn = '/cn.' in filename
    ips = ['223.5.5.5', '1.12.12.12'] if cn else ['1.1.1.1', '8.8.8.8']
    upstream = [f'https://{ip}/dns-query' for ip in ips]
    if filename.endswith('.conf'):
        key = 'doh-server' if '/loon/' in filename else 'encrypted-dns-server'
        assert f"{key} = {','.join(upstream)}\n" in text
        assert 'router.asus.com = server:system' in text
        assert ('*.qq.com = server:' + upstream[0] in text) == cn
        assert 'hijack-dns = *:53' in text
        assert 'OneDrive = select,微软服务,' in text
        positions = [text.index('/'+k+'.list') for k in controls]
        assert positions == sorted(positions)
        for g in set(controls.values()):
            assert f'{g} = select,REJECT,DIRECT,兜底' in text
        continue
    cfg = yaml.safe_load(text)
    dns = cfg['dns']
    assert dns['nameserver'] == dns['proxy-server-nameserver'] == upstream
    assert dns['nameserver-policy']['+.lan'] == 'system'
    assert ('+.qq.com' in dns['nameserver-policy']) == cn
    if cn:
        assert dns['nameserver-policy']['+.163.com'] == upstream[1]
    if '/clash/' in filename:
        key = 'cnDNS' if cn else 'abroadDNS'
        assert json.loads(js.split('const '+key+' = ',1)[1].split(';',1)[0]) == dns
    groups = {g['name']: g for g in cfg['proxy-groups']}
    for g in set(controls.values()):
        assert groups[g]['proxies'] == (['REJECT','PASS','DIRECT'] if '/clash/' in filename else ['REJECT','DIRECT','兜底'])
    assert groups['OneDrive']['proxies'][0] == '微软服务'
    for net in yaml.safe_load((Path(__file__).resolve().parents[1]/'rules/yaml/httpdns-ip.yaml').read_text())['payload']:
        assert all(ipaddress.ip_address(ip) not in ipaddress.ip_network(net) for ip in ips)
print('DNS, protection groups and OneDrive passed')
