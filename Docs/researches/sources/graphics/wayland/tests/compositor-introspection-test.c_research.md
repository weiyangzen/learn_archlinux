# Research: sources/graphics/wayland/tests/compositor-introspection-test.c

Source group: `group-022263-04cd3c69bf35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland/tests/array-test.c`
- Purpose/role: Validates `wl_array` lifecycle and semantics (`init`, `add`, `copy`, iteration, release) as a low-level container correctness suite.
- Key symbols/config: `wl_array_init`, `wl_array_add`, `wl_array_copy`, `wl_array_for_each`, `wl_array_release`, `WL_ARRAY_POISON_PTR`; `TEST(...)` cases encode behavior contracts.
- Dependencies: `wayland-util.h`, `wayland-private.h`, `test-runner.h`, `assert`.
- Risks/study notes: Heavy reliance on `assert` means behavior is only checked in test builds; good reference for expected deep-copy behavior and post-release poison semantics.

## `sources/graphics/wayland/tests/client-test.c`
- Purpose/role: Tests `wl_client` destruction ordering, listener APIs, late-destroy hooks, resource-destroy interactions, and link removal from display client list.
- Key symbols/config: `wl_client_add_destroy_listener`, `wl_client_add_destroy_late_listener`, `wl_resource_add_destroy_listener`, `wl_client_set_user_data(..., destroy_cb)`, `wl_client_get_link`.
- Dependencies: Wayland server internals (`wayland-private.h`, `wayland-server.h`), Unix sockets (`socketpair`), test harness.
- Risks/study notes: Asserts strict callback ordering guarantees; useful for understanding safe teardown ordering and single-emission expectations.

## `sources/graphics/wayland/tests/compositor-introspection-test.c`
- Purpose/role: Verifies compositor introspection APIs for client creation/resource creation visibility from server side.
- Key symbols/config: `wl_display_add_client_created_listener`, `wl_display_get_client_list`, `wl_client_add_resource_created_listener`; requires `XDG_RUNTIME_DIR`.
- Dependencies: `wayland-client.h`, `wayland-server.h`, event loop dispatch.
- Risks/study notes: Environment-sensitive (`XDG_RUNTIME_DIR`), timing/event-loop driven; documents expected one-client list behavior after connect.

## `sources/graphics/wayland/tests/connection-test.c`
- Purpose/role: Broad protocol transport/serialization test suite for `wl_connection`, `wl_closure`, marshal/demarshal, nullable args, fd passing, overflow/error paths, leak regressions.
- Key symbols/config: `wl_connection_*`, `wl_closure_vmarshal/send/invoke`, `wl_argument_from_va_list`, `wl_map`, message signatures (`"i"`, `"s"`, `"?s"`, `"h"`...), buffer size controls.
- Dependencies: Wayland private APIs, sockets/poll/filesystem (`mkstemp`), `test-compositor`.
- Risks/study notes: Security-relevant coverage (size overflow, bogus message size, nullability checks); many regression-style tests tied to historical crash fixes.

## `sources/graphics/wayland/tests/cpp-compile-test.cpp`
- Purpose/role: Compile-only smoke test ensuring server protocol headers are C++-compatible.
- Key symbols/config: Includes `wayland-server-protocol.h`, trivial `main`.
- Dependencies: C++ toolchain enabled in Meson.
- Risks/study notes: No runtime behavior; purely ABI/header compatibility gate.

## `sources/graphics/wayland/tests/display-test.c`
- Purpose/role: Large integration suite for display/client/global/error/threading/queue/global-removal semantics.
- Key symbols/config: `wl_display_*`, `wl_global_*`, `wl_resource_post_error/no_memory`, protocol errors (`EPROTO`), global filters, `wl_fixes` ack-global-remove flow, threading read/prepare/cancel APIs.
- Dependencies: Wayland client/server/private, pthread/poll/mmap, generated test protocols (`tests-*.h/c`), `test-compositor`.
- Risks/study notes: Concurrency-heavy and timing-sensitive; key source for expected error propagation ordering, queue behavior, and global withdrawal lifecycle.

## `sources/graphics/wayland/tests/enum-validator-test.c`
- Purpose/role: Validates generated enum validator helpers from scanner output, including version-gated values and bitfield flags.
- Key symbols/config: `intf_A_foo_is_valid`, `intf_A_bar_is_valid`, constants from `data/small-server-core.h`.
- Dependencies: Scanner-generated protocol headers.
- Risks/study notes: Tight coupling to generated code schema; good check for backward-compat enum/version rules.

