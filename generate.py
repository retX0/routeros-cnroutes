#!/usr/bin/env python3
"""Build cn-routes.rsc (RouterOS static routes) from misakaio/chnroutes2.

The output only contains `add dst-address=<CIDR> gateway=<GATEWAY> ...` lines.
Every CIDR is validated, so the router never imports anything else.
"""
import ipaddress, os, re, sys, urllib.request

SRC = "https://raw.githubusercontent.com/misakaio/chnroutes2/master/chnroutes.txt"
GATEWAY = os.environ.get("GATEWAY", "10.23.19.31")
COMMENT = "cn-via-zt-new"
MIN, MAX = 3000, 12000
CIDR = re.compile(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}/\d{1,2}$")

ipaddress.ip_address(GATEWAY)  # fail fast on a bad gateway
text = urllib.request.urlopen(SRC, timeout=60).read().decode()
nets = []
for line in text.splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    if not CIDR.match(line):
        sys.exit(f"bad line: {line!r}")
    n = ipaddress.IPv4Network(line, strict=True)
    if n.prefixlen < 8 or not n.is_global:
        sys.exit(f"refusing network: {n}")
    nets.append(n)
nets = sorted(set(nets))
if not MIN <= len(nets) <= MAX:
    sys.exit(f"unexpected count {len(nets)}")

with open("cn-routes.rsc", "w") as f:
    f.write(f"# {len(nets)} China IPv4 routes from misakaio/chnroutes2, gateway {GATEWAY}\n")
    f.write(f'/ip route remove [find comment="{COMMENT}"]\n/ip route\n')
    for n in nets:
        f.write(f'add dst-address={n} gateway={GATEWAY} distance=1 comment="{COMMENT}"\n')
print(f"wrote {len(nets)} routes")
