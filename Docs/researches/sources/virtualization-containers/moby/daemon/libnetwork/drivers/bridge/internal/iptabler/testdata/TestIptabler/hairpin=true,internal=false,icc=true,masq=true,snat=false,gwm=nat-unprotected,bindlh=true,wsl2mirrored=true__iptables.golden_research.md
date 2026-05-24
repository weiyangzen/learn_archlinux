# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/iptabler/testdata/TestIptabler/hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__iptables.golden

Source group: `group-032530-17fd5d1a7012`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=routed,bindlh=false__iptables.golden`
- **Purpose & integration:** Golden IPv4 rules for routed gateway mode with published port and hairpin enabled; validates `iptabler` chain wiring (`DOCKER-FORWARD -> DOCKER-CT/INTERNAL/BRIDGE -> DOCKER`).
- **Key config/deps:** `DOCKER` allows published `tcp/80`, allows `icmp` egress to bridge, then drops non-bridge ingress; NAT has local-dst jump to `DOCKER`, hairpin self-MASQUERADE, and DNAT `:8080 -> 192.168.0.2:80`. Depends on `addrtype`, `conntrack`, `tcp`, `icmp`.
- **Risks/study notes:** No localhost-bind hardening (`bindlh=false`), so DNAT rule is not `-d 127.0.0.1`; regressions likely in routed-vs-nat rule selection and ICMP allowance.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=routed,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** Same routed scenario, but localhost-bound publish in WSL2 mirrored mode.
- **Key config/deps:** Adds raw `PREROUTING` allow for `loopback0` to `127.0.0.1:8080`, plus drop for non-`lo`; DNAT is constrained to `-d 127.0.0.1`. Filter/NAT base same as routed case.
- **Risks/study notes:** Ordering of `loopback0 ACCEPT` before non-`lo DROP` is critical; wrong order breaks host-loopback publish in mirrored networking.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=routed,bindlh=true__ip6tables.golden`
- **Purpose & integration:** Golden IPv6 routed+bind-localhost behavior.
- **Key config/deps:** `DOCKER` allows published `tcp/80`, allows `ipv6-icmp`, then drops non-bridge ingress; DNAT to `[fd49:...::1]:80` with `! -s fe80::/10` and `-d ::1/128`; hairpin self-MASQUERADE present.
- **Risks/study notes:** Link-local exclusion and `::1` destination guard are easy regression points; watch ICMPv6 allowance parity with IPv4 `icmp`.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=false,gwm=routed,bindlh=true__iptables.golden`
- **Purpose & integration:** Routed IPv4 with localhost-bind enforcement (non-WSL variant).
- **Key config/deps:** Raw drop on `127.0.0.1:8080` for non-`lo`; DNAT constrained to `-d 127.0.0.1`; filter/NAT chain topology same as routed protected mode.
- **Risks/study notes:** Missing `loopback0` exception is expected here; accidental insertion would conflate normal Linux and WSL2 behavior.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=false__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT gateway with explicit SNAT and no extra masquerade policy.
- **Key config/deps:** Raw anti-direct-routing drop to container IP if ingress not bridge; filter allows published `tcp/80`, then drops non-bridge ingress; NAT uses `SNAT --to-source fd34:...::123`, plus hairpin self-MASQUERADE and DNAT.
- **Risks/study notes:** Critical distinction: SNAT replaces MASQUERADE for egress policy; keep hairpin self-MASQUERADE even when SNAT is active.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=false__iptables.golden`
- **Purpose & integration:** IPv4 equivalent of NAT+SNAT protected mode.
- **Key config/deps:** Raw drop for direct dst `192.168.0.2` from non-bridge; NAT uses `SNAT --to-source 192.168.123.0`; DNAT to container; hairpin self-MASQUERADE present.
- **Risks/study notes:** Easy to break by incorrectly adding subnet-wide SNAT (should not be present when `masq=false` here).

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** NAT+SNAT protected with localhost bind and WSL2 mirrored loopback handling.
- **Key config/deps:** Combines raw direct-IP drop + `loopback0` allow + non-`lo` localhost drop; DNAT bound to `127.0.0.1`.
- **Risks/study notes:** Three raw rules must coexist correctly; high risk of precedence bugs.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=true__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT+SNAT with localhost bind.
- **Key config/deps:** Raw direct-IP drop; DNAT includes `-d ::1/128` and `! -s fe80::/10`; SNAT to fixed IPv6 source; hairpin self-MASQUERADE retained.
- **Risks/study notes:** Verify IPv6 localhost-binding semantics remain `::1`-scoped and link-local excluded.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat,bindlh=true__iptables.golden`
- **Purpose & integration:** IPv4 NAT+SNAT protected with localhost binding.
- **Key config/deps:** Raw has both direct-IP drop and localhost non-`lo` drop; NAT has fixed SNAT source and DNAT restricted to `127.0.0.1`.
- **Risks/study notes:** Confusing interaction between anti-direct rule and localhost-only publish is a common policy regression area.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=false__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT-unprotected mode snapshot.
- **Key config/deps:** No raw anti-direct drop; filter `DOCKER` has permissive `! -i br-dummy -o br-dummy -j ACCEPT`; NAT uses fixed SNAT + DNAT + hairpin self-MASQUERADE.
- **Risks/study notes:** Security posture intentionally broader; ensure protected-mode drop rules are absent.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=false__iptables.golden`
- **Purpose & integration:** IPv4 NAT-unprotected with SNAT.
- **Key config/deps:** Same permissive filter pattern as IPv6; NAT has fixed SNAT, DNAT port publish, hairpin self-MASQUERADE.
- **Risks/study notes:** Unprotected mode can be accidentally tightened by shared code paths; this file guards that regression.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** NAT-unprotected + localhost bind + WSL2 mirrored.
- **Key config/deps:** Adds raw `loopback0` allow and localhost drop; still no direct-IP drop; DNAT limited to `127.0.0.1`.
- **Risks/study notes:** Confirms bind-localhost hardening is orthogonal to protected/unprotected gateway mode.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=true__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT-unprotected with localhost bind.
- **Key config/deps:** Raw unchanged (no anti-direct rule); DNAT has `-d ::1/128`; SNAT fixed source; permissive bridge ingress allow in filter.
- **Risks/study notes:** Ensure bind-localhost does not accidentally add protected-mode raw drops for unprotected gateway.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=true__iptables.golden`
- **Purpose & integration:** IPv4 NAT-unprotected + bind-localhost.
- **Key config/deps:** Raw only localhost non-`lo` drop; filter permissive; NAT fixed SNAT + localhost-targeted DNAT + hairpin self-MASQUERADE.
- **Risks/study notes:** Raw section differences versus protected NAT are the main test oracle.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=false__ip6tables.golden`
- **Purpose & integration:** IPv6 routed mode with explicit SNAT.
- **Key config/deps:** No raw anti-direct drop; filter includes `ipv6-icmp` allow and default drop for non-bridge ingress; NAT uses fixed SNAT + DNAT + hairpin self-MASQUERADE.
- **Risks/study notes:** Routed mode retaining SNAT local-source rule is subtle; ensure ICMPv6 allowance remains present.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=false__iptables.golden`
- **Purpose & integration:** IPv4 routed + SNAT.
- **Key config/deps:** Filter has `icmp` allow then drop; NAT fixed SNAT source + DNAT + hairpin self-MASQUERADE; no raw drops.
- **Risks/study notes:** Distinguish from NAT mode (which has raw direct-IP drop and no ICMP allow rule).

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** Routed+SNAT with localhost bind in WSL2 mirrored mode.
- **Key config/deps:** Raw includes loopback0 allow + non-`lo` localhost drop; DNAT to localhost only; routed filter pattern retained.
- **Risks/study notes:** Confirms WSL-specific raw exception works in routed mode too.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=true__ip6tables.golden`
- **Purpose & integration:** IPv6 routed+SNAT+bind-localhost.
- **Key config/deps:** DNAT restricted to `::1`; link-local source exclusion; routed filter includes `ipv6-icmp` allow.
- **Risks/study notes:** IPv6 publish hardening + routed ICMP behavior are coupled regression targets.

