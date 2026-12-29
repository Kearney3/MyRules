const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const source = fs.readFileSync(__dirname + "/override.js", "utf8");
for (const scene of ["cn", "abroad"]) {
  const apply = vm.runInNewContext(source.replace('scene = "cn"', 'scene = "' + scene + '"') + "\nmain");
  assert.throws(() => apply({}));
  for (const input of [{proxies:[{name:"HK"}]}, {"proxy-providers":{subscription:{}}}]) {
    const cfg = apply(input);
    assert.equal(cfg["proxy-groups"].length, 6);
    assert.equal(cfg["proxy-groups"][2].proxies[0], scene === "cn" ? "节点" : "DIRECT");
    assert.equal(cfg.rules.length, 10);
    assert.equal(cfg.rules.at(-1), "MATCH,海外");
  }
}
