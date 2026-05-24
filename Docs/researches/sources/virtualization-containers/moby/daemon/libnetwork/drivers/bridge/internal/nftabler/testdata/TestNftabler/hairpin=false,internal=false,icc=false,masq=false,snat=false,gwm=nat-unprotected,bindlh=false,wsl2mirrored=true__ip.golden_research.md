# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/nftabler/testdata/TestNftabler/hairpin=false,internal=false,icc=false,masq=false,snat=false,gwm=nat-unprotected,bindlh=false,wsl2mirrored=true__ip.golden

Source group: `group-032532-29d0e5b9802c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `.gitattributes`
**Purpose:** Marks `*.golden` as generated artifacts for testdata hygiene.  
**Important symbols/config:** `*.golden linguist-generated=true`.  
**Dependencies:** GitHub Linguist metadata handling.  
**Integration role:** Keeps large snapshot corpus from being treated as hand-authored code in repo stats/reviews.  
**Risks:** If omitted, review noise and language stats skew.  
**Study notes:** This signals the rest of this directory is expected-output fixtures.

## FILE: `cleaned,hairpin=false,wsl2mirrored=true__ip.golden`
**Purpose:** Minimal “cleaned” IPv4 nftables baseline with WSL2 mirrored-mode safeguard.  
**Important symbols/config:** base table/chains/maps; `nat-prerouting-and-output` contains loopback return for `loopback0` + `127.0.0.0/8`.  
**Dependencies:** nftables `fib`, `vmap`, interface naming (`loopback0`).  
**Integration role:** Golden snapshot for cleanup path with hairpin disabled under WSL2 mirrored semantics.  
**Risks:** Hard dependency on interface naming (`loopback0`) in expected output.  
**Study notes:** Delta vs non-WSL cleaned file is only loopback rule presence.

## FILE: `cleaned,hairpin=false__ip.golden`
**Purpose:** Minimal cleaned IPv4 baseline without WSL2 special-case rule.  
**Important symbols/config:** empty `nat-prerouting-and-output`; standard hooks/maps.  
**Dependencies:** nftables hook model and bridge jump maps.  
**Integration role:** “No extra behavior” expectation for cleanup mode.  
**Risks:** Any default rule insertion would break snapshot stability.  
**Study notes:** Useful control fixture for diffing feature flags.

## FILE: `cleaned,hairpin=false__ip6.golden`
**Purpose:** IPv6 equivalent of cleaned baseline.  
**Important symbols/config:** `ip6 daddr != ::1` in `nat-OUTPUT`; otherwise same structure.  
**Dependencies:** nftables IPv6 expressions + local-address FIB lookup.  
**Integration role:** Verifies parity between IPv4/IPv6 cleanup output.  
**Risks:** IPv6 local-loopback handling differs from IPv4 CIDR style; easy to regress parser/emitter parity.  
**Study notes:** Track IPv4/IPv6 expression differences only, not chain topology.

## FILE: `cleaned,hairpin=true,wsl2mirrored=true__ip.golden`
**Purpose:** Cleaned IPv4 baseline with hairpin enabled and WSL2 mirrored mode.  
**Important symbols/config:** `nat-OUTPUT` uses unconditional local `fib` jump; no explicit extra rule in custom chain.  
**Dependencies:** hairpin flag behavior in rule generator.  
**Integration role:** Asserts that hairpin toggles `nat-OUTPUT` condition semantics.  
**Risks:** Hairpin/non-hairpin condition changes are subtle and easy to miss in review.  
**Study notes:** Compare with `hairpin=false` cleaned fixture for the key predicate change.

## FILE: `cleaned,hairpin=true__ip.golden`
**Purpose:** Cleaned IPv4 baseline, hairpin enabled, no WSL2 special casing.  
**Important symbols/config:** same as prior minus WSL2 loopback handling.  
**Dependencies:** same nft core primitives.  
**Integration role:** Control fixture for hairpin behavior without host-environment quirks.  
**Risks:** Behavior drift between WSL and non-WSL codepaths.  
**Study notes:** Should stay structurally identical to WSL variant except loopback path.

## FILE: `cleaned,hairpin=true__ip6.golden`
**Purpose:** IPv6 cleaned baseline with hairpin enabled.  
**Important symbols/config:** local-FIB jump in `nat-OUTPUT`, IPv6 address forms.  
**Dependencies:** nftables IPv6 support.  
**Integration role:** Ensures hairpin semantics are consistent in IPv6 emitter.  
**Risks:** Divergent IPv6 handling when hairpin logic evolves.  
**Study notes:** Validate against IPv4 for logic parity, not textual identity.

---

## Matrix Notes for Remaining Golden Files (manifest-ordered families)

These files are a generated config matrix over:
- `hairpin=false` (in this chunk),
- `internal=false`,
- `icc={false,true}`,
- `masq={false,true}`,
- `snat={false,true}`,
- `gwm={nat,nat-unprotected,routed}`,
- `bindlh={false,true}`,
- optional `wsl2mirrored=true` (IPv4 only variants),
- address family `{ip, ip6}`.

### Family: `gwm=nat`, `bindlh=false`, `wsl2mirrored=true` (and non-WSL twin), `ip/ip6`
**Purpose:** Published-port DNAT with protected forwarding model.  
**Important symbols/config:**  
- DNAT rule in `nat-prerouting-and-output` (`tcp dport 8080 -> container:80`).  
- `raw-PREROUTING` direct-access drop (`DROP DIRECT ACCESS`) for container IP when protected mode applies.  
- `filter-forward-in__br-dummy`: `ct established,related`, ICC action, published-port allow, then `UNPUBLISHED PORT DROP`.  
**Dependencies:** nftables NAT/filter/raw hooks; container subnet + bridge names.  
**Integration role:** Canonical bridge mode with port publishing and direct-IP protection.  
**Risks:** Incorrect rule order can bypass unpublished-port protection.  
**Study notes:** This is the core “secure default” template.

### Family: `gwm=nat`, `bindlh=true`, `ip/ip6`, optional `wsl2mirrored=true`
**Purpose:** Localhost-bound published port behavior.  
**Important symbols/config:**  
- DNAT requires destination localhost (`127.0.0.1` or `::1` with IPv6 constraints).  
- `raw-PREROUTING` drops remote loopback (`iifname != "lo"`).  
- WSL2 variant adds explicit `loopback0` accept and `127/8` return handling.  
**Dependencies:** Host loopback interface semantics, WSL mirrored mode quirk handling.  
**Integration role:** Enforces “bind to localhost only” safety for published ports.  
**Risks:** Interface-name mismatches (`lo` vs `loopback0`) can break accessibility or security.  
**Study notes:** Most sensitive host-environment branch in this dataset.

### Family: `gwm=nat-unprotected` (`bindlh` true/false; WSL/no-WSL; ip/ip6)
**Purpose:** DNAT without unpublished-port protection.  
**Important symbols/config:**  
- Inbound forward chain ends with `accept comment "UNPROTECTED"` (instead of published-port allow + drop).  
- `raw-PREROUTING` typically empty except loopback-remote-drop when `bindlh=true`.  
**Dependencies:** Same NAT path as `nat`, but relaxed policy model.  
**Integration role:** Legacy/compat mode where broader inbound reachability is allowed.  
**Risks:** Intended exposure increase; easy to enable unintentionally via config drift.  
**Study notes:** Key delta is policy posture, not NAT mechanics.

### Family: `gwm=routed` (`bindlh` true/false; WSL/no-WSL; ip/ip6)
**Purpose:** Routed mode with explicit ICMP allowance in forward-in chain.  
**Important symbols/config:**  
- Adds ICMP allow (`ip protocol icmp` / `meta l4proto ipv6-icmp`).  
- Still uses DNAT for published ports in these fixtures; no postrouting NAT action for routed gateway mode.  
**Dependencies:** ICMP handling for path MTU/discovery reachability.  
**Integration role:** Ensures routed mode retains connectivity-critical ICMP while preserving port-publish policy.  
**Risks:** Missing ICMP permit can cause hard-to-debug connectivity issues.  
**Study notes:** ICMP rule is the distinguishing routed-mode signature.

### Family Axis: `icc=false` vs `icc=true`
**Purpose:** Inter-container communication policy toggle.  
**Important symbols/config:**  
- `icc=false`: `iifname "br-dummy" ... drop comment "ICC"`.  
- `icc=true`: same match but `accept comment "ICC"`.  
**Dependencies:** Bridge ingress interface matching.  
**Integration role:** Enforces network isolation policy between containers on same bridge.  
**Risks:** Single verdict flip drastically changes east-west traffic exposure.  
**Study notes:** This is a high-impact one-line policy pivot.

### Family Axis: `masq` / `snat` combinations (postrouting-out chain)
**Purpose:** Egress source translation policy.  
**Important symbols/config:**  
- `masq=false,snat=false`: empty `nat-postrouting-out__br-dummy`.  
- `masq=true,snat=false`: `masquerade` for bridge subnet egress.  
- `masq=true,snat=true`: explicit `snat to ...` overrides masquerade style.  
- `masq=false,snat=true` appears in filenames but fixtures here still show no SNAT postrouting rule in many combinations: indicates generator may gate SNAT by additional conditions (or this chunk captures cases where SNAT is inert).  
**Dependencies:** Correct source CIDRs and egress interface matching (`oifname != "br-dummy"`).  
**Integration role:** Validates NAT egress behavior matrix across IPv4/IPv6.  
**Risks:** Wrong source translation can break outbound connectivity or auditing assumptions.  
**Study notes:** Verify whether `snat=true` without `masq=true` is intentionally no-op in generator logic.

### Family Axis: IPv4 vs IPv6 fixture pairs
**Purpose:** Ensure dual-stack parity.  
**Important symbols/config:**  
- IPv6 DNAT often includes `ip6 saddr != fe80::/10` guard to exclude link-local sources.  
- IPv6 loopback match uses `::1`; ICMP uses `meta l4proto ipv6-icmp`.  
- IPv6 MASQ/SNAT uses IPv6 source prefixes/targets.  
**Dependencies:** nftables dual-stack syntax correctness.  
**Integration role:** Prevents regressions where one address family diverges semantically.  
**Risks:** Silent dual-stack policy skew (common in rule emitters).  
**Study notes:** Compare by semantic intent, not literal expression shape.

### Family Axis: WSL2 mirrored variants (`...,wsl2mirrored=true__ip.golden`)
**Purpose:** Handle Windows/WSL loopback forwarding edge cases.  
**Important symbols/config:**  
- `loopback0` return/accept rules and remote-loopback drops coexist with normal DNAT/protection logic.  
**Dependencies:** WSL2 mirrored networking behavior and interface naming.  
**Integration role:** Maintains expected accessibility for local-only published ports while blocking remote loopback abuse.  
**Risks:** Highly environment-specific; brittle if interface names/semantics change.  
**Study notes:** Keep these fixtures isolated in tests to avoid false failures on non-WSL assumptions.

---

## Cross-cutting integration takeaways
- The directory is a golden-snapshot matrix for the nftables rule emitter in Docker bridge driver internals.  
- Core stable scaffold across all files: `docker-bridges` table, vmap jump maps, global hook chains, per-bridge subchains.  
- Policy behavior is primarily controlled by small verdict/rule deltas; test value comes from exhaustive combinatorics.  
- Main regression risks: rule ordering, interface predicates (`lo`/`loopback0`/`br-dummy`), and IPv4/IPv6 semantic drift.