### `sources/.../hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=true__iptables.golden`
- **Purpose & integration:** IPv4 routed+SNAT+bind-localhost.
- **Key config/deps:** Raw localhost non-`lo` drop; filter ICMP allow + drop; NAT SNAT fixed source + localhost DNAT + hairpin self-MASQUERADE.
- **Risks/study notes:** Common failure is losing ICMP allow when bind-localhost path is toggled.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=false__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT protected with MASQUERADE egress policy.
- **Key config/deps:** Raw direct-IP drop; NAT includes local-source MASQUERADE, subnet MASQUERADE (`fd49:...::/64 ! -o br-dummy`), hairpin self-MASQUERADE, DNAT publish.
- **Risks/study notes:** Distinguish subnet MASQUERADE (present) from fixed SNAT (absent).

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=false__iptables.golden`
- **Purpose & integration:** IPv4 NAT protected with masquerading.
- **Key config/deps:** Raw direct-IP drop; NAT has `-s 192.168.0.0/24 ! -o br-dummy -j MASQUERADE`, local-source MASQ, hairpin MASQ, DNAT.
- **Risks/study notes:** Subnet CIDR correctness (`/24`) is key for egress behavior.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** NAT+MASQ with localhost bind and WSL2 mirrored loopback.
- **Key config/deps:** Raw has direct-IP drop + `loopback0` allow + localhost drop; NAT keeps subnet MASQ and localhost DNAT.
- **Risks/study notes:** Multi-rule raw validation catches platform-specific regressions.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=true__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT+MASQ with localhost bind.
- **Key config/deps:** Raw direct-IP drop; NAT subnet MASQ + localhost-only DNAT (`::1`) + hairpin MASQ.
- **Risks/study notes:** Ensure IPv6 subnet MASQ remains MASQ (not SNAT) in this config.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=true__iptables.golden`
- **Purpose & integration:** IPv4 NAT+MASQ with localhost bind.
- **Key config/deps:** Raw direct-IP and localhost non-`lo` drops; NAT subnet MASQ + localhost DNAT + hairpin MASQ.
- **Risks/study notes:** Policy overlap makes rule ordering test-sensitive.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=false__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT-unprotected with MASQ.
- **Key config/deps:** Filter permissive ingress accept to bridge; NAT local+subnet MASQ plus DNAT/hairpin MASQ; no raw drops.
- **Risks/study notes:** Confirms unprotected mode should not synthesize protected ingress restrictions.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=false__iptables.golden`
- **Purpose & integration:** IPv4 NAT-unprotected+MASQ counterpart.
- **Key config/deps:** Same permissive `DOCKER` rule; NAT subnet MASQ and DNAT publish.
- **Risks/study notes:** Easy to regress by accidentally inserting direct-IP raw drop.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** NAT-unprotected+MASQ with localhost bind in mirrored WSL2.
- **Key config/deps:** Raw loopback0 allow + localhost drop only; NAT subnet MASQ and localhost DNAT.
- **Risks/study notes:** Validates WSL bind handling independent from gateway protection level.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT-unprotected+MASQ with localhost bind.
- **Key config/deps:** Permissive filter, no raw direct drop, localhost-scoped DNAT, subnet MASQ.
- **Risks/study notes:** `::1` bind filter must remain while still allowing unprotected routing behavior.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true__iptables.golden`
- **Purpose & integration:** IPv4 NAT-unprotected+MASQ with localhost bind.
- **Key config/deps:** Raw localhost drop; permissive filter; NAT local+subnet+hairpin MASQ and localhost DNAT.
- **Risks/study notes:** Good differential check versus NAT protected variant (missing direct-IP raw drop by design).

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=false__ip6tables.golden`
- **Purpose & integration:** IPv6 routed+MASQ without explicit SNAT.
- **Key config/deps:** Filter includes `ipv6-icmp` allow; NAT has only local-source MASQ + hairpin MASQ + DNAT (no subnet-wide MASQ).
- **Risks/study notes:** Routed mode should not inject subnet egress masquerade rule.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=false__iptables.golden`
- **Purpose & integration:** IPv4 routed+MASQ.
- **Key config/deps:** Filter ICMP allow + restrictive drop; NAT local MASQ and hairpin MASQ; DNAT unrestricted by localhost.
- **Risks/study notes:** Compare against `gwm=nat` to ensure absence of direct-IP raw drop and subnet MASQ.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** Routed+MASQ with localhost binding and WSL loopback exception.
- **Key config/deps:** Raw loopback0 allow + localhost drop; NAT localhost DNAT; routed filter semantics unchanged.
- **Risks/study notes:** WSL-specific raw accept must not leak into non-WSL goldens.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=true__ip6tables.golden`
- **Purpose & integration:** IPv6 routed+MASQ+bind-localhost.
- **Key config/deps:** `ipv6-icmp` allow present; DNAT to `::1`-scoped localhost publish; MASQ local/hairpin only.
- **Risks/study notes:** Preserve ICMPv6 allowance and `fe80::/10` exclusion in DNAT source match.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=true__iptables.golden`
- **Purpose & integration:** IPv4 routed+MASQ+localhost bind.
- **Key config/deps:** Raw localhost non-`lo` drop; filter with ICMP allow then deny; NAT local MASQ + hairpin MASQ + localhost DNAT.
- **Risks/study notes:** Small rule deltas vs non-bind file are easy to miss in generator changes.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=false__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT protected with fixed SNAT and subnet SNAT.
- **Key config/deps:** Raw direct-IP drop; NAT includes local SNAT, subnet SNAT (`/64 ! -o br-dummy`), hairpin MASQ, DNAT.
- **Risks/study notes:** Mixed SNAT+MASQ behavior (SNAT for egress, MASQ for hairpin) is intentional and fragile.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=false__iptables.golden`
- **Purpose & integration:** IPv4 NAT protected with SNAT+subnet SNAT.
- **Key config/deps:** Raw direct-IP drop; NAT local SNAT + subnet SNAT (`192.168.0.0/24 ! -o br-dummy`) + hairpin MASQ + DNAT.
- **Risks/study notes:** Distinguish from `snat=true,masq=false` where subnet SNAT rule should be absent.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** NAT SNAT+MASQ with localhost bind and WSL mirrored.
- **Key config/deps:** Raw direct-IP drop + loopback0 allow + localhost drop; NAT SNAT local/subnet, hairpin MASQ, localhost DNAT.
- **Risks/study notes:** Most complex IPv4 rule combination in this batch; high-value regression sentinel.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=true__ip6tables.golden`
- **Purpose & integration:** IPv6 NAT SNAT+MASQ with localhost bind.
- **Key config/deps:** Raw direct-IP drop; NAT local/subnet SNAT + hairpin MASQ + localhost DNAT with `::1` and non-link-local source.
- **Risks/study notes:** Verify coexistence of SNAT and DNAT guards in ip6 path.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=true__iptables.golden`
- **Purpose & integration:** IPv4 NAT SNAT+MASQ with localhost bind.
- **Key config/deps:** Raw direct-IP and localhost drops; NAT local/subnet SNAT and localhost DNAT.
- **Risks/study notes:** Raw/nat interplay can reorder incorrectly; this file anchors expected sequence.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=false__ip6tables.golden`
- **Purpose & integration:** IPv6 nat-unprotected with SNAT+subnet SNAT.
- **Key config/deps:** Filter permissive bridge ingress; NAT local/subnet SNAT + hairpin MASQ + DNAT; no raw drops.
- **Risks/study notes:** Confirms unprotected mode remains permissive even with strongest egress rewriting settings.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=false__iptables.golden`
- **Purpose & integration:** IPv4 nat-unprotected with SNAT+subnet SNAT.
- **Key config/deps:** Same permissive filter + SNAT/NAT composition as ip6 counterpart.
- **Risks/study notes:** Guardrail against accidentally applying protected ingress drops.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** nat-unprotected + SNAT + localhost bind + WSL mirrored.
- **Key config/deps:** Raw loopback0 allow and non-`lo` localhost drop; NAT local/subnet SNAT and localhost DNAT.
- **Risks/study notes:** Ensures mirrored-loopback exception is preserved even in unprotected mode.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=true__ip6tables.golden`
- **Purpose & integration:** IPv6 nat-unprotected + SNAT with localhost binding.
- **Key config/deps:** No raw drops; permissive filter; SNAT local+subnet; localhost DNAT and hairpin MASQ.
- **Risks/study notes:** `-d ::1/128` restriction must remain despite unprotected gateway semantics.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=true__iptables.golden`
- **Purpose & integration:** IPv4 nat-unprotected + SNAT with localhost binding.
- **Key config/deps:** Raw localhost drop only; permissive filter; SNAT local+subnet and localhost DNAT.
- **Risks/study notes:** Differential vs protected nat is mainly raw direct-IP drop absence.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=false__ip6tables.golden`
- **Purpose & integration:** IPv6 routed with explicit SNAT and MASQ hairpin.
- **Key config/deps:** Filter includes `ipv6-icmp` allow; NAT local SNAT only (no subnet SNAT) + DNAT + hairpin MASQ.
- **Risks/study notes:** Routed mode should keep ICMP allow and avoid nat-mode subnet SNAT rule.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=false__iptables.golden`
- **Purpose & integration:** IPv4 routed with SNAT.
- **Key config/deps:** Filter ICMP allow + drop; NAT local SNAT + DNAT + hairpin MASQ; raw empty.
- **Risks/study notes:** Easy confusion with nat mode where raw direct-IP drop exists.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** Routed+SNAT with localhost binding and WSL mirrored loopback exception.
- **Key config/deps:** Raw has loopback0 accept + non-`lo` localhost drop; NAT localhost DNAT + local SNAT.
- **Risks/study notes:** Order-dependent raw behavior remains the key reliability point.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=true__ip6tables.golden`
- **Purpose & integration:** IPv6 routed+SNAT+localhost bind.
- **Key config/deps:** DNAT guarded by `! -s fe80::/10` and `-d ::1/128`; filter includes `ipv6-icmp` allow.
- **Risks/study notes:** IPv6 link-local source carve-out should not be dropped during refactors.

