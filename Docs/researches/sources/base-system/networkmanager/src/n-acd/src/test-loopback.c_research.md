# Research: sources/base-system/networkmanager/src/n-acd/src/test-loopback.c

Source group: `group-004080-778e60ff5a43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/n-acd/src/libnacd.sym`
- **Purpose:** ELF version script defining public ABI for `LIBNACD_2`; hides all non-listed symbols.
- **Important symbols:** Exposes config/probe/context lifecycle, dispatch/event APIs, and probe announce/userdata APIs.
- **Integration role:** Enforces stable exported surface for downstream users and pkg-config consumers.
- **Risks:** Any public API change requires synchronized updates here; missing symbol causes link/runtime visibility regressions.

## `sources/base-system/networkmanager/src/n-acd/src/meson.build`
- **Purpose:** Build graph for `libnacd` (private static + shared), headers, pkg-config metadata, and tests.
- **Important configuration:** `-fvisibility=hidden`, version-script linking, `-Wl,--no-undefined`, `soversion: 0`.
- **Dependencies:** `c-list`, `c-rbtree`, `c-siphash`, `c-stdaux`; sources include core/probe/bpf/timer helper.
- **Integration role:** Keeps a strict public ABI while reusing private object archive for shared library and internal dependency.
- **Risks:** Mixed linkage (`libnacd_dep` links static private lib) can differ from shared runtime behavior in some test contexts.

## `sources/base-system/networkmanager/src/n-acd/src/n-acd-bpf.c`
- **Purpose:** Runtime creation of eBPF hash map + socket filter program for ARP ACD packet prefiltering.
- **Important symbols:** `n_acd_bpf_map_create/add/remove`, `n_acd_bpf_compile`, and internal `n_acd_syscall_bpf`.
- **Behavior:** Filter accepts only relevant ARP conflicts/probes for monitored IPv4s; drops self-MAC packets; map lookup gates by tracked IP.
- **Dependencies:** Linux `bpf(2)` syscall ABI, `linux/bpf.h`, ARP structs, endian helpers.
- **Integration role:** Optional acceleration/sanitization before userspace validation in `n-acd.c`.
- **Risks:** Kernel capability/permission requirements (`-EPERM` path), verifier/kernel compatibility sensitivity, map/program replacement timing nuances.

## `sources/base-system/networkmanager/src/n-acd/src/n-acd-private.h`
- **Purpose:** Internal data model/contracts shared across compilation units.
- **Important symbols/config:** `NAcd`, `NAcdProbe`, `NAcdEventNode`, internal states (`PROBING/CONFIGURING/ANNOUNCING/FAILED`), internal error `N_ACD_E_DROPPED`.
- **Dependencies:** intrusive lists/rbtree (`c-list`, `c-rbtree`), timer utility, public API types.
- **Integration role:** Defines ownership, queueing, BPF map accounting, timeout embedding, and internal helper prototypes.
- **Risks:** Tight coupling across modules; layout/state changes can silently break cross-file assumptions.

## `sources/base-system/networkmanager/src/n-acd/src/n-acd-probe.c`
- **Purpose:** Implements per-IP probe state machine: probing, ready signaling, announcing, conflict handling/defense.
- **Important symbols:** `n_acd_probe_new/free`, `n_acd_probe_handle_timeout`, `n_acd_probe_handle_packet`, `n_acd_probe_announce`, userdata setters/getters.
- **Configuration/timing:** Uses RFC5227 constants but scaled via `timeout_msecs` multiplier; `0` skips probing.
- **Dependencies:** context helpers (`n_acd_send`, `n_acd_raise`, BPF map maintenance), timer scheduling, RB-tree uniqueness checks.
- **Integration role:** Core business logic producing `READY/USED/DEFENDED/CONFLICT` events.
- **Risks:** Duplicate-IP semantics are deliberate and subtle; defense rate-limit path and dropped-send handling are easy regression points.

## `sources/base-system/networkmanager/src/n-acd/src/n-acd.c`
- **Purpose:** Context lifecycle, socket/epoll/timer wiring, packet dispatch, event queue management, probe creation bridge.
- **Important symbols:** `n_acd_new/ref/unref`, `n_acd_dispatch`, `n_acd_pop_event`, `n_acd_send`, `n_acd_ensure_bpf_map_space`, `n_acd_has_bpf`.
- **Configuration:** Validates ifindex/transport/MAC; tries eBPF and falls back only on `-EPERM`.
- **Dependencies:** AF_PACKET ARP socket, epoll, recvmmsg batch receive, timer helper, probe module, BPF module.
- **Integration role:** Event-driven engine boundary exposed to callers via pollable fd + async event queue.
- **Risks:** Correct draining of events is caller-critical; edge-triggered integrations must handle `N_ACD_E_PREEMPTED`; network-down paths rely on caller policy.

