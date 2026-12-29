# MyRules 图标集

[图标集订阅地址](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/MyRules.json) · [PNG 文件](png)

![MyRules 图标预览](preview.png)

共 41 枚 128 × 128 透明圆角 PNG。两版配置都直接引用单个 PNG，无需先导入图标集。支持自定义图标集的客户端可复制上方订阅地址。图标显示取决于客户端及其版本，Mihomo 内核本身没有图形界面。

| 客户端 | 配置字段 |
|---|---|
| [Surge](https://manual.nssurge.com/policy-groups/parameters.html) | icon-url，另设常用、服务、防护、地区分类 |
| [Loon](https://nsloon.app/docs/Policy/policygroup/) | img-url |
| [Stash](https://stash.wiki/configuration/proxy-group-icon) 和 [Mihomo](https://wiki.metacubex.one/en/example/conf/) | icon |

## 素材和维护

通用线形图标来自 [Lucide](https://lucide.dev/)（[许可](../licenses/lucide.txt)），地区标识来自 [flag-icons](https://github.com/lipis/flag-icons)（[许可](../licenses/flag-icons.txt)），部分服务标识来自 [Simple Icons](https://simpleicons.org/)（[许可](../licenses/simple-icons.md)）。商标归各自权利人所有，仅用于标识相关服务。微软、OneDrive 和 Disney+ 分别使用窗口、云和城堡图形。

在仓库根目录运行以下命令重建图标。依赖安装到临时目录，日更直接读取已提交的清单和 PNG。

```sh
tools_dir=$(mktemp -d)
npm install --prefix "$tools_dir" --ignore-scripts @resvg/resvg-js@2.6.2 lucide-static@1.96.0 flag-icons@7.10.0 simple-icons@16.42.0
NODE_PATH="$tools_dir/node_modules" node icons/build.cjs
python scripts/profiles.py
python scripts/test_icons.py
```

更改图标名或文件名时同步更新 scripts/override.js 中的 icons 映射。CI 会比对配置、清单和覆写脚本。
