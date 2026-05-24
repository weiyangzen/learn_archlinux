# Research: sources/base-system/networkmanager/src/core/platform/tests/test-route.c

Source group: `group-003974-6e45fbcd5fcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/platform/tests/test-route.c`

**Purpose**
- Comprehensive platform-layer test suite for route/rule behavior in NetworkManager’s Linux backend.
- Validates add/change/delete/list/get semantics for IPv4/IPv6 routes, routing rules, blackhole route types, MPTCP endpoint tracking, and cache consistency under randomized netlink activity.

**Important symbols and configuration**
- Test environment hooks/macros: `NMTSTP_ENV1_*`, `DEVICE_NAME`, `NM_PLATFORM_GET`, `EX`.
- Async wait helpers:
  - `_wait_for_ipv4_addr_device_route()` waits for kernel-generated connected route after IPv4 address add.
  - `_wait_for_ipv6_addr_non_tentative()` waits for tentative IPv6 addr to settle before route assertions.
- Route signal callbacks: `ip4_route_callback()`, `ip6_route_callback()` verify signal type and increment `SignalData`.
- Core route tests:
  - `test_ip4_route_metric0()` checks metric-0 deletion corner cases.
  - `test_ip4_route()`, `test_ip6_route()` cover CRUD + listing equality checks.
  - `test_ip4_route_get()`, `test_ip6_route_get()` validate lookup path (`nm_platform_ip_route_get`) and clone semantics.
  - `test_via()` exercises IPv4 route via IPv6 gateway (`RTA_VIA`).
  - `test_ip4_route_options()`, `test_ip6_route_options()` verify advanced attrs (mtu/cwnd/window/tos/onlink/pref_src/etc.) and normalization.
- Routing rule machinery:
  - `_rule_check_kernel_support*()` probes per-attribute kernel support (`FRA_*`) and caches capability.
  - `_rule_create_random()` fuzz-generates varied `NMPlatformRoutingRule`.
  - `_rule_fuzzy_equal()` applies kernel-bug-aware equivalence for add/delete matching quirks.
  - `test_rule()` stress-tests add/delete/sync/global-tracker flows with known kernel caveats.
- Other focused tests:
  - `test_blackhole()` for `RTN_BLACKHOLE/UNREACHABLE/PROHIBIT/THROW`.
  - `test_mptcp()` + permission/family checks for MPTCP endpoint tracking with `NMPGlobalTracker`.
  - `test_cache_consistency_routes()` randomized `ip route` ops + platform cache consistency checks.
  - `test_ip4_rtnh_onlink()`, `test_ip4_route_onlink_per_nexthop()` assert ONLINK comparison semantics.
- Registration: `_nmtstp_setup_tests()` gates many tests behind `nmtstp_is_root_test()` and interface count requirements.

**Dependencies**
- Linux headers: `rtnetlink.h`, `fib_rules.h`.
- NetworkManager platform internals: `nm-platform-utils`, object/cache APIs (`NMPObject`, lookup/iterators), `NMPGlobalTracker`.
- External tooling via test helpers: frequent `ip` command invocation; expects kernel/netlink behavior and namespace setup from test harness.

**Integration role**
- Acts as regression guard for NMPlatform’s netlink cache correctness and API behavior.
- Encodes known kernel bugs as tolerated/skip-aware behavior to keep CI meaningful while still asserting invariants NM depends on.

**Risks / fragility**
- Heavily timing- and kernel-version-sensitive (signal timing, tentative IPv6 state, route notifications).
- Root-only and capability-dependent paths (rules, MPTCP, certain route operations).
- Randomized fuzz-style flows can be hard to reproduce without seed/log capture.
- Kernel bug workarounds reduce strictness in some paths (intentional fuzzy matching).
- Potential cleanup/indexing bug candidate in `test_ip6_route_options()`: address deletion loop indexes `rts_add[i]` instead of address array fields, worth verifying.

**Study notes**
- Start by mapping object compare modes (`ID`, `ECMP_ID`, `SEMANTICALLY`, `FULL`) to expectations in ONLINK tests.
- Trace rule tests with focus on kernel-support probing + fuzzy-equality rationale.
- For failures, prioritize signal-wait paths and normalization (`nm_platform_ip_route_normalize`) before assuming logic errors.

---

## `sources/base-system/networkmanager/src/core/platform/tests/test-tc.c`

**Purpose**
- Validates traffic-control qdisc synchronization between desired state (`known`) and platform cache/kernel state.

**Important symbols and configuration**
- Constructors/helpers:
  - `qdisc_new(ifindex, kind, parent)` creates `NMP_OBJECT_TYPE_QDISC`.
  - `qdiscs_lookup(ifindex)` clones cached qdiscs for interface.
- Tests:
  - `test_qdisc1()` syncs to `fq_codel` root + `ingress`.
  - `test_qdisc_fq_codel()` verifies fq_codel params (`limit`, `flows`, `quantum`, custom `handle`).
  - `test_qdisc_sfq()` verifies sfq params (`perturb_period`, `quantum`, `flows`).
  - `test_qdisc_tbf()` verifies parent/child hierarchy: root `tbf` + child `sfq`, and tbf shaping params (`rate`, `burst`, `limit`).
- Setup function differs from route tests:
  - `_nmtstp_setup_platform_func = nm_linux_platform_setup_with_tc_cache` (explicit TC cache-enabled platform setup).

**Dependencies**
- Linux `pkt_sched.h` for TC constants (`TC_H_ROOT`, `TC_H_INGRESS`, `TC_H_MAKE`).
- NetworkManager platform object/lookup APIs.
- External `tc` command use through test helpers (`tc qdisc add/del`).

**Integration role**
- Regression coverage for `nm_platform_tc_sync()` translation of desired qdisc graph into kernel state and cache reflection.
- Ensures NM can accurately manage qdisc configuration and read back effective settings.

**Risks / fragility**
- Requires `tc` availability and kernel qdisc support.
- Ordering assumptions in `plat->pdata[0/1]` could be sensitive if cache ordering semantics change.
- Root/capability requirements implied by qdisc manipulation.

**Study notes**
- Read together with NMPlatform TC sync implementation to understand reconciliation logic (replace vs preserve vs delete).
- Verify whether qdisc ordering is guaranteed by comparator/sort key or incidental in current backend.

