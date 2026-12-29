"""Select software distribution endpoints, never general cloud or storefront lists."""
import re

# Only accept download-specific labels under these vendor domains. Other services
# (auth, billing, licensing, store APIs, media) keep their original policy.
VENDORS = set('''
apple.com microsoft.com windowsupdate.com visualstudio.com google.com mozilla.org
nvidia.com amd.com intel.com gigabyte.com asus.com lenovo.com dell.com broadcom.com
jetbrains.com docker.com adobe.com opera.com brave.com bravesoftware.com
1password.com parallels.com autodesk.com onlyoffice.com slack-edge.com
openwrt.org opensuse.org raspberrypi.com wireshark.org tailscale.com wechat.com
gimp.org snipaste.com typora.io iina.io postman.com zoom.us videolan.org
cloudflareclient.com sysinternals.com cursor.com claude.ai discordapp.net
'''.split())
SPECIAL = set('''
swcdn.g.aaplimg.com appldnld.g.aaplimg.com iosapps.itunes.apple.com osxapps.itunes.apple.com
iosapps.itunes.g.aaplimg.com osxapps.itunes.g.aaplimg.com updates.cdn-apple.com
updates-http.cdn-apple.com swcdn.apple.com swdist.apple.com oscdn.apple.com
appldnld.apple.com mesu.apple.com adcdownload.apple.com
officecdn.microsoft.com officecdnmac.microsoft.com officecdn-microsoft-com.akamaized.net
b.c2r.ts.cdn.office.net f.c2r.ts.cdn.office.net dl.delivery.mp.microsoft.com
delivery.mp.microsoft.com packages.microsoft.com builds.dotnet.microsoft.com
edgeupdates.microsoft.com cdn.winget.microsoft.com ctldl.windowsupdate.com
cache.pack.google.com update.googleapis.com edgedl.me.gvt1.com ota.googlezip.net
ota-cache1.googlezip.net download-installer.cdn.mozilla.net aus5.mozilla.org
dlcdnets.asus.com ftpdownloads.broadcom.com pkgs.tailscale.com heytapdownload.com
updates-cdn.bravesoftware.com componentupdater.brave.com extensionupdater.brave.com
go-updater.brave.com autoupdatesvc.delivery.autodesk.com
'''.split())
LABEL = re.compile(r'(?:downloads?\d*|download-cdn|dl|dl-ssl|updates?|software-download|amupdatedl\d*|drivers|downloadmirror)')


def select(raw):
    for line in raw.lstrip('\ufeff').splitlines():
        line = line.partition('#')[0].strip().lower()
        if not line:
            continue
        host = line.removeprefix('.')
        if not re.fullmatch(r'[a-z0-9_-]+(?:\.[a-z0-9_-]+)+', host):
            continue
        labels = host.split('.')
        if set(labels[:-2]) & {'account', 'accounts', 'auth', 'login', 'oauth', 'pay',
                              'payments', 'store', 'purchase', 'licensing', 'billing'}:
            continue
        if host in SPECIAL or ('.'.join(labels[-2:]) in VENDORS and
                               any(LABEL.fullmatch(x) for x in labels[:-2])):
            yield line
