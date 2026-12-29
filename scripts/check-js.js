const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const source = fs.readFileSync(__dirname + "/override.js", "utf8");
for (const full of [false, true]) for (const scene of ["cn", "abroad"]) {
  const apply = vm.runInNewContext(source.replace("const full = false", "const full = " + full).replace('scene = "cn"', 'scene = "' + scene + '"') + "\nmain");
  assert.throws(() => apply({}));
  assert.throws(() => apply({proxies:[{name:"PASS"}]}));
  assert.throws(() => apply({proxies:[{name:"GitHub"}]}));
  assert.throws(() => apply({proxies:[{name:"🐙 GitHub"}]}));
  const labels = vm.runInNewContext(source + "\nlabels");
  const ids = new Map(Object.entries(labels).map(([k,v]) => [v,k]));
  const inline = () => ({proxies:["HK01","Tokyo","US-2","Russia","未知线路"].map(name => ({name}))});
  const mixed = apply({proxies:["HK01","回国 上海","剩余流量 2G","到期时间 2027"].map(name => ({name}))});
  const find = k => mixed["proxy-groups"].find(g => g.name === labels[k]);
  for (const k of ["自动选择","故障转移"]) assert.deepEqual([...find(k).proxies], ["HK01"]);
  assert.deepEqual([...find("全部节点").proxies], ["HK01","回国 上海"]);
  assert.deepEqual([...find("大陆节点").proxies], ["回国 上海"]);
  assert.ok(!find("日本节点") && !find("影音").proxies.includes(labels["日本节点"]));
  const homeOnly = apply({proxies:[{name:"回国 上海"}]});
  for (const key of ["自动选择", "故障转移"]) {
    assert.deepEqual([...homeOnly["proxy-groups"].find(g => g.name === labels[key]).proxies], ["REJECT"]);
  }
  assert.throws(() => apply({proxies:[{name:"剩余流量 100GB"}]}));
  const unsorted = ["FR1", "UK1", "US1", "KR1", "TW1", "JP1", "SG1", "HK2", "HK1"];
  const ranked = apply({proxies:unsorted.map(name => ({name}))});
  const fallback = ranked["proxy-groups"].find(g => g.name === labels["故障转移"]);
  assert.deepEqual([...fallback.proxies], scene === "cn"
    ? ["HK2", "HK1", "SG1", "JP1", "TW1", "KR1", "US1", "UK1", "FR1"] : unsorted);
  const remote = () => ({"proxy-providers":{subscription:{}}});
  for (const input of [inline(), remote(), {...inline(), ...remote()}]) {
    input.dns = {listen:"127.0.0.1:5555", "enhanced-mode":"fake-ip", fallback:["stale"]};
    const cfg = apply(input);
    assert.equal(cfg.dns.listen,"127.0.0.1:5555");
    assert.equal(cfg.dns["enhanced-mode"],"fake-ip");
    assert.ok(!cfg.dns.fallback);
    assert.equal(cfg.dns.nameserver[0],scene === "cn" ? "https://223.5.5.5/dns-query" : "https://1.1.1.1/dns-query");
    const names = [...cfg["proxy-groups"]].map(g => g.name);
    assert.deepEqual(names, Object.values(labels).filter(n => names.includes(n)));
    const finalIndex = names.indexOf("🐟 漏网之鱼");
    assert.deepEqual(names.slice(finalIndex - 1, finalIndex + 2), ["🧭 HTTPDNS", "🐟 漏网之鱼", "🗂️ 全部节点"]);
    assert.equal(cfg.rules.at(-1), "MATCH,🐟 漏网之鱼");
    assert.deepEqual(names.slice(finalIndex+1,finalIndex+4), ["🗂️ 全部节点","⚡ 自动选择","🔁 故障转移"]);
    assert.ok(Object.values(cfg["rule-providers"]).every(p => p.interval === 21600));
    const id = n => ids.get(n) ?? n;
    const groups = Object.fromEntries(cfg["proxy-groups"].map(g => {
      for (const n of g.proxies || []) assert.ok(names.includes(n) || ["DIRECT","REJECT","PASS"].includes(n) || input.proxies?.some(p => p.name === n));
      return [id(g.name), {...g, proxies:g.proxies?.map(id)}];
    }));
    cfg.rules = cfg.rules.map(rule => {
      const fields = rule.split(",");
      const i = fields[0] === "MATCH" ? 1 : 2;
      assert.ok(names.includes(fields[i]) || ["DIRECT","REJECT"].includes(fields[i]));
      fields[i] = id(fields[i]);
      return fields.join(",");
    });
    assert.equal(cfg["proxy-groups"].length, input["proxy-providers"] ? (full ? 39 : 26) : (full ? 34 : 23));
    assert.ok(!groups["个人节点"]);
    assert.equal(groups["台湾节点"]?.icon, groups["大陆节点"]?.icon);
    assert.equal(groups["海外"].proxies[0], scene === "cn" ? "节点" : "DIRECT");
    assert.equal(groups["兜底"].proxies[0], scene === "cn" ? "海外" : "DIRECT");
    assert.deepEqual([...groups["广告过滤"].proxies], ["REJECT", "PASS", "DIRECT"]);
    assert.equal(cfg.rules[12], "RULE-SET,ads,广告过滤");
    for (const group of Object.values(groups)) {
      if (group.use || group.filter || group.type !== "select") assert.equal(group["empty-fallback"], "REJECT");
    }
    for (const k of ["广告过滤","防劫持","HTTPDNS","隐私保护"]) {
      assert.deepEqual([...groups[k].proxies], ["REJECT","PASS","DIRECT"]);
    }
    assert.equal(groups["自动选择"].type, "url-test");
    assert.equal(groups["故障转移"].type, "fallback");
    assert.equal(groups["香港节点"].type, "url-test");
    assert.equal(groups["节点"].proxies[2], "DIRECT");
    assert.equal(groups["节点"].proxies.filter(p => p === "DIRECT").length, 1);
    assert.equal(groups["节点"].proxies[0], "自动选择");
    assert.equal(cfg.rules[2], "RULE-SET,custom-allow,DIRECT");
    if (full && input.proxies) assert.deepEqual([...groups["其他节点"].proxies], ["Russia","未知线路"]);
    assert.equal(groups.OneDrive.proxies[0],"微软服务");
    for (const name of ["隐私保护","HTTPDNS","防劫持"]) assert.equal(groups[name].proxies[0],"REJECT");
    assert.equal(groups.GitHub.proxies[0], "海外");
    for (const group of Object.values(groups)) {
      assert.match(group.icon, /^https:\/\/raw\.githubusercontent\.com\/Kearney3\/MyRules\/main\/icons\/png\/[a-z-]+\.png$/);
      for (const x of group.proxies || []) assert.ok(groups[x] || ["REJECT","DIRECT","PASS"].includes(x) || input.proxies?.some(p => p.name === x),x);
    }
    if (full) assert.equal(groups.Telegram.proxies[0], "通讯");
    else {
      assert.ok(!groups.Telegram && !groups.Bilibili && !groups.YouTube);
      assert.equal(groups["下载测速"].proxies[0],"DIRECT");
      assert.ok(cfg.rules.includes("RULE-SET,telegram-ip,通讯,no-resolve"));
      assert.ok(cfg.rules.includes("RULE-SET,youtube,影音"));
    }
    assert.equal(cfg.rules.length, 40);
    assert.equal(cfg.rules[13], "RULE-SET,game-download," + (full ? "下载服务" : "下载测速"));
    assert.equal(cfg.rules[14], "RULE-SET,games-cn,大陆");
    assert.equal(cfg.rules[15], "RULE-SET,download," + (full ? "下载服务" : "下载测速"));
    assert.equal(groups[full ? "下载服务" : "下载测速"].proxies[0], "DIRECT");
    assert.equal(groups["大陆"].proxies[0], "DIRECT");
    assert.ok(cfg.rules.includes("RULE-SET,category-games," + (full ? "游戏服务" : "海外")));
    if (full) assert.equal(groups["游戏服务"].proxies[0], "海外");
    assert.ok(cfg.rules.includes("RULE-SET,netease-music-ip,国内媒体,no-resolve"));
    assert.equal(cfg["rule-providers"]["netease-music-ip"].behavior, "ipcidr");
    assert.equal(cfg.rules.at(-1), "MATCH,兜底");
    assert.ok(cfg.rules.indexOf("RULE-SET,github,GitHub") < cfg.rules.indexOf("RULE-SET,microsoft,微软服务"));
    if (input.proxies) {
      assert.deepEqual([...groups["美国节点"].proxies], ["US-2"]);
      assert.equal(groups["全部节点"].proxies.length, 5);
    }
    if (full && input["proxy-providers"]) assert.ok(groups["英国节点"].filter.includes("London"));
    else assert.ok(!groups.GitHub.proxies.includes("英国节点"));
  }
}
