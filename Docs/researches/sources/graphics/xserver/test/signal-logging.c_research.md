# Research: sources/graphics/xserver/test/signal-logging.c

Source group: `group-022521-245a85b72823`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/test/.gitignore`
- Purpose: Ignores generated test artifacts and local run outputs in this test subtree.
- Important symbols/configuration: Patterns include `tests`, `os`, `sdksyms.c`, `piglit-results`, `simple-xinit`, `*.log`, `*.trs`.
- Dependencies: None (VCS hygiene only).
- Integration role: Keeps build/test noise out of source control for automake/meson and piglit-style runs.
- Risks: Broad names like `tests`/`os` could hide accidentally created source files if placed here.
- Study notes: Useful to infer expected generated binaries and output directories.

### `sources/graphics/xserver/test/README`
- Purpose: Documents architecture and usage of the X server unit test suite.
- Important symbols/configuration: `make check`; test execution order comes from `TESTS` in `test/Makefile.am`.
- Dependencies: Tests link against the same static libs as `Xorg`, avoiding full server/client runtime where possible.
- Integration role: Defines contributor workflow and scope limits (only functions not requiring heavy server state unless mocked).
- Risks: Doc emphasizes automake flow; meson behavior may diverge unless kept in sync.
- Study notes: Key design principle is “in-process internal API verification.”

### `sources/graphics/xserver/test/fixes.c`
- Purpose: Verifies pointer barrier behavior in XFixes internals (direction, crossing logic, clamp semantics).
- Important symbols/configuration: `barrier_get_direction`, `barrier_is_blocking_direction`, `barrier_is_blocking`, `barrier_clamp_to_barrier`, `Barrier*` flags.
- Dependencies: `xfixesint.h`, `xfixeswire.h`, X server barrier internals.
- Integration role: Exported via `fixes_test()` test list, then run by `tests.c` when `XORG_TESTS` is enabled.
- Risks: Uses exact comparisons on some floating results (`distance == 1`); edge-case logic is geometry-sensitive and brittle to implementation changes.
- Study notes: Good reference for expected one-way barrier and ray-barrier semantics.

### `sources/graphics/xserver/test/hashtabletest.c`
- Purpose: Tests hashtable insert/find/remove behavior for resource IDs and generic fixed-size keys.
- Important symbols/configuration: `ht_create`, `ht_add`, `ht_find`, `ht_remove`, `ht_destroy`, `ht_resourceid_hash/compare`, `ht_generic_hash/compare`.
- Dependencies: `hashtable.h`, `resource.h`, optional build gate `RES_TESTS`.
- Integration role: Added by `hashtabletest_test()` and only compiled/run when resource tests are enabled.
- Risks: Minimal negative testing for collision/pathological distributions; mostly functional happy-path.
- Study notes: `test2` validates key-only tables (`valueSize=0`), `test3` validates custom generic hash setup.

### `sources/graphics/xserver/test/input.c`
- Purpose: Large regression suite for DIX/input internals: valuators, event conversion, grabs, masks, properties, queueing, fixed-point conversion, and utility macros.
- Important symbols/configuration: `InitValuatorClassDeviceStruct`, `SetScrollValuator`, `EventToCore`, `EventToXI`, `GrabMatchesSecond`, `valuator_mask_*`, `XIRegisterPropertyHandler`, `Touch/queue` helpers, `mieq*`.
- Dependencies: Broad internal headers (`inputstr.h`, `eventconvert.h`, `dixgrabs.h`, `exevents.h`, etc.) and globals (`inputInfo`, `screenInfo`).
- Integration role: Central unit coverage bundle via `input_test()` for server input-path correctness.
- Risks: Heavy global-state mutation and manual cleanup; order-dependence potential; many assertions lock in wire/layout details that may require coordinated updates.
- Study notes: This file is effectively a spec for legacy/core/XI1 conversion behavior and valuator-mask invariants.

### `sources/graphics/xserver/test/list.c`
- Purpose: Validates intrusive list helpers (`xorg_list`) and null-terminated list helpers (`nt_list`).
- Important symbols/configuration: `xorg_list_init/add/append/del`, `xorg_list_for_each_entry`, `nt_list_init/append/insert/del`.
- Dependencies: `list.h`, struct layout assumptions for container macros.
- Integration role: Baseline container correctness checks used by many internal subsystems.
- Risks: Uses `memcmp` on structs; safe here due to controlled zero/init but can be brittle if padding assumptions change.
- Study notes: Covers head/node deletion semantics and iteration safety (`nt_list_for_each_entry_safe`).

### `sources/graphics/xserver/test/meson.build`
- Purpose: Defines test build/run orchestration for unit tests plus integration-style piglit/rendercheck runs across Xvfb/Xephyr/Xwayland.
- Important symbols/configuration: `simple-xinit` helper executable, `rendercheck_*` matrices, env vars (`XSERVER_DIR`, `XSERVER_BUILDDIR`, GLES override), compile gates (`build_xorg`, `build_res`, `-Wl,-wrap`).
- Dependencies: External tools (`rendercheck`, piglit scripts), servers (`xvfb_server`, `xephyr_server`, `xwayland_server`), library deps (`x11`, `pixman`, `randrproto`, `inputproto`, `libxcvt`).
- Integration role: Main test entry wiring; controls which suites are built/run and which source files join `tests` binary.
- Risks: Environment/tool availability can silently skip coverage; conditional `should_fail` entries encode known flaky/unsupported paths; linker-wrap requirement limits XI protocol unit coverage.
- Study notes: Best map for understanding test surface area and feature-flag interactions.

### `sources/graphics/xserver/test/misc.c`
- Purpose: Tests generic utility behavior: version compare, desktop geometry aggregation, request-size guards, byte-swap helpers.
- Important symbols/configuration: `version_compare`, `update_desktop_dimensions`, `REQUEST_FIXED_SIZE`, `bswap_16/32/64`, `swaps/swapl/swapll`.
- Dependencies: `misc.h`, DIX structs/globals (`screenInfo`, `ClientRec`).
- Integration role: Protects low-level helpers frequently reused across protocol and screen management code.
- Risks: `REQUEST_FIXED_SIZE` tests only selected paths; geometry tests assume deterministic global `screenInfo` state.
- Study notes: Good quick reference for expected multi-screen bounding-box behavior (including negative origins).

### `sources/graphics/xserver/test/sha1.c`
- Purpose: Validates `x_sha1_*` wrapper implementation in `os/xsha1.c` against known vectors and stress patterns.
- Important symbols/configuration: `x_sha1_init/update/final`, local `raw_to_hex`, repeated-block tests including million-`'a'` and long-message vector.
- Dependencies: `os/xsha1.h`, `os.h`, standard SHA-1 vector expectations.
- Integration role: Ensures deterministic digest behavior across supported crypto backend/implementation paths.
- Risks: Long repeat loops can increase runtime on constrained environments.
- Study notes: Includes both project-specific and standard published test vectors.

### `sources/graphics/xserver/test/signal-logging.c`
- Purpose: Tests number/float formatting helpers and signal-safe logging formatter behavior.
- Important symbols/configuration: `FormatInt64`, `FormatUInt64`, `FormatUInt64Hex`, `FormatDouble`, `LogMessageVerbSigSafe`, `LogInit/LogClose`.
- Dependencies: Logging subsystem in `misc.h`; file I/O against `/tmp/Xorg-logging-test.log`.
- Integration role: Guards crash-path logging correctness and format-parser safety.
- Risks: Hardcoded `/tmp` path and platform-specific `%p` formatting branches; test intentionally suppresses format warnings to exercise unsupported/invalid patterns.
- Study notes: Useful for supported format subset and expected handling of malformed specifiers (“BUG” path).

### `sources/graphics/xserver/test/simple-xinit.c`
- Purpose: Small launcher that starts X server with `-displayfd`, runs a client with `DISPLAY=:N`, then tears server down.
- Important symbols/configuration: `parse_args` split by `--`, escape token `----`, `SIGCHLD` handler writes `server_dead`, `start_server/get_display/start_client`.
- Dependencies: POSIX process/signal APIs (`fork`, `execvp`, `waitpid`, `sigaction`, `pipe`, `kill`).
- Integration role: Test harness helper used by meson rendercheck/piglit invocations.
- Risks: Minimal error-recovery; global `server_displayfd` used in signal handler; assumes server writes display number promptly.
- Study notes: Important glue for nested server-in-server test flows.

### `sources/graphics/xserver/test/string.c`
- Purpose: Tests fallback `strndup` implementation from `os/strndup.c`.
- Important symbols/configuration: Macro remap to force local implementation (`#undef strndup`, `#define strndup my_strndup`), `strndup_checks`.
- Dependencies: Directly includes implementation file `../os/strndup.c`.
- Integration role: Ensures portability fallback behaves correctly even when libc provides its own `strndup`.
- Risks: Include-the-C-file pattern can diverge from normal build compilation settings.
- Study notes: Covers truncation and over-length copy behavior.

