# Research: sources/input/libxkbcommon/test/tool-option-parsing.py

Source group: `group-022752-de16fa239c0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/test/state.c`
- **Purpose:** Comprehensive state-machine regression test for libxkbcommon keyboard state behavior: group wrapping, modifier/group updates, key processing, serialization, consumed modifiers, LEDs, multi-action semantics, extended layout indices, and mode-dependent API behavior.
- **Important symbols/config:**
  - `group_wrap_ref`, `group_wrap`, `group_wrap_old`: validates current wrapping logic against Xorg reference and catches old negative-modulo bug cases.
  - Major test entry points: `test_group_wrap`, `test_state_modes`, `test_update_key`, `test_update_latched_locked`, `test_serialisation`, `test_update_mask_mods`, `test_consume`, `test_overlapping_mods`, `test_leds`, `test_extended_layout_indices`, etc.
  - Uses both keymap formats via `keymap_formats` (from `state.h`) and both rulesets (`evdev`, `evdev-pure-virtual-mods`).
  - Heavily exercises `XKB_STATE_MODE_*`, `XKB_STATE_*` component flags, consumed-mod modes (`XKB_CONSUMED_MODE_XKB/GTK`), and `EVDEV_OFFSET`.
- **Dependencies:**
  - Public API headers (`xkbcommon*.h`) + internal/private helpers (`src/keymap.h`, `src/keysym.h`).
  - Test harness helpers from `test.h`, `state.h`, `context.h`, `evdev-scancodes.h`.
  - Event/state simulation types: `xkb_machine*`, `xkb_events*`.
- **Integration role:** Primary behavioral contract test for state semantics; protects ABI/API behavior for clients relying on exact modifier/layout/LED and event-update semantics.
- **Risks/fragility:**
  - Very large assertion matrix; failures can be hard to localize quickly.
  - Relies on internal helpers/macros and keymap assumptions; changes in canonicalization or compat/action behavior may cause broad churn.
  - Some TODO markers indicate known incomplete coverage areas.
- **Study notes:**
  - Read in clusters: (1) group math, (2) state modes, (3) key/update/event parity, (4) latch/lock table-driven scenarios, (5) consumed-mod and overlap semantics.
  - The `pure_vmods` path is crucial for understanding virtual-vs-real modifier canonicalization differences.

## `sources/input/libxkbcommon/test/state.h`
- **Purpose:** Shared test utilities for state-related tests (especially `state.c`): helper lookups, state/event printers, event equality/checking.
- **Important symbols/config:**
  - `keymap_formats[]` includes V1 and V2.
  - `EVDEV_OFFSET` constant and `XKB_EVENT_TYPE_NONE` sentinel.
  - Safe wrappers: `_xkb_keymap_mod_get_mask/index`, `_xkb_keymap_led_get_index` with assertions.
  - Diagnostics: `print_state`, `print_layout_serialization`, `print_modifiers_serialization`, `print_event`.
  - `check_events_` macro for concise event sequence assertions.
- **Dependencies:** `xkbcommon.h`, private `src/state-priv.h`, test macros from `test.h`.
- **Integration role:** Reduces boilerplate and standardizes diagnostics/assert patterns across state tests.
- **Risks/fragility:** Includes private header (`state-priv.h`), so internal struct/type changes can break tests.
- **Study notes:** `xkb_event_eq()` plus `check_events()` define exact event comparison contract used throughout state tests.

## `sources/input/libxkbcommon/test/stringcomp.c`
- **Purpose:** Validates keymap string compile/serialize roundtrips, format/flag handling, and semantic keymap comparison behavior.
- **Important symbols/config:**
  - `test_keymap_comparison`: checks structural equivalence under `xkb_keymap_compare` properties, including dropped/non-semantic differences.
  - `test_explicit_actions`: verifies expected normalization/serialization with explicit actions fixture.
  - Main loop over fixture files (`stringcomp-v1/v2`, explicit, pretty/no-pretty, keep/drop-unused) and flags.
  - Optional `update` CLI arg updates expected outputs.
- **Dependencies:** `test.h`, `test/utils-text.h`, `keymap-compare.h`, `features/enums.h`, compile/output helpers.
- **Integration role:** Guards textual representation stability and semantic equivalence logic across parser/serializer changes.
- **Risks/fragility:** Golden-file style roundtrip tests can fail on intentional formatting/normalization shifts; must distinguish semantic vs presentation regressions.
- **Study notes:** Pay attention to compare mask `~XKB_KEYMAP_CMP_POSSIBLY_DROPPED` when unused elements are intentionally variable.