## `sources/graphics/wayland/tests/event-loop-test.c`
- Purpose/role: Verifies event loop FD/signal/timer behavior, ordering, cancellation, mutable callbacks, and destroy-listener notification.
- Key symbols/config: `wl_event_loop_add_fd/signal/timer`, `wl_event_source_timer_update/remove/check`, `wl_event_loop_dispatch`, `wl_event_loop_add_destroy_listener`.
- Dependencies: `wayland-server.h`, low-level Unix primitives (`pipe`, `kill`, `usleep`, `gettimeofday`).
- Risks/study notes: Timing-dependent tests can be flaky under load; includes documented FreeBSD/Linux differences and regression-specific scenarios.

## `sources/graphics/wayland/tests/exec-fd-leak-checker.c`
- Purpose/role: Tiny helper binary that exits success only when current open-fd count equals expected argument.
- Key symbols/config: `parse_count`, `count_open_fds()`, strict CLI usage `N`.
- Dependencies: `test-runner.h` helper API.
- Risks/study notes: Used by exec-based leak tests; argument parsing is defensive and rejects out-of-range/invalid input.

## `sources/graphics/wayland/tests/fixed-test.c`
- Purpose/role: Checks correctness of fixed-point conversion helpers (`wl_fixed_t` <-> int/double).
- Key symbols/config: `wl_fixed_from_double/to_double`, `wl_fixed_from_int/to_int`, edge values and negatives.
- Dependencies: `wayland-private.h`, `test-runner.h`.
- Risks/study notes: Equality checks on doubles rely on exact representability for tested values; documents expected scaling by 256.

## `sources/graphics/wayland/tests/headers-protocol-core-test.c`
- Purpose/role: Compile-time include contract test for `*-protocol-core.h` headers.
- Key symbols/config: Preprocessor checks for `WAYLAND_CLIENT_CORE_H`, `WAYLAND_SERVER_CORE_H`, and absence of non-core macros.
- Dependencies: Public header structure.
- Risks/study notes: Breaks on include layering regressions; no runtime path.

## `sources/graphics/wayland/tests/headers-protocol-test.c`
- Purpose/role: Compile-time test that full protocol headers include full client/server headers.
- Key symbols/config: `WAYLAND_CLIENT_H`, `WAYLAND_SERVER_H` macro presence checks.
- Dependencies: Header include graph.
- Risks/study notes: Guards public API include expectations.

## `sources/graphics/wayland/tests/headers-test.c`
- Purpose/role: Verifies separation between core headers and full protocol headers.
- Key symbols/config: Checks `WL_DISPLAY_SYNC`/`WL_DISPLAY_ERROR` absent from core includes and present after full includes.
- Dependencies: Client/server core and full headers.
- Risks/study notes: Protects against accidental symbol leakage across header tiers.

## `sources/graphics/wayland/tests/interface-test.c`
- Purpose/role: Tests semantic equality helper for interfaces, independent of pointer identity.
- Key symbols/config: `wl_interface_equal`, comparison against copied and fake interface structs.
- Dependencies: `wayland-client.h`, `wayland-private.h`.
- Risks/study notes: Clarifies equality is structural/name-based for intended fields, not address-based.

## `sources/graphics/wayland/tests/list-test.c`
- Purpose/role: Unit tests for intrusive doubly-linked list utilities.
- Key symbols/config: `wl_list_init/insert/remove/length/insert_list`, `wl_list_for_each` and reverse iteration.
- Dependencies: `wayland-private.h`.
- Risks/study notes: Validates iterator expectations and list splice behavior used broadly in internals.

## `sources/graphics/wayland/tests/map-test.c`
- Purpose/role: Tests object map insertion/removal/lookup semantics for client/server ID spaces and flags.
- Key symbols/config: `wl_map_init`, `wl_map_insert_new/at/remove`, `wl_map_lookup`, `wl_map_lookup_flags`, `WL_SERVER_ID_START`.
- Dependencies: `wayland-private.h`.
- Risks/study notes: Encodes hole-reuse behavior and ID-side differences; useful when debugging object-id allocation bugs.

## `sources/graphics/wayland/tests/meson.build`
- Purpose/role: Defines the test build graph, generated protocol artifacts, helper libraries, and test executable matrix.
- Key symbols/config: `test_runner` static lib, `custom_target` scanner outputs, `tests` dictionary with per-test `extra_sources`/`runtime_deps`, env vars `TEST_SRC_DIR`/`TEST_BUILD_DIR`.
- Dependencies: Meson options (`libraries`, `scanner`), scanner binary, `threads`, epoll/ffi/wayland deps.
- Risks/study notes: Misconfigured generated headers/sources will cascade across many tests; this file is the authoritative map of test composition.

