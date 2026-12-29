// Clash Verge Rev 脚本覆写。境外使用时改为 "abroad"。
const scene = "cn";
const full = false; // 改成 true 保留独立平台策略组。
const icons = {
  "节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/nodes.png",
  "自动选择": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/auto.png",
  "故障转移": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/fallback.png",
  "全部节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/manual.png",
  "大陆": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/mainland.png",
  "海外": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/world.png",
  "兜底": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/final.png",
  "个人节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/personal.png",
  "香港节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/hk.png",
  "台湾节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/tw.png",
  "日本节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/jp.png",
  "韩国节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/kr.png",
  "新加坡节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/sg.png",
  "美国节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/us.png",
  "英国节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/gb.png",
  "大陆节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/cn.png",
  "其他节点": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/others.png",
  "广告过滤": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ads.png",
  "隐私保护": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/privacy.png",
  "防劫持": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/hijack.png",
  "HTTPDNS": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/httpdns.png",
  "AI": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/ai.png",
  "GitHub": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/github.png",
  "微软服务": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/microsoft.png",
  "OneDrive": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/onedrive.png",
  "苹果服务": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/apple.png",
  "国内媒体": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/china-media.png",
  "影音": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/media.png",
  "通讯": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/chat.png",
  "下载测速": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/transfer.png",
  "Google": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/google.png",
  "Telegram": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/telegram.png",
  "YouTube": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/youtube.png",
  "Spotify": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/spotify.png",
  "Netflix": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/netflix.png",
  "TikTok": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/tiktok.png",
  "Disney+": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/disney.png",
  "Bilibili": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/bilibili.png",
  "Speedtest": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/speedtest.png",
  "下载服务": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/download.png",
  "游戏服务": "https://raw.githubusercontent.com/Kearney3/MyRules/main/icons/png/games.png"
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

const regions = {"香港节点": "(?i)(香港|港島|港岛|Hong[ -]?Kong|🇭🇰|(^|[^a-z])(HK|HKG)([^a-z]|$))", "台湾节点": "(?i)(台湾|台灣|臺灣|台北|臺北|高雄|Taiwan|Taipei|🇹🇼|(^|[^a-z])(TW|TWN|TPE)([^a-z]|$))", "日本节点": "(?i)(日本|东京|東京|大阪|Japan|Tokyo|Osaka|🇯🇵|(^|[^a-z])(JP|JPN|NRT|KIX)([^a-z]|$))", "韩国节点": "(?i)(韩国|韓國|首尔|首爾|釜山|Korea|Seoul|🇰🇷|(^|[^a-z])(KR|KOR|ICN)([^a-z]|$))", "新加坡节点": "(?i)(新加坡|狮城|獅城|Singapore|🇸🇬|(^|[^a-z])(SG|SGP|SIN)([^a-z]|$))", "美国节点": "(?i)(美国|美國|洛杉矶|洛杉磯|纽约|紐約|西雅图|硅谷|United States|Los Angeles|San Jose|Seattle|New York|🇺🇸|(^|[^a-z])(US|USA|LAX|SJC|SEA|NYC)([^a-z]|$))", "英国节点": "(?i)(英国|英國|伦敦|倫敦|United Kingdom|London|🇬🇧|(^|[^a-z])(UK|GB|GBR|LHR)([^a-z]|$))", "大陆节点": "(?i)(中国大陆|中國大陸|大陆|大陸|回国|回國|北京|上海|广州|廣州|深圳|Mainland China|Beijing|Shanghai|Guangzhou|Shenzhen|🇨🇳|(^|[^a-z])(CN|CHN|SHA|PEK)([^a-z]|$))", "其他节点": "(?i)^(?!.*(?:(香港|港島|港岛|Hong[ -]?Kong|🇭🇰|(^|[^a-z])(HK|HKG)([^a-z]|$))|(台湾|台灣|臺灣|台北|臺北|高雄|Taiwan|Taipei|🇹🇼|(^|[^a-z])(TW|TWN|TPE)([^a-z]|$))|(日本|东京|東京|大阪|Japan|Tokyo|Osaka|🇯🇵|(^|[^a-z])(JP|JPN|NRT|KIX)([^a-z]|$))|(韩国|韓國|首尔|首爾|釜山|Korea|Seoul|🇰🇷|(^|[^a-z])(KR|KOR|ICN)([^a-z]|$))|(新加坡|狮城|獅城|Singapore|🇸🇬|(^|[^a-z])(SG|SGP|SIN)([^a-z]|$))|(美国|美國|洛杉矶|洛杉磯|纽约|紐約|西雅图|硅谷|United States|Los Angeles|San Jose|Seattle|New York|🇺🇸|(^|[^a-z])(US|USA|LAX|SJC|SEA|NYC)([^a-z]|$))|(英国|英國|伦敦|倫敦|United Kingdom|London|🇬🇧|(^|[^a-z])(UK|GB|GBR|LHR)([^a-z]|$))|(中国大陆|中國大陸|大陆|大陸|回国|回國|北京|上海|广州|廣州|深圳|Mainland China|Beijing|Shanghai|Guangzhou|Shenzhen|🇨🇳|(^|[^a-z])(CN|CHN|SHA|PEK)([^a-z]|$))|(个人|自建|私有|私人|private|personal|(^|[^a-z])vps([^a-z]|$)))).+$", "个人节点": "(?i)(个人|自建|私有|私人|private|personal|(^|[^a-z])vps([^a-z]|$))"};
const domestic = {"节点": ["自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "大陆": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "海外": ["节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "微软服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "OneDrive": ["微软服务", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "苹果服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "国内媒体": ["大陆", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Google": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "TikTok": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Disney+": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Bilibili": ["国内媒体", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Speedtest": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "下载服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "游戏服务": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "GitHub": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "AI": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "影音": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "YouTube": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Spotify": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Netflix": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "通讯": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Telegram": ["通讯", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "兜底": ["海外", "DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "广告过滤": ["REJECT", "DIRECT", "兜底"],
  "隐私保护": ["REJECT", "DIRECT", "兜底"],
  "防劫持": ["REJECT", "DIRECT", "兜底"],
  "HTTPDNS": ["REJECT", "DIRECT", "兜底"]};
const abroad = {"节点": ["自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "大陆": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "海外": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "微软服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "OneDrive": ["微软服务", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "苹果服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "国内媒体": ["大陆", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Google": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "TikTok": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Disney+": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Bilibili": ["国内媒体", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Speedtest": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "下载服务": ["DIRECT", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "游戏服务": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "GitHub": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "AI": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "影音": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "YouTube": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Spotify": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Netflix": ["影音", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "通讯": ["海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "Telegram": ["通讯", "海外", "节点", "DIRECT", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
  "兜底": ["DIRECT", "海外", "节点", "自动选择", "故障转移", "全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点", "其他节点", "个人节点"],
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
  ["download", "下载服务"],
  ["category-games", "游戏服务"],
  ["google", "Google"],
  ["china-media", "国内媒体"],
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
  if (nodes.some(n => names.includes(n))) throw new Error("节点与策略组重名，请先重命名节点");
  const groups = [];
  for (const [name, filter] of Object.entries({"全部节点": "", "自动选择": "", "故障转移": "", ...regions})) {
    const group = {name, type: "select"};
    if (!["全部节点", "个人节点"].includes(name)) {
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
  for (const group of groups) group.icon = icons[group.name];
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
      type: "http", behavior: ip ? "ipcidr" : "domain", interval: 86400,
      url: "https://raw.githubusercontent.com/Kearney3/MyRules/main/rules/yaml/" + name + ".yaml",
      path: "./ruleset/myrules-" + name + ".yaml"
    };
    return "RULE-SET," + name + "," + policy + (ip ? ",no-resolve" : "");
  });
  config.rules.push("MATCH,兜底");
  return config;
}