### `sources/graphics/xserver/test/test_xkb.c`
- Purpose: Verifies XKB default rules (RMLVO) get/set semantics and memory ownership behavior.
- Important symbols/configuration: `XkbGetRulesDflts`, `XkbSetRulesDflts`, `XkbInitRules`, `XkbFreeRMLVOSet`, `XKB_DFLT_*`.
- Dependencies: XKB server headers/config (`xkb-config.h`, `xkbsrv.h`, related internals).
- Integration role: Protects default keyboard rules lifecycle and historical bug around default-set/get memory handling.
- Risks: One check is explicitly marked “iffy” due to possible freed-memory comparison assumptions.
- Study notes: Good historical context on why `XkbGetRulesDflts` duplication behavior matters.

### `sources/graphics/xserver/test/tests-common.c`
- Purpose: Provides common runner that executes each test function in its own child process.
- Important symbols/configuration: `run_test_in_child`, per-test `fork` + `waitpid`, suite function pointer iteration.
- Dependencies: `tests-common.h`, POSIX process APIs.
- Integration role: Isolation layer so one assert/crash fails only that subtest and reports suite-level fail/pass cleanly.
- Risks: No timeout handling; hung child can block suite.
- Study notes: This explains why most tests rely directly on `assert()`.

### `sources/graphics/xserver/test/tests-common.h`
- Purpose: Shared small test utilities/macros.
- Important symbols/configuration: `ARRAY_SIZE`, `run_test(func)` macro stringifies suite name, `run_test_in_child` prototype.
- Dependencies: `tests.h` for `testfunc_t`.
- Integration role: Standardizes suite invocation pattern across `tests.c`.
- Risks: Minimal; macro-based wrappers can hide call-site detail during debugging.
- Study notes: Core header every test file pulls indirectly via `tests-common.h`.