## `sources/graphics/wayland/tests/message-test.c`
- Purpose/role: Validates message metadata helpers for versioning and array-argument counting.
- Key symbols/config: `wl_message_get_since`, `wl_message_count_arrays`, hand-crafted signatures with nullable/version prefixes.
- Dependencies: public interfaces (`wl_pointer_interface`, `wl_surface_interface`, etc.), `wayland-private.h`.
- Risks/study notes: Good reference for signature grammar handling (`?`, leading version digits, array counting logic).

## `sources/graphics/wayland/tests/newsignal-test.c`
- Purpose/role: Tests private signal implementation (`wl_priv_signal`) including add/get/emit and mutation during emission.
- Key symbols/config: `wl_priv_signal_init/add/get/emit`, listener removal/re-add behavior, timeout guards.
- Dependencies: `wayland-server-private.h`, test harness.
- Risks/study notes: Mutation-in-callback cases are subtle and regression-prone; tests document expected non-infinite-loop semantics.

## `sources/graphics/wayland/tests/os-wrappers-test.c`
- Purpose/role: Exercises OS wrapper fallbacks for CLOEXEC-safe socket/fcntl/recvmsg/epoll APIs and fd leak safety across exec.
- Key symbols/config: override function pointers `wl_socket/wl_fcntl/wl_recvmsg/wl_epoll_create1`, fallback forcing via `fall_back`, wrapper call counters.
- Dependencies: `wayland-os.h`, `wayland-private.h`, connection marshal/demarshal for fd transfer.
- Risks/study notes: Platform variability (`HAVE_BROKEN_MSG_CMSG_CLOEXEC`, `EPOLL_CLOEXEC`) means assertions intentionally allow unforced fallback.

## `sources/graphics/wayland/tests/protocol-logger-test.c`
- Purpose/role: Verifies protocol logger receives expected request/event sequence and metadata.
- Key symbols/config: `wl_display_add_protocol_logger`, `wl_protocol_logger_message` fields (`resource`, opcode, name, args_count).
- Dependencies: client/server APIs, event-loop dispatch; requires `XDG_RUNTIME_DIR`.
- Risks/study notes: Event-order sensitive (`sync`, `done`, `delete_id`); strong introspection reference for logger consumers.

## `sources/graphics/wayland/tests/proxy-test.c`
- Purpose/role: Tests proxy tagging API and display association on client proxies.
- Key symbols/config: `wl_proxy_set_tag/get_tag`, `wl_proxy_get_display`, callbacks from `wl_display_sync`, server-side protocol logger for request counting.
- Dependencies: Wayland client/server and protocol logger.
- Risks/study notes: Uses pointer identity of tag storage (`&tag_a` vs `&tag_b`) to guarantee per-proxy tag distinction.

## `sources/graphics/wayland/tests/queue-test.c`
- Purpose/role: Comprehensive client event-queue behavior suite: queue isolation, wrapper safety, race illustration, queue destruction diagnostics, queue naming, timeout dispatch.
- Key symbols/config: `wl_display_create_queue(_with_name)`, `wl_proxy_set_queue`, `wl_proxy_create_wrapper`, `wl_display_roundtrip_queue`, `wl_display_dispatch_timeout`, log checks via `client_log_fd`.
- Dependencies: client/server APIs, `test-compositor`, mmap/file log helpers, timespec util.
- Risks/study notes: Several tests intentionally abort to validate diagnostics; key file for multithreaded queue correctness patterns and anti-patterns.

## `sources/graphics/wayland/tests/resources-test.c`
- Purpose/role: Tests `wl_resource` lifecycle, getters/setters, destruction callbacks/listeners, same-id replacement, iteration safety during teardown.
- Key symbols/config: `wl_resource_create/destroy`, `wl_resource_set_implementation/set_destructor`, `wl_client_get_object`, `wl_client_for_each_resource`.
- Dependencies: server API, socketpair-based dummy clients.
- Risks/study notes: Includes subtle safety case where destroy listeners mutate links or inspect resource iteration state.

## `sources/graphics/wayland/tests/sanity-test.c`
- Purpose/role: Harness sanity tests for pass/fail mechanics, crash/timeout behavior, fd leak detection, and client logging expectations.
- Key symbols/config: `TEST` vs `FAIL_TEST`, `test_set_timeout`, `exec_fd_leak_check`, `DISABLE_LEAK_CHECKS`, `client_log_fd`.
- Dependencies: `test-runner`, `test-compositor`, environment variables (`WAYLAND_SOCKET`, `XDG_RUNTIME_DIR`).
- Risks/study notes: Many tests intentionally fail; useful baseline for validating harness behavior itself.