## `sources/base-system/networkmanager/src/n-acd/src/n-acd.h`
- **Purpose:** Public API contract for library users.
- **Important symbols/config:** enums for errors/events/defend policy/transport, opaque types, `NAcdEvent` payload union, cleanup helpers.
- **Integration role:** Defines intended async workflow: configure context, create probes, dispatch, pop events, announce/defend.
- **Risks:** ABI-sensitive enums/struct fields; pointer-based sender payload lifetime tied to event ownership semantics.

## `sources/base-system/networkmanager/src/n-acd/src/test-api.c`
- **Purpose:** API surface smoke test (constants/types/functions visible and linkable).
- **Important checks:** References all exported symbols including inline cleanup helpers.
- **Integration role:** Guards accidental visibility/renaming regressions vs public header.
- **Risks:** Does not validate runtime behavior; only compile/link presence.

## `sources/base-system/networkmanager/src/n-acd/src/test-bpf.c`
- **Purpose:** Unit/integration tests for BPF map operations and filter correctness.
- **Important checks:** Header/opcode/MAC/address acceptance matrix, short/long packet behavior, map update timing relative to send/recv.
- **Dependencies:** `socketpair`, `SO_ATTACH_BPF`, internal BPF helper APIs, namespace setup helper.
- **Integration role:** Verifies optional eBPF path semantics match userspace expectations.
- **Risks:** Capability-dependent; returns skip code `77` on `-EPERM`.

## `sources/base-system/networkmanager/src/n-acd/src/test-loopback.c`
- **Purpose:** Validates loopback/echo suppression behavior (own packets should not cause conflict).
- **Important flow:** Creates context + probe, polls fd, dispatches until `N_ACD_EVENT_READY`.
- **Dependencies:** `test_setup`, loopback bring-up helper, real dispatch/event pipeline.
- **Integration role:** End-to-end sanity for self-filtering logic and timing path.
- **Risks:** Environment/kernel dependent timing; assumes namespace tooling works.

## `sources/base-system/networkmanager/src/n-acd/src/test-twice.c`
- **Purpose:** Intended parallel-conflict test on two ends of veth (same candidate IP).
- **Observed issue:** Uses API/struct fields not present in current header (`n_acd_start`, `n_acd_free`, config fields like `.ip`, `.timeout_msec`, `N_ACD_E_DONE`), suggesting stale or incompatible test.
- **Integration role:** Conceptually valuable (simultaneous probe arbitration), but likely not buildable as-is.
- **Risk:** Maintenance drift; this file can mislead research unless cross-checked with active build list (it is not listed in Meson tests).

## `sources/base-system/networkmanager/src/n-acd/src/test-unplug.c`
- **Purpose:** Intended device-down/unplug behavior test during probe lifecycle.
- **Observed issue:** Same stale API pattern as `test-twice.c` (`n_acd_start/free`, legacy config layout, `N_ACD_E_DONE`).
- **Integration role:** Conceptual coverage for `N_ACD_EVENT_DOWN`.
- **Risk:** Appears out-of-date and currently disabled in Meson (`test-unplug` commented out), indicating known non-active status.

## `sources/base-system/networkmanager/src/n-acd/src/test-unused.c`
- **Purpose:** Intended happy-path unused-IP probe test.
- **Observed issue:** Also uses legacy API style (`n_acd_start`, embedded IP in `NAcdConfig`, `N_ACD_E_DONE`), inconsistent with current public interface.
- **Integration role:** Historical behavior test, likely superseded by newer probe-config based tests.
- **Risk:** Stale source can confuse expected usage patterns.

## `sources/base-system/networkmanager/src/n-acd/src/test-veth.c`
- **Purpose:** Main active multi-probe stress/integration test over veth pair with mixed cases (unused, preconfigured, simultaneous probes).
- **Important symbols/flow:** `TEST_ACD_N_PROBES`, repeated `n_acd_probe` creation, event polling/dispatch loops, userdata state tagging.
- **Dependencies:** namespace/veth helpers, active API (`NAcdConfig` + `NAcdProbeConfig`), concurrent context dispatch.
- **Integration role:** Exercises probabilistic protocol outcomes and dynamic BPF map growth under load.
- **Risks:** Flaky potential from timing/probabilistic behavior; correctness relies on strict event draining discipline.

## `sources/base-system/networkmanager/src/n-acd/src/test.h`
- **Purpose:** Test harness utilities for isolated user/net/mount namespaces, veth/loopback setup, memlock tuning, and IP manipulation.
- **Important helpers:** `test_setup`, `test_veth_new`, `test_loopback_up`, `test_add_child_ip`, `test_del_child_ip`, `test_raise_memlock`.
- **Dependencies:** Linux namespace/mount/ioctl/system `ip` command tooling.
- **Integration role:** Provides privileged-environment abstraction so tests can run hermetically.
- **Risks:** Heavy reliance on `system()` and external `ip` binary; assert-on-failure style gives hard aborts rather than diagnostic-rich failures.

