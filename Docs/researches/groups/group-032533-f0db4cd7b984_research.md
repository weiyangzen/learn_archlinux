# Research Notes: group-032533-f0db4cd7b984

## 1. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress).

## 2. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress).

## 3. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=false,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=false, gwm=routed, bindlh=false, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 4. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=false, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 5. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=false, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 6. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=false, gwm=routed, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=no postrouting translation rules.

## 7. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=false, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 8. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=false, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 9. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=false,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat, bindlh=false, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 10. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 11. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 12. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress).

## 13. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 14. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 15. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=false,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat-unprotected, bindlh=false, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 16. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 17. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 18. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress).

## 19. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 20. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress).

## 21. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=false,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=routed, bindlh=false, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 22. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 23. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 24. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=routed, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=no postrouting translation rules.

## 25. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 26. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=false, icc=true, masq=true, snat=true, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 27. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=true,icc=false,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=true, icc=false, masq=None, snat=None, gwm=None, bindlh=None, wsl2mirrored=true, family=ip.

- Behavior markers: no DNAT rule; internal isolation enforced (ingress/egress drops vs non-bridge), ICC drop; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 28. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=true,icc=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=true, icc=false, masq=None, snat=None, gwm=None, bindlh=None, wsl2mirrored=false, family=ip.

- Behavior markers: no DNAT rule; internal isolation enforced (ingress/egress drops vs non-bridge), ICC drop; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 29. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=true,icc=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=true, icc=false, masq=None, snat=None, gwm=None, bindlh=None, wsl2mirrored=false, family=ip6.

- Behavior markers: no DNAT rule; internal isolation enforced (ingress/egress drops vs non-bridge), ICC drop; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 30. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=true,icc=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=true, icc=true, masq=None, snat=None, gwm=None, bindlh=None, wsl2mirrored=true, family=ip.

- Behavior markers: no DNAT rule; internal isolation enforced (ingress/egress drops vs non-bridge), ICC allow; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 31. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=true,icc=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=true, icc=true, masq=None, snat=None, gwm=None, bindlh=None, wsl2mirrored=false, family=ip.

- Behavior markers: no DNAT rule; internal isolation enforced (ingress/egress drops vs non-bridge), ICC allow; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 32. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=true,icc=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=false, internal=true, icc=true, masq=None, snat=None, gwm=None, bindlh=None, wsl2mirrored=false, family=ip6.

- Behavior markers: no DNAT rule; internal isolation enforced (ingress/egress drops vs non-bridge), ICC allow; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=no postrouting translation rules.

## 33. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 34. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 35. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; WSL2 loopback allow present; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 36. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 37. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 38. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat-unprotected,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 39. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat-unprotected,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 40. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 41. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat-unprotected,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 42. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=nat-unprotected,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 43. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=routed,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 44. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=routed,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 45. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=routed, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 46. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=routed,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 47. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=false,gwm=routed,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=false, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 48. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 49. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 50. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 51. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 52. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 53. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat-unprotected,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 54. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat-unprotected,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 55. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 56. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat-unprotected,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 57. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=nat-unprotected,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 58. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=routed,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 59. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=routed,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 60. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=routed, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 61. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=routed,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 62. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=false,snat=true,gwm=routed,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=false, snat=true, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 63. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 64. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 65. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; WSL2 loopback allow present; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 66. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 67. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 68. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat-unprotected,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 69. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat-unprotected,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 70. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 71. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat-unprotected,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 72. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=nat-unprotected,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 73. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=routed,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 74. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=routed,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 75. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=routed, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 76. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=routed,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 77. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=false,gwm=routed,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=false, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 78. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 79. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 80. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 81. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 82. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 83. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat-unprotected,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 84. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat-unprotected,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 85. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 86. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat-unprotected,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences. Golden uses fixed SNAT target literal; implementation changes in address selection will break expectations.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 87. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=nat-unprotected,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 88. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=routed,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 89. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=routed,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 90. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=routed, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 91. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=routed,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 92. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=false,masq=true,snat=true,gwm=routed,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=false, masq=true, snat=true, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC drop, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 93. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 94. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 95. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; WSL2 loopback allow present; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 96. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 97. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 98. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat-unprotected,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 99. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat-unprotected,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 100. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 101. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat-unprotected,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 102. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=nat-unprotected,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=nat-unprotected, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 103. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=routed,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 104. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=routed,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=routed, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 105. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=routed, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 106. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=routed,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; loopback protection active; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 107. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=routed,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=false, gwm=routed, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=masquerade path (host and/or egress), hairpin self-access masquerade.

## 108. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=true, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 109. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=true, gwm=nat, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 110. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=true, gwm=nat, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 111. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=true, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; loopback protection active; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 112. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=true__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: Main risk is brittle match ordering/comments; tests assert exact synthesized rule set.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=true, gwm=nat, bindlh=true, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, published-port gate (UNPUBLISHED PORT DROP); direct-access drop enabled; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 113. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=false__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=true, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 114. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=false__ip6.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=true, gwm=nat-unprotected, bindlh=false, wsl2mirrored=false, family=ip6.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; no remote-loopback drop; no WSL2 loopback override; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.

## 115. `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`

Purpose: Golden expected nftables ruleset for a bridge-driver scenario in TestNftabler; validates rule synthesis for this exact config tuple.
Important symbols/config: `table {ip|ip6} docker-bridges`, verdict maps (`filter-forward-*-jumps`, `nat-postrouting-*-jumps`), hook chains (`filter-FORWARD`, `nat-{OUTPUT,PREROUTING,POSTROUTING}`, `raw-PREROUTING`), per-bridge chains (`*__br-dummy`).
Dependencies: Linux nftables semantics (`fib`, conntrack `ct state`, DNAT/SNAT/masquerade), bridge iface `br-dummy`, published service target (`192.168.0.2:80` or `[fd49:efd7:54aa::1]:80`).
Integration role: Consumed by bridge/nftabler unit tests; catches regressions in policy branching across hairpin/internal/ICC/gateway-mode/loopback-bind/WSL2 flags.

Risks: `nat-unprotected` accepts broad ingress in bridge-forward chain; exposure depends on upstream filtering. No unpublished-port drop gate in this variant; relies on surrounding network controls. Loopback publish path is sensitive to interface naming (`lo`/`loopback0`) and can regress on platform differences.

Study notes:

- Tuple: hairpin=true, internal=false, icc=true, masq=false, snat=true, gwm=nat-unprotected, bindlh=true, wsl2mirrored=true, family=ip.

- Behavior markers: DNAT; external bridge mode, ICC allow, UNPROTECTED path; no direct-access drop rule; loopback protection active; WSL2 loopback allow present; postrouting=SNAT path (host and/or egress), hairpin self-access masquerade.
