// Clash Verge Rev 脚本覆写。境外使用时改为 "abroad"。
const scene = "cn";

function main(config) {
  const nodes = (config.proxies || []).map(p => p.name);
  const providers = Object.keys(config["proxy-providers"] || {});
  if (!nodes.length && !providers.length) throw new Error("订阅没有节点或节点提供者");
  const names = ["节点", "大陆", "海外", "AI", "影音", "通讯"];
  if (nodes.some(n => names.includes(n))) throw new Error("节点与策略组重名，请先重命名节点");
  const exit = { name: "节点", type: "select" };
  if (nodes.length) exit.proxies = nodes;
  if (providers.length) exit.use = providers;
  const group = (name, ...proxies) => ({ name, type: "select", proxies });
  config["proxy-groups"] = [
    exit, group("大陆", "DIRECT", "节点"),
    scene === "cn" ? group("海外", "节点", "DIRECT") : group("海外", "DIRECT", "节点"),
    ...names.slice(3).map(n => group(n, "海外", "节点", "DIRECT"))
  ];
  const routes = [
    ["private", "DIRECT"], ["lan-ip", "DIRECT"], ["ai", "AI"],
    ["media", "影音"], ["chat", "通讯"], ["telegram-ip", "通讯"],
    ["global", "海外"], ["china", "大陆"], ["china-ip", "大陆"]
  ];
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
  config.rules.push("MATCH,海外");
  return config;
}
