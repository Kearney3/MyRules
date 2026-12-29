const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const source = fs.readFileSync(__dirname + "/override.js", "utf8");
for (const scene of ["cn", "abroad"]) {
  const apply = vm.runInNewContext(source.replace('scene = "cn"', 'scene = "' + scene + '"') + "\nmain");
  assert.throws(() => apply({}));
  assert.throws(() => apply({proxies:[{name:"GitHub"}]}));
  const inline = () => ({proxies:["HK01","Tokyo","US-2","Russia","未知线路"].map(name => ({name}))});
  const remote = () => ({"proxy-providers":{subscription:{}}});
  for (const input of [inline(), remote(), {...inline(), ...remote()}]) {
    const cfg = apply(input);
    const groups = Object.fromEntries(cfg["proxy-groups"].map(g => [g.name, g]));
    assert.equal(cfg["proxy-groups"].length, input.proxies && !input["proxy-providers"] ? 20 : 25);
    assert.equal(groups["海外"].proxies[0], scene === "cn" ? "节点" : "DIRECT");
    assert.equal(groups["兜底"].proxies[0], scene === "cn" ? "海外" : "DIRECT");
    assert.deepEqual([...groups["广告过滤"].proxies], ["REJECT", "DIRECT", "兜底"]);
    assert.equal(cfg.rules[2], "RULE-SET,ads,广告过滤");
    assert.equal(groups.GitHub.proxies[0], "海外");
    assert.equal(groups.Telegram.proxies[0], "通讯");
    assert.equal(cfg.rules.length, 19);
    assert.equal(cfg.rules.at(-1), "MATCH,兜底");
    assert.ok(cfg.rules.indexOf("RULE-SET,github,GitHub") < cfg.rules.indexOf("RULE-SET,microsoft,微软服务"));
    if (input.proxies) {
      assert.deepEqual([...groups["美国节点"].proxies], ["US-2"]);
      assert.equal(groups["全部节点"].proxies.length, 5);
    }
    if (input["proxy-providers"]) assert.ok(groups["英国节点"].filter.includes("London"));
    else assert.ok(!groups.GitHub.proxies.includes("英国节点"));
  }
}
