# MyRules

[![每日构建](https://github.com/Kearney3/MyRules/actions/workflows/daily.yml/badge.svg)](https://github.com/Kearney3/MyRules/actions/workflows/daily.yml) · [上游版本和条数](rules/manifest.json) · [变更记录](https://github.com/Kearney3/MyRules/commits/main/)

同一套规则，按所在地选配置。**模板不含节点**。下载后在本地把 `https://example.invalid/subscription` 替换为对应客户端的 HTTPS 节点订阅，保存并导入。不要把私人链接提交到公开仓库。

| 客户端 | 在中国大陆 | 在境外 | 节点格式 |
|---|---|---|---|
| Loon | [cn.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/loon/cn.conf) | [abroad.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/loon/abroad.conf) | Loon 节点订阅 |
| Surge | [cn.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/surge/cn.conf) | [abroad.conf](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/surge/abroad.conf) | policy-path 支持的外部节点列表 |
| Stash | [cn.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/stash/cn.yaml) | [abroad.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/stash/abroad.yaml) | 含 proxies 的 YAML |
| Clash / Mihomo | [cn.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/clash/cn.yaml) | [abroad.yaml](https://raw.githubusercontent.com/Kearney3/MyRules/main/profiles/clash/abroad.yaml) | 含 proxies 的 YAML，需支持 rule-providers 和 proxy-providers |

**已有 Clash Verge Rev 订阅**可直接添加[脚本覆写](https://raw.githubusercontent.com/Kearney3/MyRules/main/scripts/override.js)。脚本保留原有节点和节点提供者，替换策略组、规则集和规则，切换为规则模式。境外使用时将顶部 scene 改成 `"abroad"`。如果 DNS、链式代理等引用了旧策略组名，请先调整引用。

## 服务分流与地区节点

更新旧配置时，请重新下载模板并填入原订阅，或更新 Clash 覆写脚本。仅刷新规则集不会创建新策略组。

| 策略组 | 国内默认 | 境外默认 | 覆盖范围 |
|---|---|---|---|
| 大陆 | 直连 | 直连 | 大陆域名和已知大陆 IPv4 |
| 海外 | 节点 | 直连 | 海外域名和未命中流量 |
| 微软服务 | 直连 | 直连 | Microsoft 365、OneDrive、Windows 等 |
| 苹果服务 | 直连 | 直连 | Apple、iCloud、App Store 等 |
| 国内媒体 | 跟随大陆 | 跟随大陆 | 哔哩哔哩、爱奇艺、腾讯视频、优酷、芒果 TV、网易云音乐等 |
| GitHub | 跟随海外 | 跟随海外 | 主站、API、Raw、Pages、资源和 Copilot 等 |
| AI | 跟随海外 | 跟随海外 | ChatGPT、Claude、Gemini 等 |
| 影音 | 跟随海外 | 跟随海外 | 影音通用选择、Disney+ 等 |
| YouTube、Spotify、Netflix | 各自跟随影音 | 各自跟随影音 | 三组可分别指定地区 |
| 通讯 | 跟随海外 | 跟随海外 | WhatsApp、Signal、Discord 等 |
| Telegram | 跟随通讯 | 跟随通讯 | Telegram 域名及 IPv4、IPv6 网段 |

**选择出口**。「节点」默认使用「全部节点」，也可选香港、台湾、日本、韩国、新加坡、美国、英国或中国大陆。地区组按照订阅名称中的地区、城市、代码和旗帜筛选，组内手选节点。无法识别的线路仍在「全部节点」。名称不代表真实出口，未匹配到线路的地区请勿选用。Clash 覆写仅有内联节点时会隐藏空地区组。

**分别指定地区**。例如 GitHub 选「日本节点」，Netflix 选「美国节点」，Telegram 选「新加坡节点」。境外只想看国内视频时，将「国内媒体」切到「大陆节点」即可，其他大陆网站继续直连。同一地区的服务共享该组当前选中的节点。

**匹配顺序**。私有域名和局域网优先，其次为 AI、GitHub、独立影音平台、Telegram 域名和 IP、国内媒体、苹果服务、微软服务，再匹配通用影音、通讯、海外域名、大陆域名及大陆 IPv4，最后由海外兜底。GitHub 优先于微软，独立平台优先于通用影音和通讯。IP 规则使用 no-resolve，不为分流主动解析未知域名。大陆地址表仅含 IPv4，未识别的公网 IPv6 走兜底。

## 独立规则集

[Loon / Surge 列表](rules/list) 和 [Stash / Clash YAML](rules/yaml) 使用相同文件名。域名 YAML 使用 domain，名称以 -ip 结尾的使用 ipcidr。可在已有配置中单独引用 Raw 地址。

广告过滤默认关闭，避免误拦登录、支付或视频。按需将下列规则放在私有网络之后、业务规则之前。

**Surge** 在 [Rule] 中加入

```ini
RULE-SET,https://raw.githubusercontent.com/Kearney3/MyRules/main/rules/list/ads.list,REJECT,update-interval=86400
```

**Loon** 在 [Remote Rule] 中加入

```ini
https://raw.githubusercontent.com/Kearney3/MyRules/main/rules/list/ads.list,policy=REJECT,tag=ads,enabled=true
```

**Stash / Clash** 将下列条目合入原有同名字段，保留其他条目。

```yaml
rule-providers:
  ads:
    type: http
    behavior: domain
    url: https://raw.githubusercontent.com/Kearney3/MyRules/main/rules/yaml/ads.yaml
    path: ./ruleset/myrules-ads.yaml
    interval: 86400
rules:
  - RULE-SET,ads,REJECT
```

## 更新与维护

GitHub Actions 每天北京时间 08:17 计划运行，也可在 [Actions](https://github.com/Kearney3/MyRules/actions/workflows/daily.yml) 手动执行。实际启动可能延迟。每个数据源锁定到当次提交，下载失败、格式错误、低于最小条数、较上次减少超过 20% 或增加超过 30% 均中止发布，保留上一版。检查失败时查看日志并核对上游变更。内容和来源版本均未变化时不提交。客户端独立刷新远程规则，Loon 按应用设置刷新。模板结构变化需要重新导入。

- [Loyalsoldier/surge-rules](https://github.com/Loyalsoldier/surge-rules) 的 release 分支提供 private、direct、proxy、cncidr 和 telegramcidr。转换后保留精确域名与后缀语义，IP 加入 no-resolve。[GPL-3.0](licenses/surge-rules.txt)
- [privacy-protection-tools/anti-AD](https://github.com/privacy-protection-tools/anti-AD) 提供 anti-ad-surge.txt，转换为两种广告列表。[MIT](licenses/anti-AD.txt)
- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat/tree/meta/geo/geosite) 提供 GitHub、微软、苹果、YouTube、Spotify、Netflix 和 Telegram 域名，每日转换精确域名及后缀规则。[GPL-3.0](licenses/meta-rules-dat.txt)
- 国内媒体、AI、通用影音、通讯域名及局域网地址由本仓库[手动维护](scripts/update.py)，每日重建。每个来源的原始内容 SHA-256、固定版本链接及生成条数见[清单](rules/manifest.json)。
- 设计参考 [GFW 星标列表](https://github.com/stars/Kearney3/lists/gfw) 中的 [powerfullz/override-rules](https://github.com/powerfullz/override-rules) 和 [Aethersailor/Custom_OpenClash_Rules](https://github.com/Aethersailor/Custom_OpenClash_Rules)。未将已归档的 blackmatrix7/ios_rule_script 作为更新依赖。

### 本地使用

使用 Python 3.10+，在仓库根目录运行。个人配置输出到 Git 忽略的 local 目录，文件包含明文订阅地址，请妥善保管。已有同名文件时停止写入。

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/personalize.py surge cn
```

将 surge 换为 loon、stash 或 clash，cn 换为 abroad 即可切换。维护者修改 scripts 后执行以下命令，避免手改生成文件。

```sh
python scripts/update.py
python scripts/check.py
python scripts/test_routes.py
node scripts/check-js.js
```

本机安装 Mihomo 或 macOS Surge 时检查脚本会额外调用其配置检查器。静态检查不验证节点可达性。
