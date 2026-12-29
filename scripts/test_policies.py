"""Check node selectors, rule precedence and custom source preservation."""

import tempfile
from pathlib import Path
import yaml
from test_support import logical_profiles as profiles
from profiles import ROUTES

for path, text in profiles().items():
    if path.endswith(".conf"):
        kind = "smart" if "/surge/" in path else "url-test"
        assert f"自动选择 = {kind}," in text and "故障转移 = fallback," in text
        assert "节点 = select,自动选择,故障转移,DIRECT,全部节点," in text
        assert f"香港节点 = {kind}," in text and "个人节点" not in text
        assert text.index("/custom-allow.list") < text.index("/ads.list")
        continue
    cfg = yaml.safe_load(text)
    groups = {g["name"]: g for g in cfg["proxy-groups"]}
    for name, kind in [
        ("自动选择", "url-test"),
        ("故障转移", "fallback"),
        ("日本节点", "url-test"),
    ]:
        g = groups[name]
        assert g["type"] == kind and g["include-all"] is True and g["interval"] == 300
        assert g["url"].endswith("/generate_204")
    assert groups["节点"]["proxies"][:4] == ["自动选择", "故障转移", "DIRECT", "全部节点"]
    services = [
        "Google",
        "TikTok",
        "Disney+",
        "Bilibili",
        "Speedtest",
        "下载服务",
        "游戏服务",
    ] if "/full/" in path else ["海外", "影音", "国内媒体", "通讯", "下载测速"]
    for name in services:
        options = groups[name]["proxies"]
        assert {"节点", "DIRECT"} <= set(options)
        assert not {"自动选择", "故障转移", "其他节点"}.intersection(options)
        assert ("全部节点" in options) == (name == "Speedtest")
    if "/full/" in path:
        assert groups["Bilibili"]["proxies"][0] == "国内媒体"
        assert groups["Speedtest"]["proxies"][0] == groups["下载服务"]["proxies"][0] == "DIRECT"
    else:
        assert groups["下载测速"]["proxies"][0] == "DIRECT"
        assert "Bilibili" not in groups and "Telegram" not in groups

from update import custom_data, parse

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    for name, _ in ROUTES:
        if name.startswith("custom-"):
            (root / (name[7:] + ".list")).write_text("# comment\n")
    p = root / "proxy.list"
    p.write_text("DOMAIN,Exact.Example.org\nDOMAIN-SUFFIX,example.net\n")
    original = p.read_bytes()
    for _ in range(2):
        data = custom_data(root)
        assert len(data) == 5
        assert list(parse("custom-proxy", data["custom-proxy"]).values()) == [
            "exact.example.org",
            "+.example.net",
        ]
        assert p.read_bytes() == original
    p.write_text("DOMAIN,example.org,DIRECT")
    try:
        custom_data(root)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid custom rule accepted")
print("Selectors and personal rules passed")