## `sources/graphics/wayland/tests/scanner-test-gen.sh`
- Purpose/role: Regenerates golden scanner outputs under `tests/data` for multiple scanner modes.
- Key symbols/config: `generate()` wrapper, modes (`code`, `client-header`, `server-header`, `enum-header`, `public-code`, `private-code`, `-c` core mode), sed normalization.
- Dependencies: `$WAYLAND_SCANNER`, `$SED`, `$TEST_DATA_DIR`.
- Risks/study notes: Mutates golden files in-place; should be run intentionally when scanner output changes are expected.

## `sources/graphics/wayland/tests/scanner-test.sh`
- Purpose/role: Runtime scanner regression script comparing generated output with goldens and verifying error line reporting.
- Key symbols/config: `generate_and_compare`, `verify_error`, output dir setup, return-code aggregation.
- Dependencies: scanner executable, `sed`, `diff`, `grep`, env vars for data/output paths.
- Risks/study notes: CI-sensitive to formatting/version stamps (handled by sed normalization); checks both success outputs and failure diagnostics.

## `sources/graphics/wayland/tests/signal-test.c`
- Purpose/role: Public `wl_signal` API tests including mutable emission behavior.
- Key symbols/config: `wl_signal_init/add/get/emit`, `wl_signal_emit_mutable`, listener removal during emit.
- Dependencies: `wayland-server.h`, test harness.
- Risks/study notes: Demonstrates intended safe pattern for listener list mutation during dispatch.

## `sources/graphics/wayland/tests/socket-test.c`
- Purpose/role: Tests socket path limits, duplicate socket behavior, auto socket naming/exhaustion, and absolute-path connect workflow.
- Key symbols/config: `wl_display_connect`, `wl_display_add_socket(_auto/_fd)`, `ENAMETOOLONG`, `sockaddr_un.sun_path` capacity assumptions.
- Dependencies: client/server APIs, `wayland-os.h`, fork/wait, `XDG_RUNTIME_DIR`.
- Risks/study notes: Path-length and filesystem-state dependent; validates preservation of pre-existing sockets on add failures.

## `sources/graphics/wayland/tests/test-compositor.c`
- Purpose/role: Core test infrastructure implementing mini compositor + forked client harness + synchronization protocol (`test` interface).
- Key symbols/config: `display_create/run/resume/destroy`, `client_create*`, `stop_display`, `noop_request`, client log capture, `test_compositor_interface`.
- Dependencies: Wayland client/server APIs, process control (`fork`, `waitpid`), fd leak helpers.
- Risks/study notes: Central integration layer; correctness of many tests depends on this lifecycle, especially stop/resume and client termination accounting.

## `sources/graphics/wayland/tests/test-compositor.h`
- Purpose/role: Public API/struct contracts for the test compositor harness.
- Key symbols/config: `struct display`, `struct client`, `struct client_info`, creation macros (`client_create`, `client_create_noarg`), resume/run APIs.
- Dependencies: Wayland client/server headers and generated `test_compositor` protocol types.
- Risks/study notes: Header defines ownership/lifecycle expectations used across most integration tests.

## `sources/graphics/wayland/tests/test-helpers.c`
- Purpose/role: Cross-platform helper implementations: open-fd counting, exec leak check, timeout-safe sleep wrappers, coredump suppression.
- Key symbols/config: OS-specific `count_open_fds` branches (FreeBSD/OpenBSD/others), `exec_fd_leak_check`, `test_usleep/test_sleep`, `test_disable_coredumps`.
- Dependencies: platform syscalls/APIs (`sysctl`, `/dev/fd`, `nanosleep`, `prctl`).
- Risks/study notes: Portability-critical utility layer; fd counting semantics differ by OS implementation.

## `sources/graphics/wayland/tests/test-runner.c`
- Purpose/role: Test harness executable: discovers `test_section`, runs tests (forked batch or single), timeout/fd-leak enforcement, pass/fail reporting.
- Key symbols/config: `TEST` registry boundaries (`__start_test_section`/`__stop_test_section`), `run_test`, `test_set_timeout`, `check_fd_leaks`, debugger detection toggling checks.
- Dependencies: `test-runner.h`, process/signal APIs, environment setup (`XDG_RUNTIME_DIR` temp dir).
- Risks/study notes: Harness behavior (must-fail inversion, colorized output, alarm handling) directly affects interpretation of all test results.

## `sources/graphics/wayland/tests/test-runner.h`
- Purpose/role: Shared test API and registration macros.
- Key symbols/config: `struct test`, `TEST`/`FAIL_TEST` macros (section placement), utility declarations (`count_open_fds`, timeout/sleep, leak checks), `DISABLE_LEAK_CHECKS`.
- Dependencies: Assert-on-debug contract (`#ifdef NDEBUG` hard error), toolchain support for section attributes.
- Risks/study notes: Macro/section mechanics are foundational; breaking this header breaks test discovery and expected pass/fail semantics.