### `sources/.../hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=true__iptables.golden`
- **Purpose & integration:** IPv4 routed+SNAT+localhost bind.
- **Key config/deps:** Raw localhost drop; filter icmp allow then drop; NAT local SNAT + localhost DNAT + hairpin MASQ.
- **Risks/study notes:** Confirms routed-mode ICMP support survives with bind-localhost path.

### `sources/.../hairpin=true,internal=true,icc=false,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** Internal network mode (no external publish/NAT), ICC disabled, WSL flag should not materially alter output.
- **Key config/deps:** Filter only forwarding framework and `DOCKER-INTERNAL` boundary drops; explicit intra-bridge `DROP` (`-i br-dummy -o br-dummy`). NAT only has local-dst jump stubs, no DNAT/SNAT/MASQ rules.
- **Risks/study notes:** Validates internal isolation: no port-publish rules should leak in from non-internal paths.

### `sources/.../hairpin=true,internal=true,icc=false__ip6tables.golden`
- **Purpose & integration:** IPv6 internal mode with ICC off.
- **Key config/deps:** Similar to IPv4 internal, but boundary checks use IPv6 subnet and interface-direction guards (`! -i br-dummy` / `! -o br-dummy` forms).
- **Risks/study notes:** Interface+CIDR condition combinations are subtle; direction inversion bugs are possible.

