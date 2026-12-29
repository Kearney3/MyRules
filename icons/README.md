# MyRules 图标集

[图标集订阅地址](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/MyRules.json) · [PNG 文件](png)

![MyRules 图标预览](preview.png)

前 40 项对应精简版和完整版的全部策略组，名称与菜单一致。🐟 漏网之鱼使用 [蓝底白鱼](png/fish.png)，旧版 final.png 同步更新。

共 123 个条目、122 枚不同的 128 × 128 透明圆角 PNG。台湾节点与大陆节点共用 cn.png，旧地址 tw.png 也返回同一图案。地区采用扁平简化标识，名称与节点筛选保持独立。图标库还包含按需选用的开发、AI、云服务、社交、游戏和影音图标，不会额外创建策略组。两版配置都直接引用单个 PNG，无需先导入图标集。支持自定义图标集的客户端可复制上方订阅地址。图标显示取决于客户端及其版本，Mihomo 内核本身没有图形界面。

| 客户端 | 配置字段 |
|---|---|
| [Surge](https://manual.nssurge.com/policy-groups/parameters.html) | icon-url，另设常用、服务、防护、最终分流、地区、节点切换分类 |
| [Loon](https://nsloon.app/docs/Policy/policygroup/) | img-url |
| [Stash](https://stash.wiki/configuration/proxy-group-icon) 和 [Mihomo](https://wiki.metacubex.one/en/example/conf/) | icon |

## 素材和维护

通用线形图标来自 [Lucide](https://lucide.dev/)（[许可](../licenses/lucide.txt)），地区标识、鱼形和下载收件箱由构建脚本绘制，部分服务标识来自 [Simple Icons](https://simpleicons.org/)（[许可](../licenses/simple-icons.md)）。商标归各自权利人所有，仅用于标识相关服务。微软、OneDrive 和 Disney+ 分别使用窗口、云和城堡图形。

在仓库根目录运行以下命令重建图标。依赖安装到临时目录，日更直接读取已提交的清单和 PNG。

```sh
tools_dir=$(mktemp -d)
npm install --prefix "$tools_dir" --ignore-scripts @resvg/resvg-js@2.6.2 lucide-static@1.96.0 simple-icons@16.42.0
NODE_PATH="$tools_dir/node_modules" node icons/build.cjs
python scripts/profiles.py
python scripts/test_icons.py
```

策略组名称、Emoji 和顺序由 [labels.json](labels.json) 统一定义。构建脚本同步生成订阅清单、预览、下方链接和 Clash 覆写映射。CI 会比对配置、清单和覆写脚本。

## 可选图标

点击名称打开原始 PNG，复制链接即可单独使用。

<!-- catalog -->
[🚀 节点选择](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/rocket.png) · [🇨🇳 中国大陆](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/china.png) · [🌐 国外服务](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/world.png) · [🤖 AI 服务](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/robot.png) · [🐙 GitHub](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/github.png) · [🔎 Google](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/google.png)

[🍎 苹果服务](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/apple.png) · [🪟 微软服务](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/microsoft.png) · [☁️ OneDrive](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/onedrive.png) · [📺 国内影音](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/china-media.png) · [📹 Bilibili](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/bilibili.png) · [🎬 国外影音](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/media.png)

[▶️ YouTube](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/youtube.png) · [🍿 Netflix](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/netflix.png) · [🎵 Spotify](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/spotify.png) · [🏰 Disney+](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/disney.png) · [🎶 TikTok](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/tiktok.png) · [💬 即时通信](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/chat.png)

[✈️ Telegram](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/telegram.png) · [🎮 游戏服务](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/games.png) · [📥 下载测速](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/inbox.png) · [📥 下载服务](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/download.png) · [⏱️ Speedtest](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/speedtest.png) · [🚫 广告过滤](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ads.png)

[🛡️ 隐私保护](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/shield.png) · [🔒 防劫持](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/lock.png) · [🧭 HTTPDNS](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/compass.png) · [🐟 漏网之鱼](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/fish.png) · [🇭🇰 香港节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/hk.png) · [🇨🇳 台湾节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/cn.png)

[🇯🇵 日本节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/jp.png) · [🇰🇷 韩国节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/kr.png) · [🇸🇬 新加坡节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/sg.png) · [🇺🇸 美国节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/us.png) · [🇬🇧 英国节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/gb.png) · [🇨🇳 大陆节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/cn.png)

[🌍 其他节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/earth.png) · [🗂️ 全部节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/folders.png) · [⚡ 自动选择](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/auto.png) · [🔁 故障转移](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/fallback.png) · [法国节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/fr.png) · [德国节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/de.png)

[意大利节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/it.png) · [荷兰节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/nl.png) · [俄罗斯节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ru.png) · [印度节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/in.png) · [印度尼西亚节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/id.png) · [波兰节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/pl.png)

[乌克兰节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ua.png) · [越南节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/vn.png) · [泰国节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/th.png) · [瑞典节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/se.png) · [芬兰节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/fi.png) · [瑞士节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ch.png)

[西班牙节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/es.png) · [爱尔兰节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ie.png) · [比利时节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/be.png) · [奥地利节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/at.png) · [丹麦节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/dk.png) · [巴西节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/br.png)

[土耳其节点](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/tr.png) · [Instagram](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/instagram.png) · [WhatsApp](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/whatsapp.png) · [Reddit](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/reddit.png) · [Twitch](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/twitch.png) · [Discord](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/discord.png)

[Signal](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/signal.png) · [X](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/x.png) · [Facebook](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/facebook.png) · [微信](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/wechat.png) · [LINE](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/line.png) · [ProtonMail](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/protonmail.png)

[Gmail](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/gmail.png) · [Chrome](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googlechrome.png) · [Google云端硬盘](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googledrive.png) · [GooglePlay](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googleplay.png) · [GoogleCloud](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googlecloud.png) · [Gemini](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googlegemini.png)

[Claude](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/claude.png) · [Anthropic](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/anthropic.png) · [Perplexity](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/perplexity.png) · [HuggingFace](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/huggingface.png) · [Cloudflare](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/cloudflare.png) · [Docker](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/docker.png)

[GitLab](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/gitlab.png) · [Bitbucket](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/bitbucket.png) · [npm](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/npm.png) · [Python](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/python.png) · [Linux](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/linux.png) · [Android](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/android.png)

[Steam](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/steam.png) · [EpicGames](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/epicgames.png) · [PlayStation](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/playstation.png) · [Ubisoft](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ubisoft.png) · [Crunchyroll](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/crunchyroll.png) · [Plex](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/plex.png)

[Emby](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/emby.png) · [Jellyfin](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/jellyfin.png) · [SoundCloud](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/soundcloud.png) · [Deezer](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/deezer.png) · [HBO](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/hbo.png) · [Max](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/max.png)

[AppleMusic](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/applemusic.png) · [AppleTV](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/appletv.png) · [知乎](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/zhihu.png) · [百度](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/baidu.png) · [阿里云](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/alibabacloud.png) · [ChatGPT](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/chatgpt.png)

[开发工具](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/developer.png) · [云存储](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/storage.png) · [局域网](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/lan.png) · [邮件](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/mail.png) · [白名单](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/allow.png) · [屏蔽列表](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/block.png)

[RSS](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/rss.png) · [音乐](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/music.png) · [购物](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/shopping.png) · [DNS](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/dns.png) · [直连](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/direct.png) · [代理](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/proxy.png)

[回国](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/return-cn.png) · [故障诊断](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/diagnostics.png) · [订阅](https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/subscription.png)
