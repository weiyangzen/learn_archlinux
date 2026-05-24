# Research: sources/virtualization-containers/qemu/tests/unit/test-qdev-global-props.c

Source group: `group-036995-ce00e3e18674`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-io-channel-file.c`
- **Purpose:** Unit-tests `QIOChannelFile`/FD-backed channels for read-write paths, permission mode behavior, positional I/O helpers, EOF semantics, and pipe behavior.
- **Important symbols/config:** `TEST_FILE`, `TEST_MASK`, platform mask handling (`_WIN32` vs POSIX), `CONFIG_PREADV` gates `pread*/pwrite*` tests.
- **Dependencies:** `io/channel-file.h`, `io/channel-util.h`, `io-channel-helpers.h`, GLib test framework, QOM object lifecycle.
- **Integration role:** Validates core `io/channel-*` abstractions used by higher-level transports.
- **Risks:** Platform-dependent permission/stat behavior, static temp filename reuse, conditional coverage gaps when `CONFIG_PREADV` is off.
- **Study notes:** Compare strict vs EOF-tolerant APIs (`preadv_all` vs `preadv_all_eof`) and finalize/close behavior coverage.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-io-channel-null.c`
- **Purpose:** Verifies null channel semantics (`write` sinks data, `read` returns EOF) and watch/close/error behavior.
- **Important symbols/config:** `QIOChannelNull`, `qio_channel_add_watch`, `G_IO_IN`/`G_IO_OUT`.
- **Dependencies:** `io/channel-null.h`, GLib main context iteration, QAPI error handling.
- **Integration role:** Confirms baseline channel contract for a no-op backend.
- **Risks:** Event-loop timing assumptions (single `g_main_context_iteration` expected to dispatch watch).
- **Study notes:** Good minimal reference for channel close/error expectations.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-io-channel-socket.c`
- **Purpose:** Tests socket channels across IPv4/IPv6/UNIX, sync+async setup, finalize-vs-close cleanup, FD passing, and fd-to-channel typing.
- **Important symbols/config:** `test_io_channel_setup_sync/async`, `QIO_CHANNEL_FEATURE_FD_PASS`, `QIO_CHANNEL_FEATURE_SHUTDOWN`, `_WIN32` guards.
- **Dependencies:** `io/channel-socket.h`, `io-channel-helpers.h`, `socket-helpers.h`, main loop/task callbacks.
- **Integration role:** Main transport-level validation for network/unix-socket channel behavior.
- **Risks:** Host protocol availability differences, async main-loop sensitivity, UNIX socket path lifecycle race/flakiness.
- **Study notes:** Focus on cleanup assertions (path exists/non-exists) and FD-pass integrity checks.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-io-channel-tls.c`
- **Purpose:** End-to-end TLS channel test over socketpair with generated certs, authz wildcard ACL, handshake callbacks, then channel I/O validation.
- **Important symbols/config:** `QIOChannelTLSTestData`, `test_tls_creds_create()`, `qio_channel_tls_handshake()`, `GNUTLS_FORCE_FIPS_MODE=2`.
- **Dependencies:** TLS creds/x509 helpers, `io/channel-tls.h`, `authz/list.h`, crypto init, QOM.
- **Integration role:** Verifies TLS handshake + credential/authz integration with generic channel I/O paths.
- **Risks:** Test relies on cert file/link setup in temp dirs and nonblocking handshake event-loop progress.
- **Study notes:** Entry point for TLS credential policy behavior; pairs well with `test-crypto-tlscreds`.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-io-task.c`
- **Purpose:** Validates `QIOTask` lifecycle (complete/cancel/error), cleanup hooks, and thread worker/callback execution context.
- **Important symbols/config:** `qio_task_new`, `qio_task_complete`, `qio_task_run_in_thread`, custom `TYPE_DUMMY`.
- **Dependencies:** `io/task.h`, QOM types, GLib thread/main loop.
- **Integration role:** Guards async task machinery used by async channel/socket/TLS operations.
- **Risks:** Concurrency checks assume correct main-loop thread ownership.
- **Study notes:** Useful for understanding callback error propagation and task cancellation semantics.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-iov.c`
- **Purpose:** Stress-tests iovec helpers: buffer copy, send/recv with offsets/partials, discard front/back, and undoable discard operations.
- **Important symbols/config:** `iov_from_buf`, `iov_to_buf`, `iov_send/recv`, `iov_discard_*`, `IOVDiscardUndo`.
- **Dependencies:** `qemu/iov.h`, sockets (`socketpair`, nonblocking), random GLib test helpers.
- **Integration role:** Ensures correctness of scatter-gather primitives used by I/O subsystems.
- **Risks:** Randomized coverage and fork/socket timing can obscure deterministic reproduction.
- **Study notes:** Strong edge-case corpus for offset/length math and mutability of `iov_base` pointers.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-keyval.c`
- **Purpose:** Exhaustive parser + visitor tests for `key=value` syntax, dotted nesting/list indexes, help handling, typing, and merge semantics.
- **Important symbols/config:** `keyval_parse`, `keyval_merge`, `qobject_input_visitor_new_keyval`, many boundary literals.
- **Dependencies:** `qemu/keyval.h`, QObject types (`QDict`, `QList`), QAPI visitors/types.
- **Integration role:** Validates CLI/QAPI-style keyval translation path used across config surfaces.
- **Risks:** Behavior intentionally diverges from `qemu_opts_parse` in places; easy to regress compatibility assumptions.
- **Study notes:** Read alongside `test-qemu-opts.c` to understand deliberate parser differences.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-logging.c`
- **Purpose:** Tests disassembly/log range parsing, logfile path templates, and RCU-safe logfile handle switching/closing.
- **Important symbols/config:** `qemu_set_dfilter_ranges`, `qemu_set_log_filename[_flags]`, `qemu_log_trylock`, `drain_call_rcu`.
- **Dependencies:** `qemu/log.h`, `qemu/rcu.h`, GLib filesystem utilities.
- **Integration role:** Protects runtime logging control and concurrency-safe log backend updates.
- **Risks:** Filesystem temp dir cleanup assumptions; path-template constraints (`%d`) are strict.
- **Study notes:** Good reference for RCU-based file handle lifetime guarantees.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-mul64.c`
- **Purpose:** Verifies 64x64→128 multiply helpers for unsigned and signed variants.
- **Important symbols/config:** `mulu64`, `muls64`, fixed test vectors with expected hi/lo words.
- **Dependencies:** `qemu/host-utils.h`.
- **Integration role:** Arithmetic primitive correctness for emulation math paths.
- **Risks:** Limited vector set; does not fuzz broad input space.
- **Study notes:** Minimal, deterministic sanity suite for low-level helpers.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-nested-aio-poll.c`
- **Purpose:** Ensures nested `aio_poll()` does not re-enter poll handlers and recurse infinitely.
- **Important symbols/config:** `io_poll_ready`, `nested` guard flag, requires `fdmon_poll_ops`.
- **Dependencies:** `qemu/aio.h`, `util/aio-posix.h`, event notifiers.
- **Integration role:** Concurrency safety regression test for AIO polling backend.
- **Risks:** Test is backend-specific and skipped when non-poll fd monitor is active.
- **Study notes:** Clear reproduction of re-entrancy hazard and expected suppression behavior.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-opts-visitor.c`
- **Purpose:** Tests `OptsVisitor` conversion from `QemuOpts` to generated QAPI structures, including ranges, boundaries, and unvisited-field errors.
- **Important symbols/config:** `opts_visitor_new`, `visit_type_UserDefOptions`, `OPTS_VISITOR_RANGE_MAX == 65536`.
- **Dependencies:** `qemu/option.h`, `qapi/opts-visitor.h`, generated test QAPI types.
- **Integration role:** Validates typed option ingestion path used by command/config parsing.
- **Risks:** Subtle range overflow/underflow and “unvisited tail” semantics can regress silently.
- **Study notes:** Valuable for understanding list/range expansion behavior and strict visit checks.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qapi-util.c`
- **Purpose:** Unit-tests small QAPI utility parsers (`qapi_enum_parse`, `parse_qapi_name`).
- **Important symbols/config:** `QType_lookup`, `QType_str`, strict vs non-strict name parsing.
- **Dependencies:** `qapi/error.h` plus generated enum metadata.
- **Integration role:** Guards foundational validation helpers used by QAPI layers.
- **Risks:** Small surface but high fan-out; name rule regressions impact schema handling.
- **Study notes:** Quick entry for QAPI identifier grammar expectations.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qdev-global-props.c`
- **Purpose:** Tests global property application on device classes (static/dynamic/subclass) and diagnostics for invalid/unused globals.
- **Important symbols/config:** `GlobalProperty`, `qdev_prop_register_global`, `qdev_prop_check_globals`, fake `"machine/unattached"` setup.
- **Dependencies:** qdev property framework, QOM type registration, visitor accessors for dynamic props.
- **Integration role:** Ensures machine-wide property overrides apply predictably and emit expected warnings.
- **Risks:** Global state pollution mitigated with subprocess tests; ordering-sensitive behavior.
- **Study notes:** Key file for precedence/order rules between base and subclass globals.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qdev.c`
- **Purpose:** Validates property parsing/storage and cleanup for device string and array properties.
- **Important symbols/config:** `DEFINE_PROP_ARRAY`, `object_set_props`, fake machine container init.
- **Dependencies:** qdev properties, QOM lifecycle.
- **Integration role:** Regression test for property memory management on object teardown.
- **Risks:** Relies on realize/unparent/unref sequence to exercise cleanup path.
- **Study notes:** Minimal reference for property array semantics.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qdist.c`
- **Purpose:** Tests histogram distribution utility: binning (expand/shrink), rendering options, edge cases (empty/singleton), and stats consistency.
- **Important symbols/config:** `qdist_add`, `qdist_bin__internal`, `qdist_pr[_plain]`, `QDIST_PR_*` flags.
- **Dependencies:** `qemu/qdist.h`, math/isnan, UTF block glyph rendering.
- **Integration role:** Protects telemetry/stat visual helpers used in profiling outputs.
- **Risks:** Floating-point boundaries and label-format option combinations are fragile.
- **Study notes:** Good map of expected printable output under each formatting flag.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qemu-opts.c`
- **Purpose:** Broad test suite for `QemuOpts`: find/create/get/set/unset/reset, parser behavior, typing (bool/number/size), help detection, append/merge, and QDict conversion.
- **Important symbols/config:** multiple `QemuOptsList` fixtures (`implied_opt_name`, `merge_lists`), `qemu_opts_to_qdict_filtered`.
- **Dependencies:** option core (`qemu/option*.h`), config-file registration, QObject dict/string.
- **Integration role:** Core config-option regression coverage across legacy option APIs.
- **Risks:** Semantics intentionally differ from `keyval_parse` in edge cases; duplicate-key/id handling is subtle.
- **Study notes:** Pair with `test-keyval.c` to track legacy vs newer parsing contracts.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qga.c`
- **Purpose:** Integration-style tests for QEMU Guest Agent QMP commands via spawned `qemu-ga` process over UNIX socket.
- **Important symbols/config:** fixture spawn/connect/teardown, `guest-sync(-delimited)`, file ops, exec/exec-status, RPC allow/block lists, config dump parsing.
- **Dependencies:** `libqtest` QMP helpers, GLib process APIs, host environment features (`/sys`, shell tools, OS-specific branches).
- **Integration role:** End-to-end protocol/command sanity for qga behavior and wire compatibility.
- **Risks:** High environmental sensitivity (host commands, filesystem, timing, platform differences), potential flakiness due to process/socket startup.
- **Study notes:** Best starting point for qga command contract expectations and error-class assertions.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qgraph.c`
- **Purpose:** Exercises libqos graph model operations (machines/drivers/interfaces/tests, edges, traversal/path discovery, cycle handling).
- **Important symbols/config:** `qos_node_contains/produces/consumes`, `qos_add_test`, `qos_graph_foreach_test_path`.
- **Dependencies:** `libqos/qgraph.h` and internal graph APIs.
- **Integration role:** Validates test-infrastructure graph composition used for qos test discovery/orchestration.
- **Risks:** Heavy reliance on global graph state and path-count expectations.
- **Study notes:** Useful conceptual map for how libqos composes machine→device→interface→test paths.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qht.c`
- **Purpose:** Validates `qht` hash table operations: insert/duplicate detection, lookup variants, remove/reset/resize, iteration and iterator-based removal.
- **Important symbols/config:** `QHT_MODE_AUTO_RESIZE`, `qht_statistics_init`, `qht_iter_remove`.
- **Dependencies:** `qemu/qht.h`, RCU read-side API, `qdist` for chain stats.
- **Integration role:** Regression coverage for a core concurrent hash primitive.
- **Risks:** Global static table/state in test; mode differences can hide edge-path bugs.
- **Study notes:** Pay attention to deletion of last bucket element and iterator removal semantics.

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qmp-cmds.c`
- **Purpose:** Tests generated QMP command dispatch/marshalling, error responses, OOB command path, compat-policy handling for deprecated inputs/outputs, and type deallocation.
- **Important symbols/config:** `qmp_dispatch`, `compat_policy`, generated `test_qmp_init_marshal`, stub `qmp_*` command handlers.
- **Dependencies:** QObject/QDict/QNum, QAPI visitors/types, generated command glue.
- **Integration role:** Verifies command plumbing between JSON requests and generated C handlers.
- **Risks:** Depends on generated schema artifacts; deprecation policy behavior can change compatibility expectations.
- **Study notes:** Good file for understanding how QMP request validation errors are surfaced (`GenericError` vs `CommandNotFound`).

### FILE: `sources/virtualization-containers/qemu/tests/unit/test-qmp-event.c`
- **Purpose:** Tests QAPI event emission payloads, timestamp structure, and compat-policy-based hiding of deprecated events/fields.
- **Important symbols/config:** `test_qapi_event_emit`, `qapi_event_send_*`, `compat_policy.deprecated_output`.
- **Dependencies:** QMP event core (`qapi/qmp-event.h`), generated test event emitters.
- **Integration role:** Ensures emitted event wire format matches schema and policy.
- **Risks:** Global `expected_event` state; timestamp checks must tolerate runtime variance.
- **Study notes:** Clear reference for event payload equality strategy: strip timestamp, compare remaining dict exactly.

