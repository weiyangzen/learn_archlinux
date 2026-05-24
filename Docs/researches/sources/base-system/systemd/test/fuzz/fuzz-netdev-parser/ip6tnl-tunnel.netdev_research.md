# Research: sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/ip6tnl-tunnel.netdev

Source group: `group-008929-02131ec034f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/6rd-tunnel.netdev`
- **Purpose:** Valid seed for SIT tunnel with 6rd extension fields.
- **Important symbols/config:** `[NetDev] Kind=sit`; `[Tunnel] Local/Remote`; `IPv6RapidDeploymentPrefix=2602::/24`.
- **Dependencies:** NetDev core parser + tunnel address/prefix parser for SIT.
- **Integration role:** Baseline positive case for tunnel parsing with 6rd-specific option.
- **Risks/study notes:** Confirms prefix parsing and kind/section compatibility.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/batadv.netdev`
- **Purpose:** Valid BATMAN-adv config exercising many boolean/numeric/unit keys.
- **Important symbols/config:** `[BatmanAdvanced] GatewayMode`, `RoutingAlgorithm=batman-v`, bandwidth and interval fields.
- **Dependencies:** BATADV section parser, time-size parsers (`OriginatorIntervalSec`, `GatewayBandwidth*`).
- **Integration role:** Broad coverage for advanced mesh options and enum handling.
- **Risks/study notes:** Good for detecting unit conversion bugs and boolean coercion regressions.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/bond-backup.netdev`
- **Purpose:** Minimal valid active-backup bond seed.
- **Important symbols/config:** `[Bond] Mode=active-backup`.
- **Dependencies:** Bond mode enum parser.
- **Integration role:** Simple positive control for bond kind with minimal options.
- **Risks/study notes:** Useful to separate mode-specific failures from unrelated bond fields.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/bond.netdev`
- **Purpose:** Rich bond configuration stress case.
- **Important symbols/config:** LACP/MII/delay/hash/actor keys; duplicate `AdActorSystem` line.
- **Dependencies:** Bond parser + MAC parser + time/integer converters.
- **Integration role:** High-coverage positive-ish seed including duplicate-key behavior.
- **Risks/study notes:** Duplicate assignment precedence and sanitizer paths are explicitly exercised.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/bridge-2.netdev`
- **Purpose:** Minimal bridge declaration.
- **Important symbols/config:** `[NetDev] Kind=bridge` only.
- **Dependencies:** NetDev core section parser.
- **Integration role:** Baseline for kind-only bridge parsing.
- **Risks/study notes:** Helps catch regressions requiring optional `[Bridge]` fields incorrectly.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/bridge.netdev`
- **Purpose:** Full bridge option coverage.
- **Important symbols/config:** STP timers/priority plus multicast flags; includes whitespace variant `MulticastQuerier= true`.
- **Dependencies:** Bridge parser + time/int/bool parsing.
- **Integration role:** Valid bridge behavior and whitespace tolerance check.
- **Risks/study notes:** Checks bool normalization and timer bounds handling.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/crash-null-address`
- **Purpose:** Reproducer-like malformed tunnel input with NUL and conflicting `Local` assignments.
- **Important symbols/config:** `Kind=erspan`; `Local=\0Local=::`; `Local=` empty.
- **Dependencies:** INI tokenizer robustness and tunnel address parser.
- **Integration role:** Negative corpus for crash resistance under embedded NUL/empty values.
- **Risks/study notes:** High risk area: truncation, parser state desync, NULL handling.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/dummy-2.netdev`
- **Purpose:** Minimal dummy device seed.
- **Important symbols/config:** `Name=dummy98`, `Kind=dummy`.
- **Dependencies:** NetDev core parser.
- **Integration role:** Simple valid control sample.
- **Risks/study notes:** Complements other minimal-kind files for parser baseline.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/dummy.netdev`
- **Purpose:** Another minimal dummy seed with different name.
- **Important symbols/config:** `Name=test1`, `Kind=dummy`.
- **Dependencies:** NetDev core parser.
- **Integration role:** Name variation coverage for same kind.
- **Risks/study notes:** Useful for name validation edge checks.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/erspan-tunnel.netdev`
- **Purpose:** Valid ERSPAN tunnel with optional tunnel flags.
- **Important symbols/config:** `Independent=true`, `ERSPANIndex`, `Key`, `SerializeTunneledPackets`.
- **Dependencies:** ERSPAN/tunnel parser + IPv4 parsing + integer/bool parsing.
- **Integration role:** Positive case for ERSPAN-specific options.
- **Risks/study notes:** Verifies optional-key acceptance and field compatibility.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/geneve.netdev`
- **Purpose:** Valid GENEVE netdev config.
- **Important symbols/config:** `[GENEVE] Id`, `Remote`, `TTL`, checksums, `DestinationPort`.
- **Dependencies:** GENEVE section parser + IP/port parsing.
- **Integration role:** Protocol-specific option coverage for encapsulation device.
- **Risks/study notes:** Port/checksum flags are common compatibility points.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/github-10615`
- **Purpose:** Regression seed for duplicate `MACAddress` handling.
- **Important symbols/config:** `Kind=veth`; same `MACAddress` set twice.
- **Dependencies:** NetDev key dedup/override logic.
- **Integration role:** Tracks a historical GitHub issue path.
- **Risks/study notes:** Ensures duplicate identical keys do not crash or mis-parse.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/github-10629`
- **Purpose:** Kind/section mismatch regression input.
- **Important symbols/config:** `Kind=vcan` with a `[VLAN]` section and VLAN keys.
- **Dependencies:** Cross-section validator and kind-specific dispatch.
- **Integration role:** Negative check that foreign sections are rejected/safely ignored.
- **Risks/study notes:** Prevents accidental acceptance of incompatible section trees.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/github-15968`
- **Purpose:** Highly malformed mixed-section reproducer for parser resilience.
- **Important symbols/config:** Reordered/repeated `[NetDev]`, `[L2TP]`, `[L2TPSession]`; empty `SessionId`; stray token `b`.
- **Dependencies:** INI parser state machine + L2TP section handlers.
- **Integration role:** Historical crash/bug regression from issue tracker.
- **Risks/study notes:** Tests recovery from broken grammar and late `Kind=` placement.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/gre-tunnel.netdev`
- **Purpose:** Valid GRE tunnel seed.
- **Important symbols/config:** `Kind=gre`; tunnel `Local/Remote`.
- **Dependencies:** Tunnel parser for GRE + IPv4 address parsing.
- **Integration role:** Baseline positive GRE case.
- **Risks/study notes:** Useful control for GRE-family parsing.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/gretap-tunnel.netdev`
- **Purpose:** Valid GRETAP tunnel seed.
- **Important symbols/config:** `Kind=gretap`; `Local/Remote`.
- **Dependencies:** GRE TAP tunnel parser + IPv4 parsing.
- **Integration role:** Covers L2 GRE variant.
- **Risks/study notes:** Ensures gretap kind dispatch separate from gre kind.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/ip6gre-tunnel.netdev`
- **Purpose:** Valid IPv6 GRE TAP tunnel sample.
- **Important symbols/config:** `Kind=ip6gretap`; IPv6 `Local/Remote`.
- **Dependencies:** IPv6 tunnel parser + address parser.
- **Integration role:** Positive case for IPv6 GRE family.
- **Risks/study notes:** Confirms IPv6 literal handling path.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/ip6tnl-tunnel.netdev`
- **Purpose:** Valid IP6 tunnel with explicit mode.
- **Important symbols/config:** `Kind=ip6tnl`; `[Tunnel] Mode=ip6ip6`; IPv6 endpoints.
- **Dependencies:** Tunnel mode enum + IPv6 parser.
- **Integration role:** Mode-specific coverage for ip6tnl.
- **Risks/study notes:** Good for mode validation regression checks.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/ipip-tunnel.netdev`
- **Purpose:** Valid IPIP tunnel with MTU override.
- **Important symbols/config:** `Kind=ipip`; `MTUBytes=1480`; IPv4 `Local/Remote`.
- **Dependencies:** NetDev core + tunnel parser + MTU parser.
- **Integration role:** Positive path for IPIP plus generic NetDev key handling.
- **Risks/study notes:** MTU and endpoint parsing interactions are exercised.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/ipip-tunnel2.netdev`
- **Purpose:** Variant of IPIP tunnel adding independence flag.
- **Important symbols/config:** Same as above plus `[Tunnel] Independent=true`.
- **Dependencies:** Tunnel boolean parsing for `Independent`.
- **Integration role:** Extends IPIP coverage to optional tunnel flags.
- **Risks/study notes:** Checks optional-feature handling without breaking base parsing.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/ipvlan.netdev`
- **Purpose:** Valid IPVLAN config.
- **Important symbols/config:** `[IPVLAN] Mode=L2`.
- **Dependencies:** IPVLAN mode enum parser.
- **Integration role:** Positive control for ipvlan-specific section.
- **Risks/study notes:** Mode parsing is key compatibility axis.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/macvlan.netdev`
- **Purpose:** Minimal MACVLAN declaration.
- **Important symbols/config:** `Kind=macvlan`.
- **Dependencies:** Kind dispatch only.
- **Integration role:** Bare-minimum valid seed for macvlan.
- **Risks/study notes:** Ensures optional section absence is tolerated.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/macvtap.netdev`
- **Purpose:** Minimal MACVTAP declaration.
- **Important symbols/config:** `Kind=macvtap`.
- **Dependencies:** Kind dispatch only.
- **Integration role:** Baseline for macvtap parser path.
- **Risks/study notes:** Useful for quick sanity in fuzz minimization.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-11279`
- **Purpose:** OSS-Fuzz crash seed with embedded NUL and section restart.
- **Important symbols/config:** Starts `Kind=wireguard`, broken `[Tunnel]`, then new `[NetDev] Kind=ipip`.
- **Dependencies:** Robust tokenization across NUL and mid-file section transitions.
- **Integration role:** Regression corpus for malformed multi-kind stream.
- **Risks/study notes:** Parser confusion/state carryover between kinds is the main risk.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-11280`
- **Purpose:** OSS-Fuzz seed mixing VLAN and WireGuardPeer sections.
- **Important symbols/config:** `Kind=vlan`, malformed `PublicKey` with NUL, then `Kind=wireguard`.
- **Dependencies:** Section-kind validation + key parser robustness.
- **Integration role:** Negative test for invalid section under wrong kind and truncation.
- **Risks/study notes:** Prevents out-of-bounds or invalid memory use on bad key blobs.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-11286`
- **Purpose:** OSS-Fuzz malformed wireguard/tunnel/ipip crossover.
- **Important symbols/config:** `Kind=wireguard ` (trailing space), broken `[Tunnel]`, later `[NetDev] Kind=ipip`.
- **Dependencies:** Whitespace normalization + section recovery.
- **Integration role:** Regression for parser behavior under corrupt section boundaries.
- **Risks/study notes:** Trailing-space enums and NUL splits are key edge cases.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-11287`
- **Purpose:** OSS-Fuzz malformed peer section in VLAN context.
- **Important symbols/config:** `Kind=vlan`, `[Peer]` and stray bytes, later `Kind=veth`.
- **Dependencies:** Unknown/foreign section handling and restart behavior.
- **Integration role:** Ensures parser safely handles misplaced peer sections.
- **Risks/study notes:** Prevents false binding of keys to wrong structure.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-11296`
- **Purpose:** Pathological whitespace/bracket corruption seed.
- **Important symbols/config:** Broken section names (`[         ]`, misaligned keys), NUL, later `Kind=ipip`.
- **Dependencies:** Lexer robustness for malformed headers and padding.
- **Integration role:** Stress test for parser tolerance and error paths.
- **Risks/study notes:** High risk for infinite-loop/slow-path in header scanning.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-11297`
- **Purpose:** Mixed bond/wireguard malformed seed.
- **Important symbols/config:** `Kind=bond` then `[WireGuardPeer] AllowedIPs=\0` then new `Kind=wireguard`.
- **Dependencies:** Section-type gating + NUL-safe value parsing.
- **Integration role:** Regression for cross-kind contamination.
- **Risks/study notes:** Ensures malformed AllowedIPs cannot corrupt parser state.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-11299`
- **Purpose:** Corrupted vxcan/bond mixed configuration.
- **Important symbols/config:** `Kind=vxcan`, `[Bond]` partial content, NUL within `Name`.
- **Dependencies:** String termination handling + kind-section validator.
- **Integration role:** Negative robustness case from OSS-Fuzz.
- **Risks/study notes:** NUL in key/value and partial lines are critical crash vectors.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-11324`
- **Purpose:** Malformed ip6gretap tunnel seed with broken boolean and MAC.
- **Important symbols/config:** `Independent=t\0[NetDev]`, malformed `MACAddress=2.2.9`.
- **Dependencies:** Bool parser, address parser, tokenizer.
- **Integration role:** Regression around boolean truncation and field reentry.
- **Risks/study notes:** Detects improper fallback/defaulting on corrupt bool tokens.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-11344`
- **Purpose:** Duplicate/conflicting tunnel local endpoint values.
- **Important symbols/config:** `Kind=vti`; `Local=::` then `Local=any`.
- **Dependencies:** Tunnel endpoint parser and duplicate-key resolution.
- **Integration role:** Reproducer for endpoint validation/override logic.
- **Risks/study notes:** `any` keyword vs explicit IPv6 literal precedence is key.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-13719`
- **Purpose:** WireGuard duplicate endpoint malformed values.
- **Important symbols/config:** `[WireGuardPeer] Endpoint=:0` and `Endpoint=:8`.
- **Dependencies:** Endpoint host:port parser and duplicate-key handling.
- **Integration role:** OSS-Fuzz regression for bad endpoint syntax.
- **Risks/study notes:** Empty host parsing and repeated invalid endpoints are targeted.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-13884`
- **Purpose:** Dense random/corrupt multi-section seed.
- **Important symbols/config:** Mixed `[Match]`, `[GENEVE]`, `[Bond]`, invalid chars/NULs, repeated fragments.
- **Dependencies:** Generic INI parser resilience under arbitrary bytes.
- **Integration role:** Fuzz stress corpus for parser hardening, not semantic correctness.
- **Risks/study notes:** Key risks are parser desynchronization and excessive error-path cost.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-13886`
- **Purpose:** Extremely large adversarial corpus entry combining long runs, repeated WireGuard blocks, and random inserted valid snippets.
- **Important symbols/config:** Massive repeated `a` payloads, malformed sections, many `WireGuardPeer`/`Endpoint` variants, occasional valid `NetDev` fragments.
- **Dependencies:** Memory/time behavior of tokenizer, section parser, and dedup/error handling.
- **Integration role:** Stress test for OOM, pathological runtime, and state reset correctness.
- **Risks/study notes:** Highest risk file in set for algorithmic complexity and resource exhaustion.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-14157`
- **Purpose:** Minimal invalid WireGuard peer public key case.
- **Important symbols/config:** `Kind=wireguard`; `[WireGuardPeer] PublicKey=e`.
- **Dependencies:** WireGuard key format validator.
- **Integration role:** Regression for short/invalid base64 key handling.
- **Risks/study notes:** Ensures decode failures are clean and non-crashing.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-14158`
- **Purpose:** Minimal invalid WireGuard private key case.
- **Important symbols/config:** `[WireGuard] PrivateKey=E`.
- **Dependencies:** WireGuard private key parser/validator.
- **Integration role:** Negative key-validation seed.
- **Risks/study notes:** Same class as above but local interface key path.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-22547`
- **Purpose:** MACsec receive channel duplicate block test.
- **Important symbols/config:** `Kind=macsec`; two identical `[MACsecReceiveChannel]` entries.
- **Dependencies:** MACsec subsection list handling and MAC/port parsing.
- **Integration role:** Reproducer for duplicate subsection semantics.
- **Risks/study notes:** Checks whether repeated channel definitions merge, append, or conflict safely.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/oss-fuzz-62556`
- **Purpose:** Large malformed MACsec association repetition seed with NUL delimiters, ending in a valid-ish `Kind=macsec`.
- **Important symbols/config:** Hundreds of `[MACsecReceiveAssociation] KeyFile=/dev/full\0...` repeats plus corrupted headers.
- **Dependencies:** Parser loop behavior, memory allocation for repeated sections, file-path value parsing.
- **Integration role:** OSS-Fuzz stress case for repetitive subsection ingestion.
- **Risks/study notes:** Strong signal for denial-of-service style issues (CPU/memory blowup) and NUL handling.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/sit-tunnel.netdev`
- **Purpose:** Baseline SIT tunnel without 6rd extras.
- **Important symbols/config:** `Kind=sit`; tunnel IPv4 endpoints.
- **Dependencies:** SIT tunnel parser + IPv4 parser.
- **Integration role:** Positive control complementary to `6rd-tunnel.netdev`.
- **Risks/study notes:** Distinguishes base SIT behavior from 6rd extension behavior.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/tap.netdev`
- **Purpose:** Valid TAP options coverage.
- **Important symbols/config:** `[Tap] MultiQueue=true`, `PacketInfo=true`.
- **Dependencies:** TAP-specific bool parser.
- **Integration role:** Positive option coverage for tap kind.
- **Risks/study notes:** Checks optional bool flags accepted and mapped.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/tun.netdev`
- **Purpose:** Valid TUN options coverage.
- **Important symbols/config:** `[Tun] MultiQueue=true`, `PacketInfo=true`.
- **Dependencies:** TUN-specific bool parser.
- **Integration role:** Parallel to TAP path for tun kind.
- **Risks/study notes:** Confirms separate section handler `[Tun]` vs `[Tap]`.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/vcan.netdev`
- **Purpose:** Minimal VCAN seed.
- **Important symbols/config:** `Kind=vcan`.
- **Dependencies:** NetDev kind parser.
- **Integration role:** Baseline positive case for virtual CAN.
- **Risks/study notes:** Useful when diagnosing kind dispatch regressions.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/veth.netdev`
- **Purpose:** Valid veth with peer sub-section.
- **Important symbols/config:** Parent `MACAddress`; `[Peer] Name` and `MACAddress`.
- **Dependencies:** Veth parser + peer subsection handling + MAC parser.
- **Integration role:** Positive case for multi-object netdev definition.
- **Risks/study notes:** Verifies peer binding logic and dual MAC parsing.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/vlan.netdev`
- **Purpose:** Valid VLAN configuration seed.
- **Important symbols/config:** `[VLAN] Id=99`, `GVRP/MVRP`, `LooseBinding`, `ReorderHeader`.
- **Dependencies:** VLAN parser + bool/int parsing.
- **Integration role:** Standard positive path for VLAN options.
- **Risks/study notes:** Covers protocol toggles commonly impacted by validation changes.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/vrf.netdev`
- **Purpose:** Valid VRF declaration with routing table.
- **Important symbols/config:** `[VRF] TableId=42`.
- **Dependencies:** VRF parser + numeric range validation.
- **Integration role:** Positive case for VRF-specific mandatory field.
- **Risks/study notes:** Table ID constraints are important for correctness checks.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/vti-tunnel.netdev`
- **Purpose:** Valid VTI tunnel seed (IPv4).
- **Important symbols/config:** `Kind=vti`; tunnel `Local/Remote`.
- **Dependencies:** VTI tunnel parser + IPv4 address handling.
- **Integration role:** Baseline for IPsec-related tunnel kind.
- **Risks/study notes:** Helps compare against malformed VTI cases.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/vti6-tunnel.netdev`
- **Purpose:** Valid VTI6 tunnel seed (IPv6).
- **Important symbols/config:** `Kind=vti6`; IPv6 endpoints.
- **Dependencies:** VTI6 parser + IPv6 parser.
- **Integration role:** IPv6 variant coverage for VTI.
- **Risks/study notes:** Ensures address-family-specific validation paths are exercised.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/vxlan.netdev`
- **Purpose:** Rich VXLAN option coverage.
- **Important symbols/config:** `Id=999`, miss notifications, checksum flags, `GroupPolicyExtension`, `DestinationPort=5555`.
- **Dependencies:** VXLAN parser + bool/int/port parsing.
- **Integration role:** High-value positive seed for feature-heavy VXLAN options.
- **Risks/study notes:** Many boolean toggles increase chance of parser mapping regressions.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/wg-dup-endpoint`
- **Purpose:** Duplicate invalid WireGuard endpoint repro (same pattern as oss-fuzz-13719).
- **Important symbols/config:** `Endpoint=:0` then `Endpoint=:8` in one peer.
- **Dependencies:** WireGuard endpoint parser + duplicate key behavior.
- **Integration role:** Dedicated regression fixture likely retained for deterministic repro.
- **Risks/study notes:** Confirms invalid endpoint values do not destabilize peer parsing.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/wireguard.netdev`
- **Purpose:** Canonical valid WireGuard sample.
- **Important symbols/config:** `[WireGuard] PrivateKey`, `ListenPort`; peer `PublicKey`, `AllowedIPs`, `Endpoint`.
- **Dependencies:** WireGuard key parsers, CIDR list parser, endpoint parser.
- **Integration role:** Primary positive control for WireGuard parsing path.
- **Risks/study notes:** Useful benchmark against malformed WireGuard fuzz seeds.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-netdev-parser/xfrm.netdev`
- **Purpose:** Valid XFRM interface config.
- **Important symbols/config:** `[Xfrm] InterfaceId=7`, `Independent=false`.
- **Dependencies:** XFRM section parser + integer/bool parsing.
- **Integration role:** Positive coverage for xfrm-specific keys.
- **Risks/study notes:** Confirms handling of independent-mode toggle and interface-id mapping.