## `sources/input/libxkbcommon/test/symbols-leak-test.py`
- **Purpose:** Ensures exported API symbols and version-script `.map` files stay in sync (both missing and extra entries).
- **Important symbols/config:**
  - Reads `top_srcdir` from env.
  - Regex extraction:
    - map: `^\s+(xkb_.*);`
    - headers: `XKB_EXPORT ...` followed by function signature line.
  - Checks both `xkbcommon.map` and `xkbcommon-x11.map`.
- **Dependencies:** Python stdlib (`pathlib`, `re`, `os`, `sys`); relies on source tree layout.
- **Integration role:** ABI hygiene gate preventing accidental symbol export drift.
- **Risks/fragility:** Regex-based parsing may miss unusual formatting/macros; assumes stable declaration style.
- **Study notes:** Failures imply either map updates are needed or public header exports changed unintentionally.

## `sources/input/libxkbcommon/test/test-keysym.py`
- **Purpose:** Utility script to verify that a given keysym name resolves in keymap compilation by injecting it into `<TLDE>`.
- **Important symbols/config:**
  - Creates temporary `symbols/keytest` and sets `XKB_CONFIG_EXTRA_PATH`.
  - Runs tool from `--tool` arg (default intended as `xkbcli compile-keymap` command).
  - Parses output line for `<TLDE>` mapping and validates against requested keysym.
- **Dependencies:** Python stdlib (`argparse`, `tempfile`, `subprocess`, `pathlib`, `re`, `os`, `sys`) and external `xkbcli`.
- **Integration role:** Developer-facing check tool for symbol resolution/debugging.
- **Risks/fragility:**
  - `argparse` definition for `--tool` (`nargs=1` with two-item default) is inconsistent and can produce surprising behavior.
  - Regex assumes specific output formatting.
- **Study notes:** Good quick sanity script, but option parsing likely needs cleanup for robust multi-token tool path/command usage.

## `sources/input/libxkbcommon/test/test.h`
- **Purpose:** Central test harness header: assertions, skip/error codes, compile helpers, test utility declarations.
- **Important symbols/config:**
  - Status codes: `SKIP_TEST=77`, `TEST_SETUP_FAILURE=99`, `TEST_ASSERT_FAILURE=-1`.
  - Assertion helpers: `assert_printf`, `assert_eq`, `assert_streq_not_null`.
  - `RUN_ISOLATED` macro (Unix): fork + shared mmap to test assertion/death behavior safely.
  - Shared compile flags: `TEST_KEYMAP_COMPILE_FLAGS`, `TEST_KEYMAP_SERIALIZE_FLAGS`.
  - Declares key sequence helpers, context/keymap compile functions, and path/file utils.
- **Dependencies:** public xkb headers + internal `src/messages-codes.h`, `utils.h`; platform-specific syscalls on Unix.
- **Integration role:** Foundation API for nearly all C tests in this directory.
- **Risks/fragility:** Fork/mmap isolation is platform-conditional; non-Unix path skips assert-death coverage.
- **Study notes:** Understanding `RUN_ISOLATED` is key to interpreting mode/invalid-call tests in `state.c`.

## `sources/input/libxkbcommon/test/tool-option-parsing.py`
- **Purpose:** Broad CLI contract test suite for `xkbcli` tools, mostly option parsing/validation and argument interaction rules.
- **Important symbols/config:**
  - Builds command wrappers (`XkbcliTool`) with helpers for success/invalid/unrecognized-option assertions.
  - Normalizes test env (unsets defaults, enforces `LC_ALL=C.UTF-8`, sets `XKB_CONFIG_ROOT` etc.).
  - Defines reusable target abstractions (`RMLVO`, `Target` subclasses, `KeymapTarget`) to generate argument combinations.
  - Uses concurrent futures for permutation/powerset stress tests.
  - Validates mutually exclusive options, include-path behavior, help/version semantics, subtool option sets.
- **Dependencies:** Python stdlib (`unittest`, `concurrent.futures`, `itertools`, `subprocess`, `resource`, etc.), built `xkbcli-*` binaries, env feature toggles.
- **Integration role:** Front-door UX/API regression guard for command-line tools.
- **Risks/fragility:**
  - Environment/device/display dependent tests (evdev/X11/Wayland) can skip or be flaky outside controlled CI.
  - Timeout-driven subprocess handling can hide hangs as partial failures.
- **Study notes:** `KeymapTarget.use_rmlvo` logic is central to expected output assertions when stdin/path/rmlvo sources overlap.

