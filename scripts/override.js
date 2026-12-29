// Clash Verge Rev 脚本覆写。境外使用时改为 "abroad"。
const scene = "cn";
const full = false; // 改成 true 保留独立平台策略组。
const labels = {
  "节点": "🚀 节点选择",
  "大陆": "🇨🇳 中国大陆",
  "海外": "🌐 国外服务",
  "AI": "🤖 AI 服务",
  "GitHub": "🐙 GitHub",
  "Google": "🔎 Google",
  "苹果服务": "🍎 苹果服务",
  "微软服务": "🪟 微软服务",
  "OneDrive": "☁️ OneDrive",
  "国内媒体": "📺 国内影音",
  "Bilibili": "📹 Bilibili",
  "影音": "🎬 国外影音",
  "YouTube": "▶️ YouTube",
  "Netflix": "🍿 Netflix",
  "Spotify": "🎵 Spotify",
  "Disney+": "🏰 Disney+",
  "TikTok": "🎶 TikTok",
  "通讯": "💬 即时通信",
  "Telegram": "✈️ Telegram",
  "游戏服务": "🎮 游戏服务",
  "下载测速": "📥 下载测速",
  "下载服务": "📥 下载服务",
  "Speedtest": "⏱️ Speedtest",
  "广告过滤": "🚫 广告过滤",
  "隐私保护": "🛡️ 隐私保护",
  "防劫持": "🔒 防劫持",
  "HTTPDNS": "🧭 HTTPDNS",
  "兜底": "🐟 漏网之鱼",
  "香港节点": "🇭🇰 香港节点",
  "台湾节点": "🇨🇳 台湾节点",
  "日本节点": "🇯🇵 日本节点",
  "韩国节点": "🇰🇷 韩国节点",
  "新加坡节点": "🇸🇬 新加坡节点",
  "美国节点": "🇺🇸 美国节点",
  "英国节点": "🇬🇧 英国节点",
  "大陆节点": "🇨🇳 大陆节点",
  "其他节点": "🌍 其他节点",
  "全部节点": "🗂️ 全部节点",
  "自动选择": "⚡ 自动选择",
  "故障转移": "🔁 故障转移"
};
const icons = {
  "节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/rocket.png",
  "大陆": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/china.png",
  "海外": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/world.png",
  "AI": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/robot.png",
  "GitHub": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/github.png",
  "Google": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/google.png",
  "苹果服务": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/apple.png",
  "微软服务": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/microsoft.png",
  "OneDrive": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/onedrive.png",
  "国内媒体": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/china-media.png",
  "Bilibili": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/bilibili.png",
  "影音": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/media.png",
  "YouTube": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/youtube.png",
  "Netflix": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/netflix.png",
  "Spotify": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/spotify.png",
  "Disney+": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/disney.png",
  "TikTok": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/tiktok.png",
  "通讯": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/chat.png",
  "Telegram": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/telegram.png",
  "游戏服务": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/games.png",
  "下载测速": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/inbox.png",
  "下载服务": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/download.png",
  "Speedtest": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/speedtest.png",
  "广告过滤": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ads.png",
  "隐私保护": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/shield.png",
  "防劫持": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/lock.png",
  "HTTPDNS": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/compass.png",
  "兜底": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/fish.png",
  "香港节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/hk.png",
  "台湾节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/cn.png",
  "日本节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/jp.png",
  "韩国节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/kr.png",
  "新加坡节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/sg.png",
  "美国节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/us.png",
  "英国节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/gb.png",
  "大陆节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/cn.png",
  "其他节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/earth.png",
  "全部节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/folders.png",
  "自动选择": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/auto.png",
  "故障转移": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/fallback.png",
  "法国节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/fr.png",
  "德国节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/de.png",
  "意大利节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/it.png",
  "荷兰节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/nl.png",
  "俄罗斯节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ru.png",
  "印度节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/in.png",
  "印度尼西亚节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/id.png",
  "波兰节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/pl.png",
  "乌克兰节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ua.png",
  "越南节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/vn.png",
  "泰国节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/th.png",
  "瑞典节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/se.png",
  "芬兰节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/fi.png",
  "瑞士节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ch.png",
  "西班牙节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/es.png",
  "爱尔兰节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ie.png",
  "比利时节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/be.png",
  "奥地利节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/at.png",
  "丹麦节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/dk.png",
  "巴西节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/br.png",
  "土耳其节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/tr.png",
  "Instagram": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/instagram.png",
  "WhatsApp": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/whatsapp.png",
  "Reddit": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/reddit.png",
  "Twitch": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/twitch.png",
  "Discord": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/discord.png",
  "Signal": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/signal.png",
  "X": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/x.png",
  "Facebook": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/facebook.png",
  "微信": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/wechat.png",
  "LINE": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/line.png",
  "ProtonMail": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/protonmail.png",
  "Gmail": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/gmail.png",
  "Chrome": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googlechrome.png",
  "Google云端硬盘": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googledrive.png",
  "GooglePlay": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googleplay.png",
  "GoogleCloud": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googlecloud.png",
  "Gemini": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/googlegemini.png",
  "Claude": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/claude.png",
  "Anthropic": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/anthropic.png",
  "Perplexity": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/perplexity.png",
  "HuggingFace": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/huggingface.png",
  "Cloudflare": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/cloudflare.png",
  "Docker": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/docker.png",
  "GitLab": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/gitlab.png",
  "Bitbucket": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/bitbucket.png",
  "npm": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/npm.png",
  "Python": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/python.png",
  "Linux": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/linux.png",
  "Android": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/android.png",
  "Steam": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/steam.png",
  "EpicGames": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/epicgames.png",
  "PlayStation": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/playstation.png",
  "Ubisoft": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ubisoft.png",
  "Crunchyroll": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/crunchyroll.png",
  "Plex": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/plex.png",
  "Emby": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/emby.png",
  "Jellyfin": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/jellyfin.png",
  "SoundCloud": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/soundcloud.png",
  "Deezer": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/deezer.png",
  "HBO": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/hbo.png",
  "Max": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/max.png",
  "AppleMusic": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/applemusic.png",
  "AppleTV": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/appletv.png",
  "知乎": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/zhihu.png",
  "百度": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/baidu.png",
  "阿里云": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/alibabacloud.png",
  "ChatGPT": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/chatgpt.png",
  "开发工具": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/developer.png",
  "云存储": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/storage.png",
  "局域网": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/lan.png",
  "邮件": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/mail.png",
  "白名单": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/allow.png",
  "屏蔽列表": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/block.png",
  "RSS": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/rss.png",
  "音乐": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/music.png",
  "购物": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/shopping.png",
  "DNS": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/dns.png",
  "直连": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/direct.png",
  "代理": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/proxy.png",
  "回国": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/return-cn.png",
  "故障诊断": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/diagnostics.png",
  "订阅": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/subscription.png"
};
const merge = {
  "YouTube": "影音",
  "Netflix": "影音",
  "Spotify": "影音",
  "TikTok": "影音",
  "Disney+": "影音",
  "Telegram": "通讯",
  "Bilibili": "国内媒体",
  "Google": "海外",
  "游戏服务": "海外",
  "Speedtest": "下载测速",
  "下载服务": "下载测速"
};

