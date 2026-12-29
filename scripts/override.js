// Clash Verge Rev 脚本覆写。境外使用时改为 "abroad"。
const scene = "cn";

const regions = {"香港节点": "(?i)(香港|港島|港岛|Hong[ -]?Kong|🇭🇰|(^|[^a-z])(HK|HKG)([^a-z]|$))", "台湾节点": "(?i)(台湾|台灣|臺灣|台北|臺北|高雄|Taiwan|Taipei|🇹🇼|(^|[^a-z])(TW|TWN|TPE)([^a-z]|$))", "日本节点": "(?i)(日本|东京|東京|大阪|Japan|Tokyo|Osaka|🇯🇵|(^|[^a-z])(JP|JPN|NRT|KIX)([^a-z]|$))", "韩国节点": "(?i)(韩国|韓國|首尔|首爾|釜山|Korea|Seoul|🇰🇷|(^|[^a-z])(KR|KOR|ICN)([^a-z]|$))", "新加坡节点": "(?i)(新加坡|狮城|獅城|Singapore|🇸🇬|(^|[^a-z])(SG|SGP|SIN)([^a-z]|$))", "美国节点": "(?i)(美国|美國|洛杉矶|洛杉磯|纽约|紐約|西雅图|硅谷|United States|Los Angeles|San Jose|Seattle|New York|🇺🇸|(^|[^a-z])(US|USA|LAX|SJC|SEA|NYC)([^a-z]|$))", "英国节点": "(?i)(英国|英國|伦敦|倫敦|United Kingdom|London|🇬🇧|(^|[^a-z])(UK|GB|GBR|LHR)([^a-z]|$))", "大陆节点": "(?i)(中国大陆|中國大陸|大陆|大陸|回国|回國|北京|上海|广州|廣州|深圳|Mainland China|Beijing|Shanghai|Guangzhou|Shenzhen|🇨🇳|(^|[^a-z])(CN|CHN|SHA|PEK)([^a-z]|$))"};
const domestic = {"节点": ["全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "大陆": ["DIRECT", "节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "海外": ["节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "微软服务": ["DIRECT", "节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "苹果服务": ["DIRECT", "节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "国内媒体": ["大陆", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "GitHub": ["海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "AI": ["海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "影音": ["海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "YouTube": ["影音", "海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "Spotify": ["影音", "海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "Netflix": ["影音", "海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "通讯": ["海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "Telegram": ["通讯", "海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "兜底": ["海外", "DIRECT", "节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "广告过滤": ["REJECT", "DIRECT", "兜底"]};
const abroad = {"节点": ["全部节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "大陆": ["DIRECT", "节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "海外": ["DIRECT", "节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "微软服务": ["DIRECT", "节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "苹果服务": ["DIRECT", "节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "国内媒体": ["大陆", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "GitHub": ["海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "AI": ["海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "影音": ["海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "YouTube": ["影音", "海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "Spotify": ["影音", "海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "Netflix": ["影音", "海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "通讯": ["海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "Telegram": ["通讯", "海外", "节点", "DIRECT", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "兜底": ["DIRECT", "海外", "节点", "香港节点", "台湾节点", "日本节点", "韩国节点", "新加坡节点", "美国节点", "英国节点", "大陆节点"],
  "广告过滤": ["REJECT", "DIRECT", "兜底"]};
const routes = [["private", "DIRECT"],
  ["lan-ip", "DIRECT"],
  ["ads", "广告过滤"],
  ["ai", "AI"],
  ["github", "GitHub"],
  ["youtube", "YouTube"],
  ["spotify", "Spotify"],
  ["netflix", "Netflix"],
  ["telegram", "Telegram"],
  ["telegram-ip", "Telegram"],
  ["china-media", "国内媒体"],
  ["apple", "苹果服务"],
  ["microsoft", "微软服务"],
  ["media", "影音"],
  ["chat", "通讯"],
  ["global", "海外"],
  ["china", "大陆"],
  ["china-ip", "大陆"]];

function main(config) {
  const nodes = (config.proxies || []).map(p => p.name);
  const providers = Object.keys(config["proxy-providers"] || {});
  if (!nodes.length && !providers.length) throw new Error("订阅没有节点或节点提供者");
  const policies = scene === "cn" ? domestic : abroad;
  const names = ["全部节点", ...Object.keys(regions), ...Object.keys(policies)];
  if (nodes.some(n => names.includes(n))) throw new Error("节点与策略组重名，请先重命名节点");
  const groups = [];
  for (const [name, filter] of Object.entries({"全部节点": "", ...regions})) {
    const group = {name, type: "select"};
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
  config["proxy-groups"] = groups;
  config.mode = "rule";
  config["rule-providers"] = {};
  config.rules = routes.map(([name, policy]) => {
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
