# Research: sources/virtualization-containers/qemu/tests/unit/test-visitor-serialization.c

Source group: `group-036997-792174b66c8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tests/unit/test-util-filemonitor.c`
- **Purpose:** End-to-end unit test for `qemu/filemonitor` backends (create/modify/delete/rename/touch, file + directory watches, watch add/remove behavior).
- **Important symbols/config:**
  - `QFileMonitorTestOp` scripted operation sequence (`ADD_WATCH`, `EVENT`, FS ops, etc.).
  - `qemu_file_monitor_test_event_loop()` background loop (`main_loop_wait(true)`).
  - `qemu_file_monitor_test_expect()` with `swapnext` to tolerate specific event reordering.
  - Env toggles: `TRAVIS_ARCH` skip logic; `FILEMONITOR_DEBUG` verbose tracing.
- **Dependencies:** `qemu/main-loop.h`, `qemu/filemonitor.h`, GLib lists/timers, POSIX FS syscalls.
- **Integration role:** Validates async file event delivery semantics relied on by file-monitor users in QEMU core/util.
- **Risks:** Timing-sensitive (poll/wait up to 5s), platform-specific behavior (`__FreeBSD__` branch), cleanup/wait-loop fragility in slow CI.
- **Study notes:** Good reference for watch scope semantics (`watchdir` + optional `watchfile`) and expected event mapping for rename/delete across scoped/global watches.

## `sources/virtualization-containers/qemu/tests/unit/test-util-sockets.c`
- **Purpose:** Tests socket utility behavior: FD type detection, FD passing by monitor name/number, Linux abstract UNIX socket variants, and `inet_parse()` parsing.
- **Important symbols/config:**
  - Stubbed `monitor_get_fd()`/`monitor_cur()` to drive FD-name resolution paths.
  - `test_socket_unix_abstract_row()` matrix for `abstract` + `tight` combinations (`CONFIG_LINUX`).
  - `inet_parse_test_helper()` validates parsed fields + optional feature flags (`HAVE_TCP_*`, `HAVE_IPPROTO_MPTCP`).
- **Dependencies:** `qemu/sockets.h`, QAPI `SocketAddress` types, `socket-helpers.h`, monitor interfaces.
- **Integration role:** Protects CLI/QAPI socket address parsing and monitor FD plumbing used by networking/chardev paths.
- **Risks:** Coverage gated by OS/protocol support; some negative-path behavior depends on platform socket semantics.
- **Study notes:** Useful map of accepted `inet_parse` grammar, including implicit booleans (`numeric,ipv4,keep-alive`).

## `sources/virtualization-containers/qemu/tests/unit/test-uuid.c`
- **Purpose:** Validates UUID generation, parse/unparse, null/equality semantics, and hash behavior.
- **Important symbols/config:**
  - `uuid_test_data[]` table for valid/invalid string cases.
  - `uuid_is_valid()` checks RFC4122 v4/variant bits.
  - Tests: `/uuid/generate`, `/uuid/parse`, `/uuid/unparse(_strdup)`, `/uuid/hash`.
- **Dependencies:** `qemu/uuid.h`, GLib test/assert/random utilities.
- **Integration role:** Ensures stable UUID utility behavior used by multiple subsystems.
- **Risks:** Hash test assumes single-byte mutation changes hash (collision theoretically possible, low probability).
- **Study notes:** Parse accepts upper/mixed-case input; unparse expectation is canonical lowercase only for flagged cases.

## `sources/virtualization-containers/qemu/tests/unit/test-virtio-dmabuf.c`
- **Purpose:** Unit-tests shared virtio dma-buf resource registry APIs (UUID -> dmabuf FD or `vhost_dev*`).
- **Important symbols/config:**
  - `virtio_add_dmabuf`, `virtio_lookup_dmabuf`, `virtio_add_vhost_device`, `virtio_remove_resource`, `virtio_free_resources`.
  - Positive and negative cases: invalid fd/pointer, duplicate UUID insert, missing-resource remove.
- **Dependencies:** `hw/virtio/virtio-dmabuf.h`, UUID generation.
- **Integration role:** Guards correctness of lookup/add/remove semantics for virtio shared-resource bookkeeping.
- **Risks:** No concurrency/thread-safety coverage; uses synthetic FD integers rather than real dma-buf handles.
- **Study notes:** `virtio_remove_resource()` is unified for both resource kinds; duplicate UUID must not replace existing entry.

## `sources/virtualization-containers/qemu/tests/unit/test-visitor-serialization.c`
- **Purpose:** Generic serialization round-trip test harness for visitor implementations (QMP object visitors and string visitors).
- **Important symbols/config:**
  - Type abstractions: `PrimitiveType`, `PrimitiveList`, `SerializeOps`, capability flags.
  - Visitor adapters: `qmp_serialize/deserialize`, `string_serialize/deserialize`.
  - Coverage: primitives, primitive lists (32 items each), structs, nested structs, nested struct lists.
- **Dependencies:** QAPI-generated visit/test types (`test-qapi-visit.h`), QObject JSON, input/output/dealloc visitors.
- **Integration role:** Regression net for visitor contract consistency across serialization backends.
- **Risks:** One assertion appears weak: boolean primitive compare checks source vs source, not source vs copy (`test_primitives`).
- **Study notes:** Floating-point list checks compare formatted `%.6f` strings, intentionally avoiding fuzzy numeric epsilon logic.

