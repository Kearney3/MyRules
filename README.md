# MyRules

[![每日构建](https://github.com/Kearney3/MyRules/actions/workflows/daily.yml/badge.svg)](https://github.com/Kearney3/MyRules/actions/workflows/daily.yml) · [上游版本和条数](rules/manifest.json) · [变更记录](https://github.com/Kearney3/MyRules/commits/main/)

默认使用 **29 组精简版**，需要按平台指定出口时可选 **39 组完整版**。两版共享同一套规则和 DNS。**模板不含节点或节点订阅地址**。请先在本地添加节点，确认代理组已有可用线路再启用。规则集、图标和测速地址仍然保留。不要把私人链接提交到公开仓库。

| 客户端 | 在中国大陆 | 在境外 | 节点格式 |
|---|---|---|---|
| Loon | [cn.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/loon/cn.conf) | [abroad.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/loon/abroad.conf) | Loon 节点订阅 |
| Surge | [cn.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/surge/cn.conf) | [abroad.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/surge/abroad.conf) | policy-path 支持的外部节点列表 |
| Stash | [cn.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/stash/cn.yaml) | [abroad.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/stash/abroad.yaml) | 含 proxies 的 YAML |
| Clash / Mihomo | [cn.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/clash/cn.yaml) | [abroad.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/clash/abroad.yaml) | 含 proxies 的 YAML，需支持 rule-providers 和 proxy-providers |

<details>
<summary>完整版下载 · 各平台独立选择出口</summary>

| 客户端 | 在中国大陆 | 在境外 |
|---|---|---|
| Loon | [cn.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/full/loon/cn.conf) | [abroad.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/full/loon/abroad.conf) |
| Surge | [cn.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/full/surge/cn.conf) | [abroad.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/full/surge/abroad.conf) |
| Stash | [cn.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/full/stash/cn.yaml) | [abroad.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/full/stash/abroad.yaml) |
| Clash / Mihomo | [cn.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/full/clash/cn.yaml) | [abroad.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/full/clash/abroad.yaml) |

</details>

[图标集订阅](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/MyRules.json) · [图标预览与来源](icons/README.md)

两版已为所有组配置图标，无需另行安装。Surge 按常用、服务、防护、地区分类。图标由本仓库提供，加载失败不影响分流。

### 添加节点

- **Surge** 在本地配置的 `[Proxy]` 中添加节点，或在「全部节点」组添加外部代理列表（`policy-path`）。其他组复用「全部节点」。若外部托管配置不能编辑，请先创建本地副本。
- **Loon** 在 App 中添加订阅或本地节点。筛选器默认从所有来源按节点名称筛选，无需固定订阅名。
- **Stash / Mihomo** 将节点填入 `proxies` 或把订阅配置写入 `proxy-providers`，节点组使用 `include-all`。空模板不能提供代理出口，请先确认有节点再使用。若使用不支持该字段的旧客户端，请更新客户端。
- **本地生成** 可使用下方的 `scripts/personalize.py` 在本地输入订阅地址，仅写入被 Git 忽略的 local 目录。

### Surge 图标排查

导入图标集和给策略组指定图标是两个步骤。新版已在每个组写入 `icon-url`。若旧版只刷新了远程规则，策略定义不会跟着更新。先核对当前配置是否包含 `icon-url=`，再检查 [PNG 测试地址](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/nodes.png) 是否可访问。请在策略选择界面核对显示。托管配置使用更新功能，本地副本请保留原节点后重新导入。

**已有 Clash Verge Rev 订阅**可直接添加[脚本覆写](https://raw.githubusercontent.com/Kearney3/MyRules/main/scripts/override.js)。脚本保留原有节点和节点提供者，替换策略组、规则集和规则，切换为规则模式。覆写同时启用场景 DNS，替换原上游、域名解析策略和 fallback，保留监听地址、增强模式与 fake-IP 过滤。原有内网专用 DNS 需合并到新策略中。境外使用时将顶部 scene 改成 `"abroad"`，使用完整版时将 full 改成 `true`。如果 DNS、链式代理等引用了旧策略组名，请先调整引用。

## 服务分流与地区节点

更新旧配置时，请重新下载模板并填入原订阅，或更新 Clash 覆写脚本。仅刷新规则集不会创建新策略组。

### 精简版合并方式

规则文件与匹配顺序保持不变，仅合并选择出口的策略组。原有各平台手选结果不会自动迁移，导入后请核对以下五组。

| 精简版策略组 | 合并内容 |
|---|---|
| 影音 | YouTube、Spotify、Netflix、TikTok、Disney+ 和其他影音 |
| 国内媒体 | Bilibili 与其他国内媒体 |
| 通讯 | Telegram 域名和 IP 与其他通讯服务 |
| 海外 | Google、游戏服务与其他海外流量 |
| 下载测速 | Speedtest 与下载服务，默认直连 |

GitHub、AI、OneDrive、微软服务、苹果服务、兜底和四项保护保持独立。地区组、自动选择、故障转移和手选节点均保留。

### 完整版策略与默认值

| 策略组 | 国内默认 | 境外默认 | 覆盖范围 |
|---|---|---|---|
| 大陆 | 直连 | 直连 | 大陆域名和已知大陆 IPv4 |
| 海外 | 节点 | 直连 | 海外域名 |
| 兜底 | 跟随海外 | 直连 | 所有前序规则均未命中的请求 |
| 广告过滤 | REJECT | REJECT | anti-AD 域名，可手动放行 |
| 隐私保护 | REJECT | REJECT | EasyPrivacy 通用跟踪域名和补充统计域名 |
| 防劫持 | REJECT | REJECT | 已列出的跳转、导流域名 |
| HTTPDNS | REJECT | REJECT | 已知应用 HTTPDNS 域名与指定 IP |
| OneDrive | 跟随微软服务 | 跟随微软服务 | 个人网盘、短链和文件存储域名，可单选地区 |
| 微软服务 | 直连 | 直连 | Microsoft 365、OneDrive、Windows 等 |
| 苹果服务 | 直连 | 直连 | Apple、iCloud、App Store 等 |
| 国内媒体 | 跟随大陆 | 跟随大陆 | 爱奇艺、腾讯视频、优酷、芒果 TV、网易云音乐等 |
| Google | 跟随海外 | 跟随海外 | 搜索、Gmail、Drive 等 |
| TikTok、Disney+ | 各自跟随影音 | 各自跟随影音 | 两组可分别选择地区 |
| Bilibili | 跟随国内媒体 | 跟随国内媒体 | 哔哩哔哩及视频 CDN |
| Speedtest | 直连 | 直连 | Ookla 测速，切到节点可测试代理 |
| 下载服务 | 直连 | 直连 | 指定的系统更新、安装包和镜像站域名 |
| 游戏服务 | 跟随海外 | 跟随海外 | Steam、Epic、PlayStation、Xbox 等 |
| GitHub | 跟随海外 | 跟随海外 | 主站、API、Raw、Pages、资源和 Copilot 等 |
| AI | 跟随海外 | 跟随海外 | ChatGPT、Claude、Gemini 等 |
| 影音 | 跟随海外 | 跟随海外 | 影音平台共用的上级策略 |
| YouTube、Spotify、Netflix | 各自跟随影音 | 各自跟随影音 | 三组可分别指定地区 |
| 通讯 | 跟随海外 | 跟随海外 | WhatsApp、Signal、Discord 等 |
| Telegram | 跟随通讯 | 跟随通讯 | Telegram 域名及 IPv4、IPv6 网段 |

### 两套 DNS

| 场景 | 默认加密解析 | 按域名指定解析器 |
|---|---|---|
| 国内 | 阿里 223.5.5.5、腾讯 1.12.12.12 | 淘宝、京东、QQ、Bilibili 等走阿里，网易、小米和指定 Google 下载域名走腾讯 |
| 境外 | Cloudflare 1.1.1.1、Google 8.8.8.8 | 不强制将大陆网站发往境内解析器，保留本地网络例外 |

两套都使用 HTTPS DNS 地址，路由器管理域名及 lan、local、home.arpa 等本地域名使用系统 DNS。仅影响实际交由客户端解析的请求。代理出口自行解析的域名不受本地 DNS 策略保证。多个解析器由客户端调度，不保证严格按先后顺序回退。

- Surge 和 Loon 使用各自的加密 DNS 与 Host 指定解析器，接管经过客户端的 53 端口 DNS 请求。常规 DNS 保留用于引导或客户端回退，不能承诺所有查询都加密。
- Stash 与 Mihomo 使用 nameserver-policy，节点域名和默认解析器均配置为所在场景的 DoH。模板不打开 TUN，也不修改操作系统 DNS。已启用的系统 hosts、插件或浏览器自带 DoH 可能独立影响结果。
- 企业 VPN、分域内网和酒店登录页可能依赖特定解析器，请为其本地域名单独设置系统 DNS。不要将内部域名提交到公开仓库。

### 独立保护与 OneDrive

个人规则之后依次匹配 HTTPDNS、防劫持、隐私保护、广告过滤。每组都可以单独在 REJECT、DIRECT 和「兜底」间选择。**放行会走选定的出口，后续规则不会再次匹配**。同一域名出现在多个列表时，排序靠前的组生效。

- HTTPDNS 仅拦截列表内的应用解析端点。应用加载异常时可先将 HTTPDNS 改为 DIRECT。该开关不改变客户端 DoH、53 端口接管或其他保护组。
- 防劫持针对已列出的导流域名，无法识别任意劫持行为。隐私保护只转换无条件的域名规则，未使用路径、脚本及第三方上下文过滤。两者均不要求安装证书。
- OneDrive 在微软服务之前，覆盖 onedrive.live.com、1drv.ms、storage.live.com 等。Microsoft 登录和企业 SharePoint 域名仍归微软服务，避免将所有 Office 流量切到网盘出口。

### 选择出口

「节点」默认使用「自动选择」。有固定出口需求时，在服务组中直接选「全部节点」并手动指定线路。客户端可能保留旧选择，更新后请核对一次。

| 选项 | 工作方式 |
|---|---|
| 自动选择 | url-test 每 300 秒探测一次，延迟差超过 80 毫秒才倾向切换，减少频繁跳动 |
| 故障转移 | fallback 按订阅顺序选第一个健康节点，主节点恢复后优先使用它。未配置直连作为备用 |
| 全部节点 | 手动选择，包含未识别的线路 |
| 香港、台湾、日本、韩国、新加坡、美国、英国、大陆 | 按名称筛选，在地区内自动测速 |
| 其他节点 | 自动选择未匹配以上地区的节点 |

自动选择和故障转移使用同一个连通性测试地址 `https://www.gstatic.com/generate_204`。测试结果不能保证具体平台解锁，也不会迁移已建立的连接。名称只用于地区筛选，未匹配的线路归入其他节点。请勿选择没有可用线路的组。Clash 覆写仅有内联节点时会隐藏空地区组。

**分别指定地区**。例如 GitHub 选「日本节点」，影音选「美国节点」，通讯选「新加坡节点」。若只希望 Netflix 或 Telegram 使用指定地区，请使用完整版。境外只想看国内视频时，将「国内媒体」切到「大陆节点」即可，其他大陆网站继续直连。同一地区的服务共享该组当前选中的节点。

**匹配顺序**。私有域名和局域网优先，其次为[个人规则](custom/README.md)、HTTPDNS、防劫持、隐私保护、广告过滤、AI、GitHub、独立影音平台和 Telegram，随后匹配测速、下载、游戏、Google、国内媒体、苹果、OneDrive 及微软服务，再匹配通用影音、通讯、海外域名、大陆域名及大陆 IPv4，最后由「兜底」决定出口。GitHub 优先于微软，独立平台优先于通用影音和通讯。IP 规则使用 no-resolve，不为分流主动解析未知域名。大陆地址表仅含 IPv4，未识别的公网 IPv6 走兜底。

### 个人规则

在 [custom](custom/README.md) 维护放行、拒绝、直连、代理和 AI 五个列表。修改后推送到 main 自动构建，日更保留源文件。**仓库公开，请把敏感规则保留在客户端本地。**

## 独立规则集

[Loon / Surge 列表](rules/list) 和 [Stash / Clash YAML](rules/yaml) 使用相同文件名。域名 YAML 使用 domain，名称以 -ip 结尾的使用 ipcidr。可在已有配置中单独引用 Raw 地址。

### 广告过滤和兜底

新版已接入 [anti-AD 列表](rules/list/ads.list) 和 [YAML](rules/yaml/ads.yaml)。从旧版迁移时请移除自行添加的重复 ads 规则，尤其是提前写死 REJECT 的条目。

- **广告过滤**默认拒绝。遇到登录、支付或播放异常时，可临时切换到 DIRECT 或「兜底」。这会放行所有命中广告列表的请求，且不会继续匹配后面的服务规则。确认误拦后，建议将具体域名加入优先级更高的本地例外，再恢复 REJECT。域名过滤无法区分同一域名下的视频和广告。
- **兜底**只处理未匹配的请求，支持直连、海外、节点或任一地区组。需要自动切换时可选择「故障转移」。国内默认跟随海外，境外默认直连，不影响已命中的服务。
- Surge 使用 [FINAL 的 dns-failed 参数](https://manual.nssurge.com/rules/final.html)。在匹配 IP 规则时若解析失败，交给兜底策略处理。若兜底选直连，本地 DNS 失败仍可能导致连接失败。

## 更新与维护

GitHub Actions 每天北京时间 08:17 计划运行，也可在 [Actions](https://github.com/Kearney3/MyRules/actions/workflows/daily.yml) 手动执行。实际启动可能延迟。每个数据源锁定到当次提交，下载失败、格式错误、低于最小条数、较上次减少超过 20% 或增加超过 30% 均中止发布，保留上一版。检查失败时查看日志并核对上游变更。内容和来源版本均未变化时不提交。客户端独立刷新远程规则，Loon 按应用设置刷新。模板结构变化需要重新导入。

- [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) 的 release 分支提供 private、direct、proxy、cncidr 和 telegramcidr。转换后保留精确域名与后缀语义，IP 加入 no-resolve。[GPL-3.0](licenses/surge-rules.txt)
- [privacy-protection-tools/anti-AD](https://github.com/privacy-protection-tools/anti-AD) 提供 anti-ad-surge.txt，转换为两种广告列表。[MIT](licenses/anti-AD.txt)
- [The EasyList authors](https://easylist.to/) 的 [EasyPrivacy 通用跟踪列表](https://github.com/easylist/easylist/blob/master/easyprivacy/easyprivacy_trackingservers_general.txt) 每天按提交提取完整的双竖线域名规则并转换为后缀匹配。[授权说明](https://easylist.to/pages/licence.html) · [GPL-3.0](licenses/surge-rules.txt)
- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat/tree/meta/geo/geosite) 提供 OneDrive、GitHub、微软、苹果、YouTube、Spotify、Netflix、Telegram、Google、TikTok、Disney+、Bilibili、Speedtest 和游戏域名，每日转换精确域名及后缀规则。[GPL-3.0](licenses/meta-rules-dat.txt)
- HTTPDNS 端点、防劫持及隐私补充列表参考 [BlockHttpDNS](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/BlockHttpDNS)、[Hijacking](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Hijacking) 和 anti-AD，由本仓库维护，未引入归档仓库作为日更依赖。
- 下载服务、国内媒体、AI、通用影音、通讯域名及局域网地址由本仓库[手动维护](scripts/update.py)，每日重建。每个来源的原始内容 SHA-256、固定版本链接及生成条数见[清单](rules/manifest.json)。
- 分场景配置及分类设计另参考 [Johnshall/Shadowrocket-ADBlock-Rules-Forever](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever) 与 [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules)，没有增加这两个上游的运行依赖。
- 设计参考 [GFW 星标列表](https://github.com/stars/Kearney3/lists/gfw) 中的 [powerfullz/override-rules](https://github.com/powerfullz/override-rules) 和 [Aethersailor/Custom_OpenClash_Rules](https://github.com/Aethersailor/Custom_OpenClash_Rules)。未将已归档的 blackmatrix7/ios_rule_script 作为更新依赖。

### 本地使用

使用 Python 3.10+，在仓库根目录运行。个人配置输出到 Git 忽略的 local 目录，文件包含明文订阅地址，请妥善保管。已有同名文件时停止写入。

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/personalize.py surge cn
```

将 surge 换为 loon、stash 或 clash，cn 换为 abroad 即可切换。追加 `--full` 可生成完整版。维护者修改 scripts 后执行以下命令，避免手改生成文件。

```sh
python scripts/update.py
python scripts/check.py
python scripts/test_routes.py
python scripts/test_policies.py
python scripts/test_dns.py
python scripts/test_icons.py
python scripts/test_sources.py
node scripts/check-js.js
```

本机安装 Mihomo 或 macOS Surge 时检查脚本会额外调用其配置检查器。静态检查不验证节点可达性。

已安装 Mihomo 时，可运行 `python scripts/test_failover.py`。此测试使用临时目录和本机模拟代理，将探测周期缩短为 2 秒，验证选速、主备切换、恢复和个人规则优先级。
