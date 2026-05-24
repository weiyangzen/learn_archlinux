# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden

Source group: `group-032534-fb2ad8076821`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=true__ip.golden`
- **Purpose:** Expected IPv4 nftables for a non-internal bridge with hairpin + host SNAT, unprotected gateway mode, loopback-bound published port.
- **Important symbols/config:** `DNAT` only for `127.0.0.1:8080 -> 192.168.0.2:80`; `raw-PREROUTING` drops non-`lo` traffic to loopback port; `filter-forward-in` has `ICC` accept then `UNPROTECTED` accept; `nat-postrouting-in` does `SNAT FROM HOST` + `MASQ TO OWN PORT`.
- **Dependencies/integration:** Depends on conntrack (`ct state`), nft `fib`, bridge jump maps (`br-dummy`), and per-bridge chain fanout from shared `docker-bridges` table.
- **Risks/study notes:** `UNPROTECTED` bypasses unpublished-port filtering; security relies mainly on loopback guard in raw chain.

### `hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=nat-unprotected,bindlh=true__ip6.golden`
- **Purpose:** IPv6 counterpart of previous case with loopback-bound published port and host SNAT.
- **Important symbols/config:** `DNAT` to `[fd49:...::1]:80` gated by `ip6 saddr != fe80::/10` and `ip6 daddr ::1`; `filter-forward-in` ends in `UNPROTECTED` accept; `nat-postrouting-in` uses fixed `snat`.
- **Dependencies/integration:** Same chain-map architecture; depends on IPv6 conntrack and `fib`.
- **Risks/study notes:** Link-local exclusion prevents odd local routing cases; unprotected forward policy remains permissive.

### `hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=false__ip.golden`
- **Purpose:** Routed gateway mode, IPv4, no masquerade, fixed SNAT, globally bound published port.
- **Important symbols/config:** Broad `DNAT` on `tcp dport 8080`; `filter-forward-in` allows `ICMP`, `ICC`, explicit published tuple, then `UNPUBLISHED PORT DROP`; `nat-postrouting-out` empty (routed mode).
- **Dependencies/integration:** Uses forward filtering (not raw direct-access drop) to enforce publication.
- **Risks/study notes:** Broad DNAT surface; correctness depends on final drop rule order in `filter-forward-in`.

### `hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=false__ip6.golden`
- **Purpose:** IPv6 routed-mode analogue with fixed SNAT.
- **Important symbols/config:** `DNAT` on non-link-local source to container; `ipv6-icmp` allowed; unpublished destinations dropped in forward-in; no outbound NAT in routed mode.
- **Dependencies/integration:** IPv6 `meta l4proto ipv6-icmp` and conntrack are key.
- **Risks/study notes:** Same policy sensitivity as IPv4; ensure ICMP allowance remains before drop.

### `hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`
- **Purpose:** Routed IPv4 with loopback-bound publish and WSL2 mirrored-loopback exception.
- **Important symbols/config:** `raw-PREROUTING` explicitly `ACCEPT WSL2 LOOPBACK` on `loopback0`, then `DROP REMOTE LOOPBACK`; forward-in still does ICMP + ICC + published-port allow + unpublished drop.
- **Dependencies/integration:** Integrates Windows/WSL mirrored NIC behavior into Linux raw hook protection.
- **Risks/study notes:** Rule order is critical: accept for `loopback0` must precede generic loopback drop.

### `hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=true__ip.golden`
- **Purpose:** Routed IPv4 with localhost-only binding, no WSL2 special case.
- **Important symbols/config:** Loopback-only DNAT + raw non-`lo` drop; forward-in includes ICMP + ICC + published-port allow + final unpublished drop.
- **Dependencies/integration:** Combines raw loopback protection with forward publication enforcement.
- **Risks/study notes:** Stronger exposure control than `bindlh=false`; still depends on forward chain for container-IP access control.

### `hairpin=true,internal=false,icc=true,masq=false,snat=true,gwm=routed,bindlh=true__ip6.golden`
- **Purpose:** IPv6 version of routed + localhost-binding behavior.
- **Important symbols/config:** DNAT requires `ip6 daddr ::1` and non-link-local source; forward-in allows ICMPv6 + ICC + published tuple + drop.
- **Dependencies/integration:** No IPv6 raw loopback drop rule here; relies on DNAT match constraints.
- **Risks/study notes:** Verify host-loopback semantics are fully captured by DNAT predicate alone.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=false__ip.golden`
- **Purpose:** NAT gateway mode with masquerade (no fixed SNAT), broad publish.
- **Important symbols/config:** `raw` has `DROP DIRECT ACCESS` to container IP from non-bridge input; forward-in enforces published-port allow + drop; postrouting does host masquerade and subnet egress masquerade.
- **Dependencies/integration:** Classic Docker NAT posture: raw anti-bypass + forward publication gate + postrouting masquerade.
- **Risks/study notes:** More dynamic source IP rewrite; debugging return paths can be harder than fixed SNAT.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=false__ip6.golden`
- **Purpose:** IPv6 NAT-mode counterpart using masquerade.
- **Important symbols/config:** `DROP DIRECT ACCESS` on IPv6 container IP; non-link-local DNAT; host + egress masquerade rules.
- **Dependencies/integration:** Requires nft NAT66 support and conntrack behavior consistency.
- **Risks/study notes:** NAT66 may have different operational expectations; ensure test intent matches product policy.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=true,wsl2mirrored=true__ip.golden`
- **Purpose:** NAT mode + localhost binding + WSL2 mirrored loopback exception.
- **Important symbols/config:** Raw chain contains both `DROP DIRECT ACCESS` and loopback allow/drop pair; DNAT only on `127.0.0.1`.
- **Dependencies/integration:** Combines anti-bypass, host-loopback hardening, and WSL interoperability.
- **Risks/study notes:** Three raw controls interact; regression risk is mostly ordering mistakes.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=true__ip.golden`
- **Purpose:** NAT mode with localhost-only publish (no WSL2 exception).
- **Important symbols/config:** `DROP DIRECT ACCESS` plus `DROP REMOTE LOOPBACK`; masquerade for host and bridge subnet.
- **Dependencies/integration:** Integrates DNAT, raw prefilter, forward publication policy, and postrouting NAT.
- **Risks/study notes:** Tight external exposure; local-only assumptions should be validated in integration tests.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat,bindlh=true__ip6.golden`
- **Purpose:** IPv6 NAT mode with local-host-style bind semantics.
- **Important symbols/config:** DNAT includes `ip6 daddr ::1`; raw only enforces `DROP DIRECT ACCESS` (no explicit loopback drop).
- **Dependencies/integration:** IPv6 constraints split between DNAT predicate and raw direct-access guard.
- **Risks/study notes:** Asymmetric with IPv4 raw loopback handling; worth checking intended parity.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=false__ip.golden`
- **Purpose:** NAT postrouting enabled, but forward path explicitly unprotected.
- **Important symbols/config:** No direct-access drop; forward-in ends with `UNPROTECTED` accept; egress masquerade still active.
- **Dependencies/integration:** Tests gwm switch overriding normal publication filters while keeping NAT path.
- **Risks/study notes:** Highest exposure among NAT variants; suitable only where policy intentionally trusts L2/L3 domain.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=false__ip6.golden`
- **Purpose:** IPv6 equivalent of unprotected NAT mode with masquerade.
- **Important symbols/config:** Forward-in permissive `UNPROTECTED`; no raw direct-access drop; outbound masquerade active.
- **Dependencies/integration:** Mirrors IPv4 policy shape with IPv6 DNAT/masq primitives.
- **Risks/study notes:** Same intentional openness; publication-based isolation is absent.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`
- **Purpose:** Unprotected NAT with localhost-bound publish and WSL2 loopback exception.
- **Important symbols/config:** Raw only has loopback allow/drop controls (no direct-access drop); forward-in `UNPROTECTED`.
- **Dependencies/integration:** Exposure control limited to loopback publish path; bridge forwarding broadly open.
- **Risks/study notes:** Easy to misread as “secure because bind-localhost”; bridge traffic remains permissive.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true__ip.golden`
- **Purpose:** Same as above without WSL2 explicit `loopback0` allow.
- **Important symbols/config:** Localhost DNAT + raw remote-loopback drop + unprotected forward accept.
- **Dependencies/integration:** Tests bind-localhost behavior independent of direct-access filtering.
- **Risks/study notes:** Unprotected forwarding can still expose unpublished paths via bridge ingress.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=nat-unprotected,bindlh=true__ip6.golden`
- **Purpose:** IPv6 unprotected NAT + localhost-binding semantics.
- **Important symbols/config:** DNAT constrained to `::1` and non-link-local source; no extra raw controls; forward-in `UNPROTECTED`.
- **Dependencies/integration:** Depends on DNAT predicate and permissive forward policy.
- **Risks/study notes:** Security boundary is weak on forwarding; loopback-only publish does not equal full isolation.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=false__ip.golden`
- **Purpose:** Routed mode with masquerade-from-host only (no outbound NAT in routed path).
- **Important symbols/config:** Forward-in: ICMP + ICC + published tuple + unpublished drop; `nat-postrouting-out` empty.
- **Dependencies/integration:** Routed model shifts control to forward filtering rather than egress NAT.
- **Risks/study notes:** Ensure consumers do not assume subnet masquerade when routed mode is set.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=false__ip6.golden`
- **Purpose:** IPv6 routed analogue with host masquerade rule retained.
- **Important symbols/config:** ICMPv6 allow + publication drop policy; no outbound NAT chain entries.
- **Dependencies/integration:** Similar behavior to snat=true routed variants except NAT action type.
- **Risks/study notes:** Functional difference vs fixed SNAT matters for observability and policy tooling.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`
- **Purpose:** Routed + localhost-bound publish + WSL2 loopback allowance.
- **Important symbols/config:** Raw `loopback0` accept then remote-loopback drop; forward publication filters remain active.
- **Dependencies/integration:** Hybrid of routed filtering and host-loopback compatibility exception.
- **Risks/study notes:** WSL-specific rule should stay narrowly scoped to loopback publish tuple.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=true__ip.golden`
- **Purpose:** Routed + localhost bind, no WSL exception.
- **Important symbols/config:** Localhost DNAT; raw drop for remote loopback; forward unpublished drop intact.
- **Dependencies/integration:** Standard non-WSL local bind protection in IPv4 routed mode.
- **Risks/study notes:** Consistency check with nat/routed matrices is important; easy to regress one branch.

### `hairpin=true,internal=false,icc=true,masq=true,snat=false,gwm=routed,bindlh=true__ip6.golden`
- **Purpose:** IPv6 routed + local bind equivalent.
- **Important symbols/config:** `ip6 daddr ::1` DNAT constraint; ICMPv6 allow; forward unpublished drop.
- **Dependencies/integration:** Uses DNAT condition rather than raw loopback filtering for bind-local behavior.
- **Risks/study notes:** Verify parity expectations with IPv4 tests where raw loopback drops exist.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=false__ip.golden`
- **Purpose:** NAT gateway with fixed SNAT for host and egress.
- **Important symbols/config:** Raw `DROP DIRECT ACCESS`; broad DNAT; `nat-postrouting-in/out` both use explicit `snat to 192.168.123.0`.
- **Dependencies/integration:** Represents deterministic source rewrite variant of NAT mode.
- **Risks/study notes:** Static SNAT address must remain valid in environment assumptions.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=false__ip6.golden`
- **Purpose:** IPv6 NAT + fixed SNAT variant.
- **Important symbols/config:** Raw direct-access drop; DNAT from non-link-local; explicit SNAT to `fd34:...::123` for host and egress.
- **Dependencies/integration:** NAT66 + deterministic source address mapping.
- **Risks/study notes:** Static SNAT can conflict with routing/prefix changes if assumptions drift.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=true,wsl2mirrored=true__ip.golden`
- **Purpose:** NAT + fixed SNAT + localhost bind + WSL2 loopback allow.
- **Important symbols/config:** Raw chain combines `DROP DIRECT ACCESS`, `ACCEPT WSL2 LOOPBACK`, and `DROP REMOTE LOOPBACK`; DNAT on `127.0.0.1`.
- **Dependencies/integration:** Maximal raw-hook policy composition in this matrix.
- **Risks/study notes:** Most fragile to rule-reordering regressions.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=true__ip.golden`
- **Purpose:** NAT + fixed SNAT + localhost bind (no WSL2 exception).
- **Important symbols/config:** Raw direct-access drop + remote-loopback drop; explicit SNAT host/outbound.
- **Dependencies/integration:** Security controls split between raw and forward chains.
- **Risks/study notes:** Ensure both controls remain present; omission of either meaningfully widens exposure.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat,bindlh=true__ip6.golden`
- **Purpose:** IPv6 version of NAT+SNAT+bind-localhost.
- **Important symbols/config:** Raw direct-access drop; DNAT to `::1` target tuple; explicit SNAT host/outbound.
- **Dependencies/integration:** IPv6 policy mostly via direct-access guard + DNAT conditions.
- **Risks/study notes:** Validate whether absence of explicit IPv6 remote-loopback raw drop is intentional.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=false__ip.golden`
- **Purpose:** Unprotected forwarding with fixed SNAT and outbound SNAT.
- **Important symbols/config:** Forward-in `UNPROTECTED` accept; no raw direct-access drop; postrouting uses explicit SNAT.
- **Dependencies/integration:** Tests decoupling of NAT behavior from forwarding protection.
- **Risks/study notes:** Network intentionally open despite SNAT; not publication-safe.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=false__ip6.golden`
- **Purpose:** IPv6 equivalent of unprotected + fixed SNAT NAT mode.
- **Important symbols/config:** Non-link-local DNAT, permissive forward-in, explicit host/outbound SNAT.
- **Dependencies/integration:** Similar to IPv4 case with NAT66 SNAT primitives.
- **Risks/study notes:** Same permissive exposure risks as IPv4 unprotected mode.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=true,wsl2mirrored=true__ip.golden`
- **Purpose:** Unprotected + fixed SNAT with localhost binding and WSL2 loopback exception.
- **Important symbols/config:** Raw `loopback0` accept then remote-loopback drop; forward-in still `UNPROTECTED`; explicit SNAT host/outbound.
- **Dependencies/integration:** Bind-local controls are present, but forwarding policy remains open.
- **Risks/study notes:** Potential false sense of security if readers equate localhost publish with full isolation.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=true__ip.golden`
- **Purpose:** Same as above without WSL2 special case.
- **Important symbols/config:** Localhost DNAT + remote-loopback raw drop + unprotected forward accept + fixed SNAT rules.
- **Dependencies/integration:** Matrix point validating bind-local + unprotected + SNAT combination.
- **Risks/study notes:** Exposure primarily controlled only for loopback tuple.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=nat-unprotected,bindlh=true__ip6.golden`
- **Purpose:** IPv6 unprotected + SNAT + local bind variant.
- **Important symbols/config:** DNAT constrained to `::1`; forward-in permissive; explicit SNAT host/outbound.
- **Dependencies/integration:** IPv6 path mirrors policy intent from IPv4 with fewer raw checks.
- **Risks/study notes:** Review parity with IPv4 for loopback hardening expectations.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=false__ip.golden`
- **Purpose:** Routed mode with fixed host SNAT and no outbound NAT.
- **Important symbols/config:** Forward-in has ICMP allow + published-port allow + unpublished drop; `nat-postrouting-out` empty.
- **Dependencies/integration:** Uses routed semantics; forwarding filter is primary gate.
- **Risks/study notes:** Static SNAT only for host-originated local-saddr traffic may surprise operators.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=false__ip6.golden`
- **Purpose:** IPv6 routed + fixed host SNAT counterpart.
- **Important symbols/config:** ICMPv6 allowed; unpublished drop present; no outbound NAT entries.
- **Dependencies/integration:** Relies on per-bridge filter chain correctness more than NAT chain content.
- **Risks/study notes:** Routed path can appear “NAT-like” because host SNAT rule still exists.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=true,wsl2mirrored=true__ip.golden`
- **Purpose:** Routed + fixed SNAT + localhost bind + WSL2 loopback allow.
- **Important symbols/config:** Raw has WSL accept then remote-loopback drop; forward-in includes ICMP/publication enforcement.
- **Dependencies/integration:** Combines routed filtering matrix with Windows interoperability edge case.
- **Risks/study notes:** Keep WSL rule scoped; avoid accidentally exempting non-loopback traffic.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=true__ip.golden`
- **Purpose:** Routed + fixed SNAT + localhost bind, no WSL exception.
- **Important symbols/config:** Localhost DNAT, remote-loopback drop, forward unpublished drop.
- **Dependencies/integration:** Baseline routed bind-local IPv4 behavior.
- **Risks/study notes:** Regression target for any bind-local policy refactor.

### `hairpin=true,internal=false,icc=true,masq=true,snat=true,gwm=routed,bindlh=true__ip6.golden`
- **Purpose:** IPv6 routed + fixed SNAT + local bind equivalent.
- **Important symbols/config:** DNAT predicate includes `::1`; ICMPv6 accept + publication drop; host SNAT present.
- **Dependencies/integration:** Standard IPv6 routed matrix point.
- **Risks/study notes:** Verify local bind assumptions with host networking stack behavior.

### `hairpin=true,internal=true,icc=false,wsl2mirrored=true__ip.golden`
- **Purpose:** Internal-only network, ICC disabled, no port publication/NAT.
- **Important symbols/config:** `nat-prerouting-and-output` empty; forward-in drops non-bridge ingress and then drops ICC traffic; forward-out drops non-bridge egress.
- **Dependencies/integration:** Acts as strict isolation profile within same jump-map framework.
- **Risks/study notes:** `wsl2mirrored` flag appears inert here (no loopback publish rules emitted).

### `hairpin=true,internal=true,icc=false__ip.golden`
- **Purpose:** Same strict internal IPv4 profile without WSL2 flag.
- **Important symbols/config:** Identical control shape: ingress/egress confinement + ICC drop; no NAT rules.
- **Dependencies/integration:** Validates internal-network branch independent of WSL conditionals.
- **Risks/study notes:** Hairpin flag has no visible NAT effect in fully internal/no-publish scenario.

### `hairpin=true,internal=true,icc=false__ip6.golden`
- **Purpose:** IPv6 strict internal-only, ICC disabled.
- **Important symbols/config:** Same as IPv4 internal strict mode; empty NAT-specific inner chains.
- **Dependencies/integration:** Confirms parity of internal isolation across protocol families.
- **Risks/study notes:** Ensure no unintended IPv6 leakage when NAT chains are empty.

### `hairpin=true,internal=true,icc=true,wsl2mirrored=true__ip.golden`
- **Purpose:** Internal-only network with ICC allowed (east-west allowed, north-south blocked).
- **Important symbols/config:** Non-bridge ingress dropped; ICC rule is accept; non-bridge egress dropped; no DNAT/SNAT/masq rules.
- **Dependencies/integration:** Tests ICC toggle behavior under `internal=true`.
- **Risks/study notes:** `wsl2mirrored` again appears non-impacting in internal-no-publish path.

### `hairpin=true,internal=true,icc=true__ip.golden`
- **Purpose:** Same internal IPv4 with ICC enabled.
- **Important symbols/config:** Internal ingress/egress confinement plus ICC accept; NAT inner chains empty.
- **Dependencies/integration:** Baseline for comparing ICC enabled vs disabled internal profiles.
- **Risks/study notes:** East-west container traffic allowed; still isolated from external interfaces.

### `hairpin=true,internal=true,icc=true__ip6.golden`
- **Purpose:** IPv6 equivalent of internal-only with ICC allowed.
- **Important symbols/config:** Same confinement logic and empty NAT payload chains.
- **Dependencies/integration:** Completes IPv4/IPv6 matrix for internal+ICC=true.
- **Risks/study notes:** Minimal rule set is easier to audit; verify no missing protocol-specific deny requirements.

