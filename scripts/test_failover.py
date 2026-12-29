"""Run from the repository root with Mihomo installed. All probes use mock proxies."""

import http.server, threading, tempfile, yaml, socket, subprocess, json, time, urllib.request, urllib.parse, shutil
from pathlib import Path


class Proxy(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.server.failed:
            self.connection.close()
            return
        time.sleep(self.server.delay)
        self.send_response(204)
        self.end_headers()

    do_HEAD = do_GET

    def do_CONNECT(self):
        if self.path.startswith("probe.example.org"):
            self.send_response(200)
            self.end_headers()
            self.close_connection = False
            self.handle_one_request()
            return
        hits.append((self.path, self.server.tag))
        self.send_response(200)
        self.end_headers()

    def log_message(self, *args):
        pass


def free():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


servers = []
nodes = []
hits = []
for name, delay in [("HK01", 0.22), ("JP02", 0.005), ("VPS 私人", 0.3), ("法国", 0.4), ("回国 上海", 0.001), ("剩余流量 2GB", 0.001)]:
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Proxy)
    server.tag, server.failed, server.delay = name, False, delay
    servers.append(server)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    nodes.append(
        dict(name=name, type="http", server="127.0.0.1", port=server.server_port)
    )
from profiles import label, clash

for edition, scene, ranked in [
    ("full/", "cn", False), ("full/", "abroad", False),
    ("", "cn", False), ("", "abroad", False), ("", "cn", True),
]:
    servers[0].failed = False
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        cfg = yaml.safe_load(Path(f"profiles/{edition}clash/{scene}.yaml").read_text())
        if ranked:
            cfg = yaml.safe_load(clash(True, scene, snapshot=list(reversed(nodes))))
        api, port = free(), free()
        cfg["external-controller"] = f"127.0.0.1:{api}"
        cfg["port"] = port
        # Keep the mock CONNECT target independent of the host machine’s hosts file.
        cfg["dns"]["use-system-hosts"] = False
        for k, p in cfg["rule-providers"].items():
            p["type"] = "file"
            p.pop("url")
            f = d / p["path"]
            f.parent.mkdir(exist_ok=True)
            shutil.copy(f"rules/yaml/{k}.yaml", f)
            if k.startswith("custom-"):
                f.write_text("payload:\n  - 'unused.invalid'\n")
            if k == "custom-proxy":
                f.write_text("payload:\n  - 'ads.youtube.com'\n")
        # Overlap the actual ads provider with a later mock business rule.
        (d / cfg["rule-providers"]["ads"]["path"]).write_text("payload:\n  - 'p2-check.youtube.com'\n  - 'ads.youtube.com'\n")
        cfg["rules"].insert(13, "DOMAIN,p2-check.youtube.com," + label("日本节点"))
        probe = "http://probe.example.org/generate_204"
        cfg["proxy-providers"] = {
            "Subs": {
                "type": "file",
                "path": "./nodes.yaml",
                "health-check": {
                    "enable": True,
                    "url": probe,
                    "interval": 2,
                    "lazy": False,
                },
            }
        }
        if ranked:
            cfg.pop("proxy-providers")
        for g in cfg["proxy-groups"]:
            if "url" in g:
                g.update(url=probe, interval=2, lazy=False)
        (d / "nodes.yaml").write_text(yaml.safe_dump({"proxies": nodes}))
        (d / "config.yaml").write_text(yaml.safe_dump(cfg, allow_unicode=True))

        def request(name, choice=None):
            name = label(name)
            if choice:
                choice = label(choice)
            req = urllib.request.Request(
                f"http://127.0.0.1:{api}/proxies/" + urllib.parse.quote(name),
                method="PUT" if choice else "GET",
                data=json.dumps({"name": choice}).encode() if choice else None,
            )
            return json.loads(urllib.request.urlopen(req, timeout=3).read() or "{}")

        def hit(h):
            before = len(hits)
            with socket.create_connection(("127.0.0.1", port), timeout=2) as sock:
                sock.sendall(
                    f"CONNECT {h}:443 HTTP/1.1\r\nHost: {h}:443\r\n\r\n".encode()
                )
                sock.recv(4096)
                sock.sendall(b"test")
                for _ in range(40):
                    time.sleep(0.05)
                    if len(hits) > before:
                        return
                raise AssertionError((d / "mihomo.log").read_text()[-1500:])

        with (d / "mihomo.log").open("w") as log:
            proc = subprocess.Popen(["mihomo", "-d", tmp], stdout=log, stderr=log)
            try:
                # Allow one full health-check interval for the initial provider load.
                time.sleep(2)
                for _ in range(50):
                    time.sleep(0.2)
                    if proc.poll() is not None:
                        raise RuntimeError((d / "mihomo.log").read_text())
                    try:
                        if request("自动选择")["now"] == "JP02":
                            break
                    except (OSError, KeyError):
                        continue
                print(
                    scene,
                    [
                        (g, request(g)["now"])
                        for g in ["自动选择", "故障转移", "大陆节点"]
                    ],
                    flush=True,
                )
                assert request("大陆节点")["all"] == ["回国 上海"]
                assert "回国 上海" in request("全部节点")["all"]
                assert "剩余流量 2GB" not in request("全部节点")["all"]
                for key in ("自动选择", "故障转移"):
                    assert set(request(key)["all"]) == {"法国", "VPS 私人", "HK01", "JP02"}
                if edition:
                    assert set(request("其他节点")["all"]) == {"法国", "VPS 私人"}
                assert "VPS 私人" in request("全部节点")["all"]
                assert request("自动选择")["now"] == "JP02"
                assert request("故障转移")["now"] == "HK01"
                assert request("美国节点")["now"] == "REJECT"
                assert request("广告过滤")["now"] == "REJECT"
                request("广告过滤", "PASS")
                hits.clear()
                hit("p2-check.youtube.com")
                assert hits == [("p2-check.youtube.com:443", "JP02")], hits
                request("广告过滤", "REJECT")
                request("节点", "故障转移")
                hits.clear()
                hit("ads.youtube.com")
                assert hits == [("ads.youtube.com:443", "HK01")], hits
                servers[0].failed = True
                for _ in range(20):
                    time.sleep(0.5)
                    if request("故障转移")["now"] == "JP02":
                        break
                print("after outage", request("故障转移")["now"], flush=True)
                hit("ads.youtube.com")
                assert hits[-1] == ("ads.youtube.com:443", "JP02"), hits
                servers[0].failed = False
                for _ in range(20):
                    time.sleep(0.5)
                    if request("故障转移")["now"] == "HK01":
                        break
                assert request("故障转移")["now"] == "HK01"
                hit("ads.youtube.com")
                assert hits[-1] == ("ads.youtube.com:443", "HK01")
                print("recovered", hits, flush=True)
                if not ranked:
                    # A refresh can remove every ordinary exit while keeping return routes.
                    (d / "nodes.yaml").write_text(yaml.safe_dump({"proxies": nodes[-2:]}))
                    reload_req = urllib.request.Request(
                        f"http://127.0.0.1:{api}/providers/proxies/Subs", method="PUT")
                    with urllib.request.urlopen(reload_req, timeout=4) as response:
                        assert response.status in (200, 204)
                    empty_keys = ("自动选择", "故障转移", "香港节点")
                    for key in empty_keys:
                        assert request(key)["all"] == ["REJECT"]
                    # URLTest caches its last real proxy for up to ten seconds.
                    for _ in range(120):
                        if all(request(key)["now"] == "REJECT" for key in empty_keys):
                            break
                        time.sleep(0.1)
                    for key in empty_keys:
                        assert request(key)["now"] == "REJECT", request(key)
                    assert request("大陆节点")["now"] == "回国 上海"
                    print("provider refresh: empty groups rejected", flush=True)
            finally:
                proc.terminate()
                proc.wait()
