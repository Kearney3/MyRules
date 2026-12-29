# MyRules

[![自动构建](https://github.com/Kearney3/MyRules/actions/workflows/daily.yml/badge.svg)](https://github.com/Kearney3/MyRules/actions/workflows/daily.yml) · [上游版本和条数](rules/manifest.json) · [变更记录](https://github.com/Kearney3/MyRules/commits/main/)

默认使用 **26 组精简版**，需要按平台指定出口时可选 **39 组完整版**。两版共享同一套规则和 DNS。**模板不含节点或节点订阅地址**。请先在本地添加节点，确认代理组已有可用线路再启用。规则集、图标和测速地址仍然保留。不要把私人链接提交到公开仓库。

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

图标集前 40 项与两版策略组的名称、Emoji 和顺序一致。两版已为所有组配置图标，无需另行安装。Surge 按常用、服务、防护、最终分流、节点切换、地区分类。图标由本仓库提供，加载失败不影响分流。

### 添加节点

- **Surge** 在本地配置的 `[Proxy]` 中添加节点，或在「全部节点」组添加外部代理列表（`policy-path`）。其他组复用「全部节点」。若外部托管配置不能编辑，请先创建本地副本。
- **Loon** 在 App 中添加订阅或本地节点。筛选器默认从所有来源按节点名称筛选，无需固定订阅名。
- **Stash / Mihomo** 将节点填入 `proxies` 或把订阅配置写入 `proxy-providers`，节点组使用 `include-all`。空模板不能提供代理出口，请先确认有节点再使用。若使用不支持该字段的旧客户端，请更新客户端。
- **本地生成** 可使用下方的 `scripts/personalize.py` 在本地输入订阅地址，仅写入被 Git 忽略的 local 目录。

### Surge 图标排查

导入图标集和给策略组指定图标是两个步骤。新版已在每个组写入 `icon-url`。若旧版只刷新了远程规则，策略定义不会跟着更新。先核对当前配置是否包含 `icon-url=`，再检查 [PNG 测试地址](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/rocket.png) 是否可访问。若「🐟 漏网之鱼」仍显示救生圈，请更新整份配置并确认图标地址以 `/fish.png` 结尾。托管配置使用更新功能，本地副本请保留原节点后重新导入。

**已有 Clash Verge Rev 订阅**可直接添加[脚本覆写](https://raw.githubusercontent.com/Kearney3/MyRules/main/scripts/override.js)。脚本保留原有节点和节点提供者，替换策略组、规则集和规则，切换为规则模式。覆写同时启用场景 DNS，替换原上游、域名解析策略和 fallback，保留监听地址、增强模式与 fake-IP 过滤。原有内网专用 DNS 需合并到新策略中。境外使用时将顶部 scene 改成 `"abroad"`，使用完整版时将 full 改成 `true`。如果 DNS、链式代理等引用了旧策略组名，请先调整引用。

## 服务分流与地区节点

菜单依次显示常用策略、服务、防护、「🐟 漏网之鱼」、「🗂️ 全部节点」「⚡ 自动选择」「🔁 故障转移」，最后显示地区节点。显示顺序不改变分流优先级。「🚀 节点选择」仍默认使用「⚡ 自动选择」。Loon 的筛选器显示「香港节点」，对应的策略组显示「🇭🇰 香港节点」，其他地区同理。

**升级时请先保留本地节点和订阅**，再更新整份配置或 Clash 覆写脚本。只刷新规则集不会改名或排序。引用旧组名的本地规则、快捷指令和链式代理也要改成带 Emoji 的完整名称。

**🎬 国外影音**用于境外视频、音乐和短视频服务。精简版可在这里统一选择播放地区。完整版可为 YouTube、Netflix、Spotify、Disney+ 和 TikTok 单独选出口，默认跟随国外影音。Hulu 主站被上游 Disney+ 列表收录，完整版优先走 Disney+。国内视频和音乐使用「📺 国内影音」。

### 精简版合并方式

规则文件与匹配顺序保持不变，仅合并选择出口的策略组。原有各平台手选结果不会自动迁移，导入后请核对以下五组。

| 精简版策略组 | 合并内容 |
|---|---|
| 🎬 国外影音 | YouTube、Spotify、Netflix、TikTok、Disney+、HBO、Prime Video 等 |
| 📺 国内影音 | Bilibili、网易云音乐、咪咕视频、AcFun、快手等 |
| 💬 即时通信 | Telegram 域名和 IP，以及 WhatsApp、Signal、Discord、Slack |
| 🌐 国外服务 | Google、国外游戏服务与其他海外流量 |
| 📥 下载测速 | Speedtest、游戏下载及更新、其他下载服务，默认直连 |

GitHub、AI、OneDrive、微软服务、苹果服务、漏网之鱼和四项保护保持独立。地区组、自动选择、故障转移和手选节点均保留。

### 完整版策略与默认值

| 策略组 | 国内默认 | 境外默认 | 覆盖范围 |
|---|---|---|---|
| 🇨🇳 中国大陆 | 直连 | 直连 | 大陆域名和已知大陆 IPv4 |
| 🌐 国外服务 | 🚀 节点选择 | 直连 | 海外域名 |
| 🚫 广告过滤 | REJECT | REJECT | anti-AD 域名，可手动放行 |
| 🛡️ 隐私保护 | REJECT | REJECT | EasyPrivacy 通用跟踪域名和补充统计域名 |
| 🔒 防劫持 | REJECT | REJECT | 已列出的跳转、导流域名 |
| 🧭 HTTPDNS | REJECT | REJECT | 已知应用 HTTPDNS 域名与指定 IP |
| ☁️ OneDrive | 跟随微软服务 | 跟随微软服务 | 个人网盘、短链和文件存储域名，可单独切换直连或节点选择 |
| 🪟 微软服务 | 直连 | 直连 | Microsoft 365、OneDrive、Windows 等 |
| 🍎 苹果服务 | 直连 | 直连 | Apple、iCloud、App Store 等 |
| 📺 国内影音 | 跟随中国大陆 | 跟随中国大陆 | 爱奇艺、腾讯视频、优酷、芒果 TV、网易云音乐等 |
| 🔎 Google | 跟随国外服务 | 跟随国外服务 | 搜索、Gmail、Drive 等 |
| TikTok、Disney+ | 各自跟随国外影音 | 各自跟随国外影音 | 两组可分别选择地区，Hulu 主站命中 Disney+ |
| 📹 Bilibili | 跟随国内影音 | 跟随国内影音 | 哔哩哔哩及视频 CDN |
| ⏱️ Speedtest | 直连 | 直连 | Ookla 测速，切到节点可测试代理 |
| 📥 下载服务 | 直连 | 直连 | 游戏下载、补丁、系统更新、安装包和镜像站域名 |
| 🎮 游戏服务 | 跟随国外服务 | 跟随国外服务 | Steam 国际版、Epic、PlayStation、Xbox 等的商店、社区及其他已识别游戏服务 |
| 🐙 GitHub | 跟随国外服务 | 跟随国外服务 | 主站、API、Raw、Pages、资源和 Copilot 等 |
| 🤖 AI 服务 | 跟随国外服务 | 跟随国外服务 | ChatGPT、Claude、Gemini、Cursor、Hugging Face、Groq 等 |
| 🎬 国外影音 | 跟随国外服务 | 跟随国外服务 | HBO、Prime Video、Twitch、Vimeo、DAZN、TIDAL 等，以及独立影音平台的默认出口 |
| YouTube、Spotify、Netflix | 各自跟随国外影音 | 各自跟随国外影音 | Netflix 可单选地区，YouTube 和 Spotify 可跟随国外影音、直连或使用节点选择 |
| 💬 即时通信 | 跟随国外服务 | 跟随国外服务 | WhatsApp、Signal、Discord、Slack 等 |
| ✈️ Telegram | 跟随即时通信 | 跟随即时通信 | Telegram 域名及 IPv4、IPv6 网段 |
| 🐟 漏网之鱼 | 跟随国外服务 | 直连 | 所有前序规则均未命中的请求 |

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

个人规则之后依次匹配 HTTPDNS、防劫持、隐私保护、广告过滤。四组均默认 REJECT。Mihomo 可选 [PASS](https://wiki.metacubex.one/config/proxies/built-in/) 跳过当前命中，继续匹配后续防护或服务规则。Surge、Loon 和 Stash 保留「🐟 漏网之鱼」。四端的 DIRECT 都会强制直连，选择兜底也不会继续匹配。同一域名出现在多个列表时，排序靠前的组生效。

- HTTPDNS 仅拦截列表内的应用解析端点。应用加载异常时可先将 HTTPDNS 改为 DIRECT。该开关不改变客户端 DoH、53 端口接管或其他保护组。
- 防劫持针对已列出的导流域名，无法识别任意劫持行为。隐私保护只转换无条件的域名规则，未使用路径、脚本及第三方上下文过滤。两者均不要求安装证书。
- OneDrive 在微软服务之前，覆盖 onedrive.live.com、1drv.ms、storage.live.com 等。Microsoft 登录和企业 SharePoint 域名仍归微软服务，避免将所有 Office 流量切到网盘出口。

### 选择出口

「🚀 节点选择」默认使用「自动选择」。选择第三项 DIRECT，可让跟随该组的流量直连。有固定出口需求时，在服务组中选「节点选择」，再从「节点选择」进入「全部节点」手动指定线路。改动会影响所有跟随该组的业务。客户端可能保留旧选择，更新后请核对一次。

| 选项 | 工作方式 |
|---|---|
| ⚡ 自动选择 | Surge 使用 Smart。Loon、Mihomo 和兼容版 Stash 使用 URL-Test，间隔 300 秒、容差 80 毫秒 |
| 🔁 故障转移 | 按候选顺序选第一个健康节点，主节点恢复后优先使用它。未配置直连作为备用 |
| 🗂️ 全部节点 | 手动选择，包含未识别的线路 |
| 香港、台湾、日本、新加坡、美国、大陆 | 按名称筛选，在地区内自动选择 |
| 韩国、英国（完整版） | 在对应地区内自动选择 |
| 🌍 其他节点（完整版） | 自动选择未匹配以上地区的节点 |

URL-Test 和故障转移使用同一个连通性测试地址 `https://www.gstatic.com/generate_204`。测试结果不能保证具体平台解锁，也不会迁移已建立的连接。两组均按名称排除大陆回国线路，各节点组过滤常见的流量、到期通知。名称无法保证实际出口，请核对自定义节点名称。回国线路可在「大陆节点」或「全部节点」中选择。精简版仍可在「全部节点」中手选韩国、英国等线路。请勿选择没有可用线路的组。Clash 覆写仅有内联节点时会隐藏空地区组并移除对应选项。若只有回国线路，覆写中的自动选择和故障转移会拒绝请求。静态模板或含远程提供者的覆写无法预知可用地区，导入后请检查节点列表。

### 空组、智能选择和故障转移

- **Mihomo** 的自动选择、故障转移、全部节点和地区组均配置 [empty-fallback: REJECT](https://wiki.metacubex.one/config/proxy-groups/)。使用支持该字段和 PASS 的内核（本地实测 1.19.35）。旧版可能忽略字段。订阅刷新时，URL-Test 可能短暂缓存先前的真实节点，切换并非即时。空组保护只处理候选列表为空的情况，不保证所有节点离线时的行为。
- **Stash** 的[空组可能直连](https://stash.wiki/proxy-protocols/proxy-groups)。公开模板保留 URL-Test。5.1+ 可用下方的 `--stash-smart` 为自动选择和地区组启用 Smart。若要避免订阅更新造成空组，用 `--nodes` 固定节点快照。远程订阅模式无法预判节点变化。
- **Surge** 的自动选择和地区组使用 [Smart](https://manual.nssurge.com/policy-groups/smart.html)，通过「全部节点」引入实际节点。Loon 保持 URL-Test。两端使用动态订阅时，请在首次启用和更新后核对候选，不要选用空组。
- **国内地区优先**仅用于可完整读取节点的 Clash 脚本覆写（无远程提供者）及 Stash、Mihomo 的本地快照。故障转移依次尝试香港、新加坡、日本、台湾、韩国、美国、英国和其他正常代理，同地区保留输入顺序。境外版保留输入顺序。动态订阅由客户端决定实际顺序，不嵌套空地区，也不加 DIRECT 备用。精简版仍可使用未单独显示的地区线路。

### 应用下载、系统更新和驱动

两个场景都默认直连。精简版使用「📥 下载测速」，完整版使用「📥 下载服务」。下载域名优先于应用服务规则，商店浏览、登录、授权及支付仍按原策略处理。已保留的手选出口会覆盖默认值，升级时请确认下载组选中 DIRECT。

| 服务 | 交给下载组 | 继续沿用原策略 |
|---|---|---|
| Apple | App Store 安装包、系统更新目录、固件、系统恢复、开发工具下载 | App Store 浏览、Apple 账户、购买、授权、设备签名验证及音乐 |
| Microsoft | Microsoft Store 包分发、Windows Update、Office、Edge、Visual Studio、.NET 和 Defender 更新 | 商店目录、登录、购买、许可证和 OneDrive |
| Google | Play 下载节点、Android OTA、Chrome 更新、Google 工具安装包 | Play 商店、共享 API、登录、OAuth、支付及 YouTube |
| 其他 | NVIDIA、AMD、Intel、华硕、联想、戴尔等驱动站，以及 Firefox、Brave、JetBrains、Docker 等软件下载 | 厂商官网、账号服务及通用云存储按原规则处理 |

[常规下载列表](rules/list/download.list)与[游戏下载列表](rules/list/game-download.list)共用同一策略组。首次升级请保留本地节点和订阅并更新整份配置或覆写脚本，确保新优先级生效。只刷新旧规则集时，部分下载子域仍可能被上级服务抢先匹配。

规则按请求主机名匹配。同一主机上的不同 URL 路径无法分开，兼有授权和下载用途的共享 API 保留原出口。`gvt1.com` 和 `gvt1-cn.com` 按内容分发域名处理，可能包含其他 Google 资源。若本地网络无法直连下载站，可临时切换下载组；这也会影响游戏下载。

### 游戏平台、下载与更新

**首次升级请先保留本地节点和订阅，更新完整配置或 Clash 覆写脚本。** 仅刷新原规则集不会加入两条新引用。此后客户端按原有周期刷新，无需新增策略组。

| 按匹配顺序 | 精简版 | 完整版 | 国内默认 | 境外默认 |
|---|---|---|---|---|
| [游戏下载与更新](rules/list/game-download.list) | 📥 下载测速 | 📥 下载服务 | 直连 | 直连 |
| [国内游戏平台及国服](rules/list/games-cn.list) | 🇨🇳 中国大陆 | 🇨🇳 中国大陆 | 直连 | 直连 |
| [其余游戏平台](rules/list/category-games.list) | 🌐 国外服务 | 🎮 游戏服务 | 跟随节点选择 | 直连 |

例如 Steam 商店和社区沿用国外游戏出口，SteamPipe、Epic 下载和暴雪补丁优先交给下载组。蒸汽平台、WeGame、米哈游国服和国服战网走中国大陆，HoYoverse 和国际战网走国外游戏出口。改变游戏组不会改变已命中的下载出口。想让下载始终直连，请确认下载组当前选择为 DIRECT，客户端可能保留以前的手选结果。

每 6 小时同步 MetaCubeX 的 [游戏下载](https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geosite/category-game-platforms-download.list)、[国内游戏](https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geosite/category-games-cn.list)、[国服标记](https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geosite/category-games@cn.list) 和综合游戏列表。综合列表中以 `.cn` 结尾的域名也归入国内平台。保留 [LM-Firefly 游戏规则](https://github.com/LM-Firefly/Rules/blob/master/Game.list) 补充，并在[生成脚本](scripts/update.py)中补齐专用更新端点、排除已知商店推荐接口。Steam 等同一专用后缀下的缓存主机会合并。

**识别范围**以域名为准。下载与登录共用主机、直接连接 IP 或尚未收录的 CDN 可能命中后续规则。为避免其他服务误走直连，未将通用 CDN 整段设为下载。

### 其他分流说明

**网易云音乐**在精简版和完整版都使用「📺 国内影音」，默认跟随「🇨🇳 中国大陆」。境外使用时可将国内影音切到大陆节点，网易邮箱仍沿用中国大陆策略。首次升级请保留本地节点并更新整份配置或覆写脚本。只刷新旧规则集能收到新增域名，但不会添加独立的 IP 规则引用。

**分别指定地区**。例如 AI 选「日本节点」，国外影音选「美国节点」，即时通信选「新加坡节点」。完整版可为 Netflix 单选地区，Telegram 默认跟随即时通信。境外只想看国内视频时，将「国内影音」切到「大陆节点」即可，其他大陆网站继续直连。同一地区的服务共享该组当前选中的节点。

**匹配顺序**。私有域名和局域网优先，其次为[个人规则](custom/README.md)、HTTPDNS、防劫持、隐私保护、广告过滤、游戏下载与更新、国内游戏平台、应用及系统下载、AI、GitHub、独立影音平台和 Telegram，随后匹配测速、其他游戏、Google、国内影音、苹果、OneDrive 及微软服务，再匹配国外影音、即时通信、海外域名、大陆域名及大陆 IPv4，最后由「🐟 漏网之鱼」决定出口。GitHub 优先于微软，独立平台优先于国外影音和即时通信。IP 规则使用 no-resolve，不为分流主动解析未知域名。大陆地址表仅含 IPv4，未识别的公网 IPv6 走漏网之鱼。

### 个人规则

在 [custom](custom/README.md) 维护放行、拒绝、直连、代理和 AI 五个列表。修改后推送到 main 自动构建，日更保留源文件。**仓库公开，请把敏感规则保留在客户端本地。**

## 独立规则集

[Loon / Surge 列表](rules/list) 和 [Stash / Clash YAML](rules/yaml) 使用相同文件名。域名 YAML 使用 domain，名称以 -ip 结尾的使用 ipcidr。可在已有配置中单独引用 Raw 地址。

### 广告过滤和漏网之鱼

新版已接入 [anti-AD 列表](rules/list/ads.list) 和 [YAML](rules/yaml/ads.yaml)。从旧版迁移时请移除自行添加的重复 ads 规则，尤其是提前写死 REJECT 的条目。

- **广告过滤**默认拒绝。排查误拦时，Mihomo 可选 PASS 继续分流。其余客户端可临时选 DIRECT 或「🐟 漏网之鱼」，但这会直接指定出口。确认误拦后，建议将具体域名加入优先级更高的本地例外，再恢复 REJECT。域名过滤无法区分同一域名下的视频和广告。
- **🐟 漏网之鱼**接管未匹配的请求，在 Surge、Loon 和 Stash 中也可被防护组主动选作出口。可选择直连、国外服务、节点选择。需要自动切换时可在「节点选择」中选「故障转移」。国内默认跟随国外服务，境外默认直连，不影响已命中的服务。
- Surge 使用 [FINAL 的 dns-failed 参数](https://manual.nssurge.com/rules/final.html)。在匹配 IP 规则时若解析失败，交给「🐟 漏网之鱼」处理。若漏网之鱼选直连，本地 DNS 失败仍可能导致连接失败。

## 更新与维护

GitHub Actions 每 6 小时检查一次上游（北京时间 02:17、08:17、14:17、20:17），也可在 [Actions](https://github.com/Kearney3/MyRules/actions/workflows/daily.yml) 手动执行。实际启动可能延迟。每个数据源锁定到当次提交，下载失败、格式错误、低于最小条数、较上次减少超过 20% 或增加超过 30% 均中止发布，保留上一版。检查失败时查看日志并核对上游变更。内容和来源版本均未变化时不提交。Surge、Stash、Mihomo 和 Clash 覆写每 6 小时刷新远程规则，Loon 按应用设置刷新。两次检查各自计时，上游变动不会即时生效。模板结构变化需要重新导入。

- [SukkaW/Surge 软件下载](https://github.com/SukkaW/Surge/blob/master/Source/domainset/download.conf)和[国内分发](https://github.com/SukkaW/Surge/blob/master/Source/domainset/domestic_cdn_download.conf)来自同一提交。每次按[厂商及专用主机筛选条件](scripts/downloads.py)提取域名，保留精确和后缀语义，与[本地补充](scripts/update.py)合并、去重。新增厂商须先加入筛选范围。归属 Sukka 及贡献者，提取结果按 [AGPL-3.0](licenses/sukka-surge.txt) 提供。
- [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) 的 release 分支提供 private、direct、proxy、cncidr 和 telegramcidr。转换后保留精确域名与后缀语义，IP 加入 no-resolve。[GPL-3.0](licenses/surge-rules.txt)
- [privacy-protection-tools/anti-AD](https://github.com/privacy-protection-tools/anti-AD) 提供 anti-ad-surge.txt，转换为两种广告列表。[MIT](licenses/anti-AD.txt)
- [The EasyList authors](https://easylist.to/) 的 [EasyPrivacy 通用跟踪列表](https://github.com/easylist/easylist/blob/master/easyprivacy/easyprivacy_trackingservers_general.txt) 按提交提取完整的双竖线域名规则并转换为后缀匹配。[授权说明](https://easylist.to/pages/licence.html) · [GPL-3.0](licenses/surge-rules.txt)
- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat/tree/meta/geo/geosite) 提供 OneDrive、GitHub、微软、苹果、YouTube、Spotify、Netflix、Telegram、Google、TikTok、Disney+、Bilibili、Speedtest 和游戏域名，自动转换精确域名及后缀规则。[GPL-3.0](licenses/meta-rules-dat.txt)
- HTTPDNS 端点、防劫持及隐私补充列表参考 [BlockHttpDNS](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/BlockHttpDNS)、[Hijacking](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Hijacking) 和 anti-AD，由本仓库维护，未引入归档仓库作为日更依赖。
- AI、即时通信、国内影音和国外影音由多个 MetaCubeX 列表合并去重，每次从固定快照重建，上游删除的条目也会同步消失，其他来源仍收录的条目除外。各子列表独立校验。国内影音和 AI 另有本地补充，局域网仍由本仓库[手动维护](scripts/update.py)。[清单](rules/manifest.json)记录各来源的固定版本、SHA-256 和条数。
- [LM-Firefly/Rules 的网易云音乐列表](https://github.com/LM-Firefly/Rules/blob/master/Domestic-Services/NeteaseMusic.list) 随定时任务同步。精确域名与后缀合入 [china-media](rules/list/china-media.list)，IP 单独生成 [netease-music-ip](rules/list/netease-music-ip.list)，使用 no-resolve。两者来自同一提交，均排在广告过滤和 HTTPDNS 之后。为减少误分流，排除共享后缀 `163yun.com`、`hz.netease.com`、`mam.netease.com`、`yun-app.net`，不转换 User-Agent 规则。若上游新增超过两个地址的 IP 网段，暂停发布并等待核查。
- 分场景配置及分类设计另参考 [Johnshall/Shadowrocket-ADBlock-Rules-Forever](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever)。
- 设计参考 [GFW 星标列表](https://github.com/stars/Kearney3/lists/gfw) 中的 [powerfullz/override-rules](https://github.com/powerfullz/override-rules) 和 [Aethersailor/Custom_OpenClash_Rules](https://github.com/Aethersailor/Custom_OpenClash_Rules)。未将已归档的 blackmatrix7/ios_rule_script 作为更新依赖。

### LM-Firefly 分流补充

每 6 小时从 [LM-Firefly/Rules](https://github.com/LM-Firefly/Rules) 的同一提交读取[已选列表](scripts/firefly.py)，合入 19 个现有域名规则集。精简版仍为 26 组，完整版仍为 39 组。已有配置刷新远程规则即可生效。新列表须先指定归属，已接入的列表随上游自动增删。

| 现有规则集 | 补充范围 |
|---|---|
| 国内影音、Bilibili | 咪咕、AcFun、快手、酷狗、酷我、喜马拉雅、央视及哔哩哔哩等 |
| 国外影音、YouTube、Netflix、Spotify、Disney+、TikTok | Twitch、Vimeo、DAZN、AbemaTV、KKBOX、TIDAL、各独立平台及专用 CDN |
| AI 服务、即时通信、Telegram | Cursor、Groq、Hugging Face、ElevenLabs、Poe、Slack、Discord 等 |
| GitHub、Google、苹果服务、微软服务 | 各平台专用域名。GitHub Copilot 保留在 GitHub，OneDrive 优先于微软服务 |
| 游戏服务、Speedtest | 游戏综合列表与明确的测速主机。游戏下载和国内游戏平台优先匹配 |
| 中国大陆、国外服务 | 国内网站、开发工具、云服务、国际网站等 |

**合并边界**。新增列表只取精确域名和域名后缀，过滤公共后缀、未知顶级域、部分共享认证、支付及 CDN 域名。跳过进程、关键词、正则、User-Agent 和通用 IP 段，保留原有独立 IP 规则。已命中专用服务的域名优先保留原归属。上游文件缺失、解析异常或条数异常时保留上一版。

[规则清单](rules/manifest.json)中，`base_count` 是补充前条数，`firefly` 按文件记录固定来源、原文校验值、筛选后条数和去重后实际增加的条数。若某个来源已被其他规则完全覆盖，`added` 会是 0。

### 本地使用

使用 Python 3.10+，在仓库根目录运行。个人配置输出到 Git 忽略的 local 目录，文件包含明文订阅地址，请妥善保管。已有同名文件时停止写入。

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/personalize.py surge cn
```

将 surge 换为 loon、stash 或 clash，cn 换为 abroad 即可切换。追加 `--full` 可生成完整版。Stash 5.1+ 和本地快照示例（按需选一条）：

```sh
python scripts/personalize.py stash cn --stash-smart
python scripts/personalize.py stash abroad --full --stash-smart --nodes /path/to/nodes.yaml
python scripts/personalize.py clash cn --nodes /path/to/nodes.yaml
```

`--nodes` 仅接受含顶层 `proxies`、无远程节点提供者的 YAML。只复制节点，不导入输入文件的 DNS、规则或策略组。空候选组保留原名称并仅提供 REJECT。快照包含节点凭据，不能公开分享。节点变更后需重新生成，远程分流规则仍自动更新。未使用 `--nodes` 时按提示输入订阅地址。

维护者修改 scripts 后执行以下命令，避免手改生成文件。

```sh
python scripts/update.py
python scripts/check.py
python scripts/test_labels.py
python scripts/test_sync.py
python scripts/test_firefly.py
python scripts/test_routes.py
python scripts/test_policies.py
python scripts/test_dns.py
python scripts/test_icons.py
python scripts/test_sources.py
node scripts/check-js.js
```

本机安装 Mihomo 或 macOS Surge 时检查脚本会额外调用其配置检查器。静态检查不验证节点可达性。

已安装 Mihomo 时，可运行 `python scripts/test_failover.py`。此测试使用临时目录和本机模拟代理，将探测周期缩短为 2 秒，验证选速、主备切换、恢复和个人规则优先级。