### `sources/.../hairpin=true,internal=true,icc=false__iptables.golden`
- **Purpose & integration:** IPv4 internal mode, ICC off baseline.
- **Key config/deps:** `DOCKER-FORWARD` ends with intra-bridge `DROP`; `DOCKER-INTERNAL` enforces source/destination subnet constraints; NAT unchanged minimal stubs.
- **Risks/study notes:** Confirms internal mode suppresses DNAT publish entirely.

### `sources/.../hairpin=true,internal=true,icc=true,wsl2mirrored=true__iptables.golden`
- **Purpose & integration:** Internal mode with ICC enabled (WSL mirrored variant).
- **Key config/deps:** Same as internal baseline except intra-bridge rule is `ACCEPT` instead of `DROP`; boundary drops in `DOCKER-INTERNAL` remain.
- **Risks/study notes:** Ensures ICC only toggles east-west same-bridge policy, not subnet boundary enforcement.

### `sources/.../hairpin=true,internal=true,icc=true__ip6tables.golden`
- **Purpose & integration:** IPv6 internal+ICC enabled.
- **Key config/deps:** Intra-bridge `ACCEPT`; IPv6 boundary drop rules retained; no NAT transformation rules.
- **Risks/study notes:** Useful comparator against ICC=false file to verify single-rule delta.

### `sources/.../hairpin=true,internal=true,icc=true__iptables.golden`
- **Purpose & integration:** IPv4 internal+ICC enabled baseline.
- **Key config/deps:** Same chain scaffold; intra-bridge `ACCEPT`; subnet boundary drops enforce internal-only reachability.
- **Risks/study notes:** Internal mode must remain publish-free regardless of hairpin flag.

### `sources/.../no__ip6tables.golden`
- **Purpose & integration:** “No rules” control fixture for IPv6 when iptables programming is disabled.
- **Key config/deps:** Only default table headers/chains in `raw/filter/nat`; no `DOCKER*` chains or rules.
- **Risks/study notes:** Detects accidental side effects when feature should be fully off.

### `sources/.../no__iptables.golden`
- **Purpose & integration:** IPv4 control fixture mirroring disabled iptables behavior.
- **Key config/deps:** Default builtin chains only; no Docker-managed chains/rules.
- **Risks/study notes:** Baseline for asserting idempotent “do nothing” path in renderer.

