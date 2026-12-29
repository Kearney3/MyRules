"""Create one private, local profile without putting subscription URLs in shell history."""
import argparse
import getpass
from pathlib import Path
from urllib.parse import urlsplit
from profiles import SUB, profiles

parser = argparse.ArgumentParser()
parser.add_argument('client', choices=['loon', 'surge', 'stash', 'clash'])
parser.add_argument('scene', choices=['cn', 'abroad'])
parser.add_argument('--full', action='store_true', help='使用完整版独立策略组')
args = parser.parse_args()
url = getpass.getpass('粘贴 HTTPS 节点订阅地址（输入隐藏）: ').strip()
if urlsplit(url).scheme != 'https' or not urlsplit(url).hostname or any(
        c.isspace() or c in ',#' for c in url):
    parser.error('请使用 HTTPS 地址，逗号和井号需先进行 URL 编码')
ext = 'yaml' if args.client in ['stash', 'clash'] else 'conf'
name = ('full/' if args.full else '') + f'{args.client}/{args.scene}.{ext}'
out = Path(__file__).resolve().parents[1] / 'local' / name
out.parent.mkdir(parents=True, exist_ok=True)
with out.open('x') as f:
    f.write(profiles()['profiles/' + name].replace(SUB, url))
print(out)
