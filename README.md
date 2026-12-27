# routeros-cnroutes

Daily RouterOS static routes for China IPv4, built by GitHub Actions from
[misakaio/chnroutes2](https://github.com/misakaio/chnroutes2) (BGP-based).

`cn-routes.rsc` contains only validated `/ip route add dst-address=<CIDR> gateway=10.23.19.31 comment="cn-via-zt-new"` lines.
The router pulls it with `/tool fetch`, imports it, checks the count, then swaps it in for the old `cn-via-zt` routes.