### `sources/graphics/xserver/test/tests.c`
- Purpose: Main unit-test executable entry that dispatches all suite groups.
- Important symbols/configuration: Global `int verbose`, compile-time gates `XORG_TESTS`, `RES_TESTS`, `LDWRAP_TESTS`.
- Dependencies: `tests.h` declarations + suite object inclusion from build system.
- Integration role: Single orchestration point for baseline, Xorg-specific, resource-specific, and linker-wrap protocol tests.
- Risks: Suite order is fixed; global-state leaks between suites can still occur despite per-test child isolation.
- Study notes: Use this file to see exactly what runs in a given build configuration.

### `sources/graphics/xserver/test/tests.h`
- Purpose: Shared test declarations and linker-wrap helper macros for wrapped symbol testing.
- Important symbols/configuration: `dbg(...)` verbosity macro, `DECLARE_WRAP_FUNCTION`/`WRAP_FUNCTION`/`IMPLEMENT_*` macros, suite prototypes.
- Dependencies: Relies on linker `--wrap` mechanism for some tests.
- Integration role: Interface contract between test suites and `tests.c`; supports XI protocol mock/wrap tests.
- Risks: Wrap macros assume exact symbol signatures; mismatch causes subtle link/runtime issues.
- Study notes: Critical for understanding `LDWRAP_TESTS` sources in meson.

### `sources/graphics/xserver/test/touch.c`
- Purpose: Tests touch-device queue growth, ID lookup/allocation, touch begin flows, and touch class init requirements.
- Important symbols/configuration: `TouchBeginDDXTouch`, `TouchFindByDDXID`, `TouchBeginTouch`, `InitTouchClassDeviceStruct`, manual `free_device`.
- Dependencies: `inputstr.h`, `scrnintstr.h`, global `screenInfo`/`inputInfo`.
- Integration role: Regression coverage for DIX touch bookkeeping and allocation behavior.
- Risks: Manual cleanup paths indicate ownership complexity (`last.scroll`, `last.touches`); global state setup is delicate.
- Study notes: Encodes expected growth factor behavior and pointer-emulation defaults.

### `sources/graphics/xserver/test/xfree86.c`
- Purpose: Tests xf86 config option list duplication and comment-append helper behavior.
- Important symbols/configuration: `xf86OptionListDuplicate`, `xf86AddNewOption`, `xf86CheckStrOption`, `xf86addComment`.
- Dependencies: `xf86.h`, `xf86Parser.h`.
- Integration role: Guards parser/util correctness for config option handling.
- Risks: `xfree86_add_comment` mutates returned buffer directly; relies on allocator behavior and string formatting details.
- Study notes: Includes regression check for historical overflow path in comment handling.

### `sources/graphics/xserver/test/xtest.c`
- Purpose: Validates XTEST virtual device initialization and immutability of XTEST marker properties.
- Important symbols/configuration: External `xtestpointer/xtestkeyboard`, `IsXTestDevice`, `GetXTestDevice`, `XIGetKnownProperty(XI_PROP_XTEST_DEVICE)`, `XIChangeDeviceProperty`.
- Dependencies: Broad server init path (`InitCoreDevices`, atoms, sync extension, client/resources, screen/root setup).
- Integration role: Ensures synthetic input infrastructure is correctly created and protected.
- Risks: Heavy manual server bootstrap in-test; sensitive to initialization contract changes.
- Study notes: Useful map of minimal prerequisites for exercising XTEST internals without full server runtime.

