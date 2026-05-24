# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=true,icc=false,wsl2mirrored=true__ip.golden

Source group: `group-032533-f0db4cd7b984`
Grouped report: `Docs/researches/groups/group-032533-f0db4cd7b984_research.md`

## 27. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=true,icc=false,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=true, icc=false, masq=None, snat=None, gwm=None, bindlh=None, wsl2mirrored=true, family=ip.

- Behavior markers: no DNAT rule; internal isolation enforced (ingress/egress drops vs non-bridge), ICC drop; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.
