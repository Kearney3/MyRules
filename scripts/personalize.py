"""Create one private, local profile without putting subscription URLs in shell history."""
import argparse
import getpass
from pathlib import Path
from urllib.parse import urlsplit
import yaml
from profiles import profiles, clash

parser = argparse.ArgumentParser()
parser.add_argument('client', choices=['loon', 'surge', 'stash', 'clash'])
parser.add_argument('scene', choices=['cn', 'abroad'])
parser.add_argument('--full', action='store_true', help='使用完整版独立策略组')
parser.add_argument('--stash-smart', action='store_true', help='Stash 5.1+ 智能选择')
parser.add_argument('--nodes', type=Path, help='仅使用本地 YAML 的 proxies 节点快照，不联网')
args = parser.parse_args()
if args.stash_smart and args.client != 'stash':
    parser.error('--stash-smart 仅适用于 Stash')
if args.nodes and args.client not in ('stash', 'clash'):
    parser.error('--nodes 仅适用于 Stash 和 Mihomo')
url = snapshot = None
if args.nodes:
    try:
        data = yaml.safe_load(args.nodes.read_text())
    except (OSError, yaml.YAMLError, UnicodeError):
        parser.error('无法读取本地 YAML')
    if not isinstance(data, dict) or data.get('proxy-providers') or not data.get('proxies'):
        parser.error('请提供包含 proxies 且不含远程提供者的 YAML')
    snapshot = data['proxies']
else:
    url = getpass.getpass('粘贴 HTTPS 节点订阅地址（输入隐藏）: ').strip()
    if urlsplit(url).scheme != 'https' or not urlsplit(url).hostname or any(
            c.isspace() or c in ',#' for c in url):
        parser.error('请使用 HTTPS 地址，逗号和井号需先进行 URL 编码')
ext = 'yaml' if args.client in ['stash', 'clash'] else 'conf'
name = ('full/' if args.full else '') + f'{args.client}/{args.scene}.{ext}'
out = Path(__file__).resolve().parents[1] / 'local' / name
out.parent.mkdir(parents=True, exist_ok=True)
if args.client in ('stash', 'clash'):
    try:
        body = clash(args.scene == 'cn', args.scene, args.full, url, stash=args.client == 'stash',
                     smart=args.stash_smart, snapshot=snapshot)
    except ValueError as e:
        parser.error(str(e))
else:
    body = profiles(url)['profiles/' + name]
with out.open('x') as f:
    f.write(body)
print(out)