## `sources/input/libxkbcommon/test/utf8.c`
- **Purpose:** Validates UTF-8 correctness utilities and UTF-32↔UTF-8 conversion roundtrips.
- **Important symbols/config:**
  - `test_is_valid_utf8`: extensive valid/invalid corpus (including overlongs, surrogates, continuation misuse).
  - `test_utf32_to_utf8`: boundary and invalid scalar conversion checks.
  - `test_utf8_to_utf32`: exhaustive loop across code points (excluding surrogates) for roundtrip integrity.
- **Dependencies:** internal UTF helpers (`utf8.h`, `utf8-decoding.h`, `src/keysym.h`) and `test.h`.
- **Integration role:** correctness/safety gate for text processing paths used by key symbol/string APIs.
- **Risks/fragility:** Exhaustive loop can be slower than spot tests; still deterministic.
- **Study notes:** Test comments intentionally reflect strict UTF-8 policy (no 5/6-byte legacy forms).

## `sources/input/libxkbcommon/test/utils-text.c`
- **Purpose:** Text manipulation helpers used in tests: strip inline sections, uncomment prefixed text, line split/concat/shuffle.
- **Important symbols/config:**
  - `strip_lines`: remove suffix from prefix onward per line and drop whitespace-only remnants.
  - `uncomment`: remove prefix markers while preserving content.
  - `split_lines`, `concat_lines`, `shuffle_lines` (Fisher–Yates style).
  - Uses dynamic arrays via `src/darray.h`.
- **Dependencies:** `src/darray.h`, `src/utils.h`, `test/utils-text.h`.
- **Integration role:** Supports fixture normalization/transforms (not production parser path).
- **Risks/fragility:**
  - Prefix search is simple substring-based (not token-aware).
  - `shuffle_lines` appends all but first line due to loop structure; behavior is specialized and worth careful review if reused generally.
- **Study notes:** Designed for deterministic test-text preprocessing, not full comment parser semantics.

## `sources/input/libxkbcommon/test/utils-text.h`
- **Purpose:** Public test-local declarations for text helper utilities and `text_line` struct.
- **Important symbols/config:** Declares `strip_lines`, `uncomment`, `split_lines`, `concat_lines`, `shuffle_lines`.
- **Dependencies:** basic C headers + generated `config.h`.
- **Integration role:** Interface layer consumed by tests like `stringcomp.c` and `utils.c`.
- **Risks/fragility:** No ownership docs in header; callers must know returned buffers from some APIs need `free()`.
- **Study notes:** Keep paired with `utils-text.c` for semantics; header alone is intentionally minimal.

## `sources/input/libxkbcommon/test/utils.c`
- **Purpose:** Tests foundational utility helpers: safe string formatting/comparison, text transforms, path checks, and numeric parsers.
- **Important symbols/config:**
  - `test_string_functions` validates `snprintf_safe`, `streq_*`, `strip_lines`, `uncomment`.
  - `test_path_functions` covers platform-specific absolute path semantics.
  - `test_number_parsers` is extensive (edge cases, overflow, base variants, random fuzz-like loops).
  - Seeded randomness via CLI arg (`-` or omitted => time-based seed).
- **Dependencies:** `utils.h`, `utils-numbers.h`, `utils-paths.h`, `test/utils-text.h`, `test.h`.
- **Integration role:** Defensive regression suite for low-level helpers broadly reused by parser/runtime code.
- **Risks/fragility:** Time-based default seed can make failures harder to reproduce unless logged seed is reused.
- **Study notes:** Macro-driven parser assertions (`test_parse_to`) and huge value matrix are key for overflow behavior guarantees.

## `sources/input/libxkbcommon/test/x11.c`
- **Purpose:** Basic integration smoke test for X11 backend: extension setup, device id lookup, keymap/state creation from X server.
- **Important symbols/config:**
  - Uses `X11_TEST(test_basic)` harness and `xvfb-wrapper`.
  - Validates invalid flag rejection and minimum extension negotiation.
  - Dumps keymap string after successful setup.
- **Dependencies:** `xkbcommon-x11.h`, `xcb`, test harness (`test.h`, `xvfb-wrapper.h`).
- **Integration role:** Ensures X11-specific plumbing works end-to-end in test environment.
- **Risks/fragility:** Environment-dependent (requires running X server with XKB); returns `TEST_SETUP_FAILURE` instead of hard-fail for infra issues.
- **Study notes:** Minimal semantic assertions today (`TODO` for richer X11-specific behavior checks).