const regions = {"香港节点": "(?i)(香港|港島|港岛|Hong[ -]?Kong|🇭🇰|(^|[^a-z])(HK|HKG)([^a-z]|$))", "台湾节点": "(?i)(台湾|台灣|臺灣|台北|臺北|高雄|Taiwan|Taipei|🇹🇼|(^|[^a-z])(TW|TWN|TPE)([^a-z]|$))", "日本节点": "(?i)(日本|东京|東京|大阪|Japan|Tokyo|Osaka|🇯🇵|(^|[^a-z])(JP|JPN|NRT|KIX)([^a-z]|$))", "韩国节点": "(?i)(韩国|韓國|首尔|首爾|釜山|Korea|Seoul|🇰🇷|(^|[^a-z])(KR|KOR|ICN)([^a-z]|$))", "新加坡节点": "(?i)(新加坡|狮城|獅城|Singapore|🇸🇬|(^|[^a-z])(SG|SGP|SIN)([^a-z]|$))", "美国节点": "(?i)(美国|美國|洛杉矶|洛杉磯|纽约|紐約|西雅图|硅谷|United States|Los Angeles|San Jose|Seattle|New York|🇺🇸|(^|[^a-z])(US|USA|LAX|SJC|SEA|NYC)([^a-z]|$))", "英国节点": "(?i)(英国|英國|伦敦|倫敦|United Kingdom|London|🇬🇧|(^|[^a-z])(UK|GB|GBR|LHR)([^a-z]|$))", "大陆节点": "(?i)(中国大陆|中國大陸|大陆|大陸|回国|回國|北京|上海|广州|廣州|深圳|Mainland China|Beijing|Shanghai|Guangzhou|Shenzhen|🇨🇳|(^|[^a-z])(CN|CHN|SHA|PEK)([^a-z]|$))", "其他节点": "(?i)^(?!.*(?:(香港|港島|港岛|Hong[ -]?Kong|🇭🇰|(^|[^a-z])(HK|HKG)([^a-z]|$))|(台湾|台灣|臺灣|台北|臺北|高雄|Taiwan|Taipei|🇹🇼|(^|[^a-z])(TW|TWN|TPE)([^a-z]|$))|(日本|东京|東京|大阪|Japan|Tokyo|Osaka|🇯🇵|(^|[^a-z])(JP|JPN|NRT|KIX)([^a-z]|$))|(韩国|韓國|首尔|首爾|釜山|Korea|Seoul|🇰🇷|(^|[^a-z])(KR|KOR|ICN)([^a-z]|$))|(新加坡|狮城|獅城|Singapore|🇸🇬|(^|[^a-z])(SG|SGP|SIN)([^a-z]|$))|(美国|美國|洛杉矶|洛杉磯|纽约|紐約|西雅图|硅谷|United States|Los Angeles|San Jose|Seattle|New York|🇺🇸|(^|[^a-z])(US|USA|LAX|SJC|SEA|NYC)([^a-z]|$))|(英国|英國|伦敦|倫敦|United Kingdom|London|🇬🇧|(^|[^a-z])(UK|GB|GBR|LHR)([^a-z]|$))|(中国大陆|中國大陸|大陆|大陸|回国|回國|北京|上海|广州|廣州|深圳|Mainland China|Beijing|Shanghai|Guangzhou|Shenzhen|🇨🇳|(^|[^a-z])(CN|CHN|SHA|PEK)([^a-z]|$)))).+$"};
const domestic = {"节点": ["自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "DIRECT"],
  "大陆": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "海外": ["节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "微软服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "OneDrive": ["微软服务", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "苹果服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "国内媒体": ["大陆", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Google": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "TikTok": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Disney+": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Bilibili": ["国内媒体", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Speedtest": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "下载服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "游戏服务": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "GitHub": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "AI": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "影音": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "YouTube": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Spotify": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Netflix": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "通讯": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Telegram": ["通讯", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "兜底": ["海外", "DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "广告过滤": ["REJECT", "DIRECT", "兜底"],
  "隐私保护": ["REJECT", "DIRECT", "兜底"],
  "防劫持": ["REJECT", "DIRECT", "兜底"],
  "HTTPDNS": ["REJECT", "DIRECT", "兜底"]};
const abroad = {"节点": ["自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "DIRECT"],
  "大陆": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "海外": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "微软服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "OneDrive": ["微软服务", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "苹果服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "国内媒体": ["大陆", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Google": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "TikTok": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Disney+": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Bilibili": ["国内媒体", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Speedtest": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "下载服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "游戏服务": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "GitHub": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "AI": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "影音": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "YouTube": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Spotify": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Netflix": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "通讯": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "Telegram": ["通讯", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "兜底": ["DIRECT", "海外", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点"],
  "广告过滤": ["REJECT", "DIRECT", "兜底"],
  "隐私保护": ["REJECT", "DIRECT", "兜底"],
  "防劫持": ["REJECT", "DIRECT", "兜底"],
  "HTTPDNS": ["REJECT", "DIRECT", "兜底"]};
const routes = [["private", "DIRECT"],
  ["lan-ip", "DIRECT"],
  ["custom-allow", "DIRECT"],
  ["custom-reject", "REJECT"],
  ["custom-direct", "DIRECT"],
  ["custom-proxy", "节点"],
  ["custom-ai", "AI"],
  ["httpdns", "HTTPDNS"],
  ["httpdns-ip", "HTTPDNS"],
  ["hijack", "防劫持"],
  ["privacy", "隐私保护"],
  ["privacy-extra", "隐私保护"],
  ["ads", "广告过滤"],
  ["game-download", "下载服务"],
  ["games-cn", "大陆"],
  ["download", "下载服务"],
  ["ai", "AI"],
  ["github", "GitHub"],
  ["youtube", "YouTube"],
  ["spotify", "Spotify"],
  ["netflix", "Netflix"],
  ["telegram", "Telegram"],
  ["telegram-ip", "Telegram"],
  ["bilibili", "Bilibili"],
  ["disney", "Disney+"],
  ["tiktok", "TikTok"],
  ["speedtest", "Speedtest"],
  ["category-games", "游戏服务"],
  ["google", "Google"],
  ["china-media", "国内媒体"],
  ["netease-music-ip", "国内媒体"],
  ["apple", "苹果服务"],
  ["onedrive", "OneDrive"],
  ["microsoft", "微软服务"],
  ["media", "影音"],
  ["chat", "通讯"],
  ["global", "海外"],
  ["china", "大陆"],
  ["china-ip", "大陆"]];

const cnDNS = {
  "enable": true,
  "default-nameserver": [
    "https://223.5.5.5/dns-query",
    "https://1.12.12.12/dns-query"
  ],
  "nameserver": [
    "https://223.5.5.5/dns-query",
    "https://1.12.12.12/dns-query"
  ],
  "proxy-server-nameserver": [
    "https://223.5.5.5/dns-query",
    "https://1.12.12.12/dns-query"
  ],
  "nameserver-policy": {
    "+.lan": "system",
    "+.local": "system",
    "+.home.arpa": "system",
    "+.home": "system",
    "+.router.asus.com": "system",
    "+.routerlogin.net": "system",
    "+.orbilogin.com": "system",
    "+.router.synology.com": "system",
    "+.miwifi.com": "system",
    "+.tplogin.cn": "system",
    "+.tplinklogin.net": "system",
    "+.melogin.cn": "system",
    "+.falogin.cn": "system",
    "+.linksyssmartwifi.com": "system",
    "+.taobao.com": "https://223.5.5.5/dns-query",
    "+.tmall.com": "https://223.5.5.5/dns-query",
    "+.jd.com": "https://223.5.5.5/dns-query",
    "+.qq.com": "https://223.5.5.5/dns-query",
    "+.tencent.com": "https://223.5.5.5/dns-query",
    "+.alicdn.com": "https://223.5.5.5/dns-query",
    "+.aliyun.com": "https://223.5.5.5/dns-query",
    "+.weixin.com": "https://223.5.5.5/dns-query",
    "+.bilibili.com": "https://223.5.5.5/dns-query",
    "+.bilivideo.com": "https://223.5.5.5/dns-query",
    "+.163.com": "https://1.12.12.12/dns-query",
    "+.126.com": "https://1.12.12.12/dns-query",
    "+.126.net": "https://1.12.12.12/dns-query",
    "+.127.net": "https://1.12.12.12/dns-query",
    "+.netease.com": "https://1.12.12.12/dns-query",
    "+.mi.com": "https://1.12.12.12/dns-query",
    "+.xiaomi.com": "https://1.12.12.12/dns-query",
    "+.dl.google.com": "https://1.12.12.12/dns-query",
    "+.dl.l.google.com": "https://1.12.12.12/dns-query"
  }
};
const abroadDNS = {
  "enable": true,
  "default-nameserver": [
    "https://1.1.1.1/dns-query",
    "https://8.8.8.8/dns-query"
  ],
  "nameserver": [
    "https://1.1.1.1/dns-query",
    "https://8.8.8.8/dns-query"
  ],
  "proxy-server-nameserver": [
    "https://1.1.1.1/dns-query",
    "https://8.8.8.8/dns-query"
  ],
  "nameserver-policy": {
    "+.lan": "system",
    "+.local": "system",
    "+.home.arpa": "system",
    "+.home": "system",
    "+.router.asus.com": "system",
    "+.routerlogin.net": "system",
    "+.orbilogin.com": "system",
    "+.router.synology.com": "system",
    "+.miwifi.com": "system",
    "+.tplogin.cn": "system",
    "+.tplinklogin.net": "system",
    "+.melogin.cn": "system",
    "+.falogin.cn": "system",
    "+.linksyssmartwifi.com": "system"
  }
};

function main(config) {
  const nodes = (config.proxies || []).map(p => p.name);
  const providers = Object.keys(config["proxy-providers"] || {});
  if (!nodes.length && !providers.length) throw new Error("订阅没有节点或节点提供者");
  const policies = {...(scene === "cn" ? domestic : abroad)};
  if (!full) {
    policies["下载测速"] = policies["下载服务"];
    for (const name of Object.keys(merge)) delete policies[name];
  }
  const names = ["全部节点", "自动选择", "故障转移", ...Object.keys(regions), ...Object.keys(policies)];
  if (nodes.some(n => names.includes(n) || Object.values(labels).includes(n))) throw new Error("节点与策略组重名，请先重命名节点");
  const groups = [];
  for (const [name, filter] of Object.entries({"全部节点": "", "自动选择": "", "故障转移": "", ...regions})) {
    const group = {name, type: "select"};
    if (name !== "全部节点") {
      group.type = name === "故障转移" ? "fallback" : "url-test";
      group.url = "https://www.gstatic.com/generate_204";
      group.interval = 300;
      if (group.type === "url-test") group.tolerance = 80;
    }
    const regex = new RegExp(filter.replace(/^\(\?i\)/, ""), "i");
    const matched = nodes.filter(n => regex.test(n));
    if (matched.length) group.proxies = matched;
    if (providers.length) {
      group.use = providers;
      if (filter) group.filter = filter;
    } else if (!matched.length) continue;
    groups.push(group);
  }
  const available = new Set(groups.map(g => g.name));
  for (const [name, choices] of Object.entries(policies)) {
    const proxies = choices.filter(n => !(n in regions) || available.has(n));
    groups.push({name, type: "select", proxies});
  }
  const order = Object.keys(labels);
  groups.sort((a, b) => order.indexOf(a.name) - order.indexOf(b.name));
  for (const group of groups) {
    group.icon = icons[group.name];
    if (policies[group.name]) group.proxies = group.proxies.map(p => labels[p] || p);
    group.name = labels[group.name];
  }
  config["proxy-groups"] = groups;
  config.mode = "rule";
  // Keep listener, IP mode and fake-IP settings. Replace upstreams and stale domain routes.
  const dns = {...(config.dns || {})};
  for (const key of ["fallback", "fallback-filter", "direct-nameserver",
                     "proxy-server-nameserver-policy", "direct-nameserver-follow-policy"]) delete dns[key];
  config.dns = {...dns, ...(scene === "cn" ? cnDNS : abroadDNS)};
  config["rule-providers"] = {};
  config.rules = routes.map(([name, target]) => {
    const policy = full ? target : (merge[target] || target);
    const ip = name.endsWith("-ip");
    config["rule-providers"][name] = {
      type: "http", behavior: ip ? "ipcidr" : "domain", interval: 21600,
      url: "https://raw.githubusercontent.com/Kearney3/MyRules/main/rules/yaml/" + name + ".yaml",
      path: "./ruleset/myrules-" + name + ".yaml"
    };
    return "RULE-SET," + name + "," + (labels[policy] || policy) + (ip ? ",no-resolve" : "");
  });
  config.rules.push("MATCH," + labels["兜底"]);
  return config;
}
