# Research: sources/input/libxkbcommon/test/xkeyboard-config-test.py.in

Source group: `group-022753-04995ab7e65b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/test/x11comp.c`

- **Purpose**: X11 integration test driver for libxkbcommon keymap roundtrips. It loads XKB text into a live X server (`xkbcomp`), reads it back via `xkb_x11_*`, and checks byte-for-byte serialization equivalence.
- **Important symbols/config**:
  - `EVDEV_OFFSET` maps Linux evdev scancodes to XKB keycode space.
  - `prepare_keymap()` normalizes comments for deterministic comparisons.
  - `reset_keymap()` uses `setxkbmap` to reduce server leftover state before tests.
  - `run_xkbcomp_str()` streams keymap text to `xkbcomp` via pipe/stdin.
  - `test_keymap_roundtrip()` is the core compare path.
  - `X11_TEST(test_basic)` validates multiple fixture keymaps and CAPS transformation behavior.
- **Dependencies**: external tools `setxkbmap`, `xkbcomp`; X11/XCB; libxkbcommon X11 APIs; project test helpers (`test_get_path`, `read_file`, `xvfb_wrapper`, etc.).
- **Integration role**: bridges fixture files + live X server + libxkbcommon serialization; acts as compatibility guard between X server/XKB toolchain and libxkbcommon parsing/printing.
- **Risks / edge cases**:
  - Requires runtime presence of X11 utilities; otherwise test setup fails.
  - `--tweak` parsing looks wrong (`tweak_comments = optarg` for a no-arg flag), so tweak mode may never enable.
  - In `run_xkbcomp_str()`, cleanup calls `posix_spawn_file_actions_destroy(&action)` even when init may have failed; this is fragile.
  - Strict string equality means formatting/comment differences can fail tests unless preprocessed correctly.
- **Study notes**: follow flow `main -> x11_tests_run/xvfb_wrapper -> test_basic -> test_keymap_roundtrip`; this file tests real-world tool interoperability, not just internal parser behavior.

---

### `sources/input/libxkbcommon/test/xkeyboard-config-test.py.in`

- **Purpose**: large-scale compiler/test harness for xkeyboard-config registries (XML or introspection YAML), generating many RMLVO combinations and compiling them with selectable tool pipelines.
- **Important symbols/config**:
  - `RMLVO`: normalized rules/model/layout/variant/option tuple with defaults.
  - `Invocation` abstract base: result model + output formatting + parallel `run_all()`.
  - Tool variants:
    - `XkbcommonInvocation`
    - `XkbCompInvocation`
    - `XkbcommonToXkbcompInvocation`
    - `XkbCompToXkbcommonInvocation`
  - `Registry.parse()` builds combo generators from rules XML.
  - `Introspection.parse()` builds combos from YAML introspection sections.
  - Meson placeholders: `@XKB_CONFIG_ROOT@`, `@MESON_BUILD_ROOT@`.
- **Dependencies**: Python stdlib + optional `PyYAML` and `tqdm`; external binaries `xkbcli-compile-keymap`, `setxkbmap`, `xkbcomp`; multiprocessing.
- **Integration role**: stress/regression layer for ecosystem data (`xkeyboard-config`) against libxkbcommon and legacy xkbcomp, including cross-compiler roundtrip checks and optional keymap artifact generation.
- **Risks / edge cases**:
  - Combination space can explode (runtime-heavy despite generator use).
  - `--keymap-output-dir` must not already exist (current logic treats existing dir as failure).
  - Compression level is user-controlled; invalid values can error at write time.
  - Behavior differs when `yaml` module is unavailable (`--from-introspection` not exposed).
- **Study notes**: understand as two phases: combo generation (`Registry`/`Introspection`) then parallel execution (`Invocation.run_all`). This separation is clean and extensible for new tool backends.

---

### `sources/input/libxkbcommon/test/xvfb-wrapper.c`

- **Purpose**: utility runner that starts Xvfb, waits for readiness, executes one X11 test callback, then guarantees teardown.
- **Important symbols/config**:
  - `xvfb_wrapper(x11_test_func_t, void*)` lifecycle manager.
  - `sigusr1_handler` + `xvfb_is_ready` readiness synchronization.
  - Uses `Xvfb -displayfd <fd>` to auto-select free display and communicate display number.
  - `x11_tests_run()` iterates test functions from linker section and runs each via wrapper.
- **Dependencies**: `Xvfb` executable; POSIX process/signal APIs; ELF-section metadata from header macros.
- **Integration role**: common execution substrate for all `X11_TEST(...)` tests; isolates tests from host display and makes CI-friendly headless runs.
- **Risks / edge cases**:
  - 3-second busy-wait timeout may be short on slow systems.
  - Signal-based readiness is timing-sensitive by nature.
  - Child test is forked to survive `assert()/abort()`, but debugging failures may require inspecting child stderr carefully.
- **Study notes**: key robustness behavior is “always SIGTERM + waitpid Xvfb on exit path,” preventing leaked X servers in failing tests.

---

### `sources/input/libxkbcommon/test/xvfb-wrapper.h`

- **Purpose**: declares Xvfb wrapper API and macro machinery for auto-registering X11 tests in a linker section.
- **Important symbols/config**:
  - `x11_test_func_t`, `xvfb_wrapper()`, `x11_tests_run()`.
  - `struct test_function` metadata (`name`, `file`, function ptr).
  - `X11_TEST(name)` macro defines function + registers descriptor in `TEST_ELF_SECTION`.
  - Platform-specific section macros for Linux/ELF vs macOS Mach-O (`DECLARE_TEST_ELF_SECTION_POINTERS` variants).
- **Dependencies**: compiler attributes (`section`, `used`, `retain`), platform linker behavior.
- **Integration role**: enables zero-manual test suite registration; `x11_tests_run()` can discover tests by scanning section boundaries.
- **Risks / edge cases**:
  - Relies on toolchain/linker support for custom sections; portability can be brittle.
  - Macro-based registration can be harder to debug than explicit test lists.
- **Study notes**: this is the structural glue that makes `X11_TEST(...)` discoverable at runtime without centralized registry maintenance.

