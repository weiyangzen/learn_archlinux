# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden

Source group: `group-032533-f0db4cd7b984`
Grouped report: `Docs/researches/groups/group-032533-f0db4cd7b984_research.md`

## 85. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.