## `sources/virtualization-containers/qemu/tests/unit/test-vmstate.c`
- **Purpose:** Comprehensive VMState wire-format and load/save behavior tests across primitive fields, versioning, conditional fields, pointer arrays, linked lists, trees, and temporary child state.
- **Important symbols/config:**
  - Core helpers: `save_vmstate`, `load_vmstate(_one)`, `compare_vmstate`, temp-file-backed `QEMUFile`.
  - Many `VMStateDescription` examples: versioned fields (`_V`), conditional (`_TEST`), pointer/null markers, `QTAILQ`, `QLIST`, `GTREE`, `VMSTATE_WITH_TMP`.
  - Explicit expected wire buffers (`wire_*`, dumps) as ABI contracts.
- **Dependencies:** migration VMState/QEMUFile internals, QIO file channel, module/QOM init, GLib containers.
- **Integration role:** Critical migration compatibility guard; doubles as executable documentation for advanced VMSTATE macros.
- **Risks:** Byte-level expectations are brittle by design; complex tests tightly coupled to serialization internals and marker conventions.
- **Study notes:** Strong examples of `pre_load`, `pre_save`, `post_load` hooks and transactional object reconstruction patterns.

## `sources/virtualization-containers/qemu/tests/unit/test-write-threshold.c`
- **Purpose:** Tests block write-threshold trigger behavior.
- **Important symbols/config:** `bdrv_write_threshold_set/check_write/get`, threshold set to `4 MiB`.
- **Dependencies:** `block/block_int.h`, `block/write-threshold.h`.
- **Integration role:** Minimal guard that threshold remains when not crossed and resets (to 0) once crossed.
- **Risks:** Only validates threshold state mutation, not downstream notifications/actions tied to triggering.
- **Study notes:** Boundary-crossing case uses `(threshold - 1024, len 2048)`.

## `sources/virtualization-containers/qemu/tests/unit/test-x86-topo.c`
- **Purpose:** Verifies APIC ID width/offset calculations and `cpu_idx -> apicid` mapping for x86 topology.
- **Important symbols/config:** `X86CPUTopoInfo`, `apicid_*_width/offset`, `x86_apicid_from_cpu_idx`.
- **Dependencies:** `hw/i386/topology.h`, GLib test framework.
- **Integration role:** Ensures CPU topology encoding used by x86 CPU/APIC/CPUID reporting remains correct.
- **Risks:** Finite scenario coverage; extreme topology bounds not exhaustively tested.
- **Study notes:** Includes “weird topology” bit-packing checks that make offset logic easy to reason about.

## `sources/virtualization-containers/qemu/tests/unit/test-xbzrle.c`
- **Purpose:** Unit tests for XBZRLE delta compression and small ULEB128 helpers.
- **Important symbols/config:**
  - `uleb128_encode_small`/`decode_small` round-trip and invalid decode case.
  - Encode/decode cases: zero diff, unchanged pages, single-byte delta, overflow, randomized ranges.
  - Page size constant `XBZRLE_PAGE_SIZE=4096`.
- **Dependencies:** `migration/xbzrle.h`, `qemu/cutils.h`, GLib random/test APIs.
- **Integration role:** Validates migration dirty-page compression correctness and failure handling.
- **Risks:** Randomized tests (`10000` iterations) can be harder to reproduce if failures appear.
- **Study notes:** Encoded length `0` is expected optimization for unchanged/zero-diff pages.

## `sources/virtualization-containers/qemu/tests/unit/test-xs-node.c`
- **Purpose:** Deep unit tests for XenStore node implementation (permissions, watches, COW behavior, transactions/conflicts, delete/resurrect, serialization/deserialization).
- **Important symbols/config:**
  - Includes implementation directly: `#include "hw/i386/kvm/xenstore_impl.c"` with `XS_NODE_UNIT_TEST`.
  - State comparison helpers: `compare_trees`, `compare_tx`, `check_serdes`.
  - Transaction scenarios: abort/succeed/fail (`EAGAIN` conflict), subtree delete/resurrection variants.
- **Dependencies:** Xenstore internals, GLib hash/list/tree/string/bytearray, module init.
- **Integration role:** Behavioral contract test for in-process XenStore engine used by Xen integration code.
- **Risks:** Tight coupling to private internals/refcount behavior; direct `.c` inclusion can break on refactors.
- **Study notes:** Good reference for watch firing path specificity and relative-path resolution under `/local/domain/<domid>`.

## `sources/virtualization-containers/qemu/tests/unit/test-yank.c`
- **Purpose:** Tests yank-registration lifecycle during `chardev-change` across yank-capable and non-capable backends, including failure rollback.
- **Important symbols/config:**
  - `CharChangeTestConfig` matrix (`old_yank`, `new_yank`, `fail`).
  - `is_yank_instance_registered()` via `qmp_query_yank`.
  - Async socket accept thread to satisfy socket chardev connect.
- **Dependencies:** chardev frontend/QMP APIs, yank QAPI commands/types, socket/QIO channel, module init, chardev opts registration.
- **Integration role:** Guards runtime reconfiguration correctness for yank-capable chardev backends.
- **Risks:** Network-thread timing sensitivity (mitigated via join/wait_connected); IPv4 support gate skips all tests otherwise.
- **Study notes:** Failure-path checks ensure `qmp_chardev_change()` leaves old frontend/chardev and yank state unchanged.

