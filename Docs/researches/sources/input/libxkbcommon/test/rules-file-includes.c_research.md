# Research: sources/input/libxkbcommon/test/rules-file-includes.c

Source group: `group-022750-e42a0415e81c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/lenient-mode.c`
- **Purpose:** Verifies strict vs lax keymap compilation behavior for unknown declarations/fields/values/actions across `xkb_keycodes`, `xkb_types`, `xkb_compat`, and `xkb_symbols`.
- **Important symbols/config:** `modes[]` toggles `XKB_KEYMAP_COMPILE_STRICT_MODE`; `compile_buffer()` forwards mode flags into `test_compile_buffer2`; golden outputs under `keymaps/`.
- **Dependencies:** `test_compile_output`, `test_compile_buffer2`, `XKB_KEYMAP_FORMAT_TEXT_V2`, test harness helpers from `test.h`/`utils.h`.
- **Integration role:** Regression guard for parser leniency policy and serialization stability; supports `update` mode to refresh expected outputs.
- **Risks:** Coverage gaps are explicit (`TODO` blocks in `test_unknown_values`), so some unknown-value paths are untested.
- **Study notes:** Good reference for expected “compile-fail in strict / normalize in lax” behavior patterns.

## FILE: `sources/input/libxkbcommon/test/log.c`
- **Purpose:** Tests logging pipeline: level filtering, verbosity filtering, message-code formatting, and parser diagnostics for keymaps/compose tables.
- **Important symbols/config:** `log_fn()` captures formatted logs in `darray_char`; verifies exact strings including codes like `[XKB-822]`; sets locale to `"C"` for deterministic output.
- **Dependencies:** internal logging macros (`log_warn`, `log_err`, etc.), `messages-codes.h`, keymap compiler and compose parser APIs.
- **Integration role:** Ensures stable error/warning text and code emission, which downstream tooling/tests may depend on.
- **Risks:** Very string-exact assertions are brittle to intentional message wording changes; requires synchronized updates.
- **Study notes:** Useful catalog of expected diagnostic classes (syntax, UTF-8, deprecated keysyms, invalid actions, compose parse errors).

## FILE: `sources/input/libxkbcommon/test/merge_modes.c.jinja`
- **Purpose:** Jinja template generating merge-mode conformance tests for default compiler and optional third-party compilers.
- **Important symbols/config:** `enum update_files` (`update` vs `update-obtained`), `GOLDEN_TESTS_OUTPUTS`, template branches (`compiler.is_default`, `compiler.extended_syntax`), generated `tests[]` from external data.
- **Dependencies:** test harness compile/output helpers, optional `external_xkb_compilers.h`, generator script-driven templating inputs.
- **Integration role:** Central mechanism for large merge-mode matrix testing and cross-compiler comparison.
- **Risks:** Generated test behavior depends on Python/Jinja + script inputs; drift between template and generated fixtures can hide regressions.
- **Study notes:** Key area to understand merge semantics: `augment`, `override`, `replace`, include behavior, defaults folding.

## FILE: `sources/input/libxkbcommon/test/meson.build`
- **Purpose:** Defines test build graph, test environment, optional suites, generated tests, and tooling wrappers.
- **Important symbols/config:** `test_env` (`XKB_LOG_LEVEL=debug`, `XKB_LOG_VERBOSITY=10`, `top_srcdir`, `top_builddir`), generated `test-config.h` with `TEST_XKB_CONFIG_ROOT`, conditional merge-modes generation via Python+Jinja (`>=3.11`), optional X11/registry/tools/valgrind paths.
- **Dependencies:** Meson features, static test libs (`test-shared`), optional deps (`icu`, `xcb`, `libxml`, `valgrind`, `Xvfb`, `xkbcomp`).
- **Integration role:** Orchestrates all C and Python tests, feature gates, and platform-specific coverage.
- **Risks:** Conditional test enablement can reduce CI coverage if deps are missing; local vs CI environment mismatch can hide failures.
- **Study notes:** This file is the entry point for understanding what is actually tested under different build options.

## FILE: `sources/input/libxkbcommon/test/meson_test.map`
- **Purpose:** Linker version script exporting only `main` from test binaries.
- **Important symbols/config:** `VERSION_1` with `global: main; local: *;`.
- **Dependencies:** Toolchain/linker support for symbol version scripts.
- **Integration role:** Minimizes exported symbol surface in tests; reduces accidental symbol conflicts/leaks.
- **Risks:** Platform/toolchain incompatibilities if version scripts are unsupported.
- **Study notes:** Small but relevant for reproducible linking behavior.

## FILE: `sources/input/libxkbcommon/test/messages.c`
- **Purpose:** Validates lookup boundaries for message-code metadata (`xkb_message_get`).
- **Important symbols/config:** Checks invalid codes (`0`, min-1, max+1) return `NULL`; checks known valid codes across range return non-`NULL`.
- **Dependencies:** `messages-codes.h`, `messages.h`, test harness init.
- **Integration role:** Guards integrity of diagnostic code registry used by logging and error reporting.
- **Risks:** Minimal functional depth (presence checks only, not full entry-content validation).
- **Study notes:** Good sanity check for message-code range contracts.

## FILE: `sources/input/libxkbcommon/test/modifiers.c`
- **Purpose:** Deep validation of real/virtual modifier indexing, mappings, state behavior, and modifier-related key semantics.
- **Important symbols/config:** `real_mod_mask` enum, `test_real_mod`/`test_virtual_mod`, explicit virtual-mod mapping tests, FAQ snippet `xkb_keymap_mod_get_codes`, extensive sequence tests for pure virtual modifiers.
- **Dependencies:** Public APIs (`xkb_keymap_*`, `xkb_state_*`) plus internal structures (`keymap->mods`, `XkbKey`) and helper test key-sequence engine.
- **Integration role:** Regression shield for modifier model correctness, especially virtual-mod edge cases and high-count virtual modifiers.
- **Risks:** Internal-struct assertions are powerful but brittle to internal refactors; expected indices depend on keymap data versions.
- **Study notes:** High-value file for understanding canonical vs effective modifier mapping and state serialization behavior.

## FILE: `sources/input/libxkbcommon/test/registry.c`
- **Purpose:** Tests `xkbregistry` (rxkb) parsing/merge behavior for models/layouts/variants/options, metadata inheritance, popularity, and parser safety.
- **Important symbols/config:** Synthetic XML generator (`test_create_rules`), matcher/comparator helpers (`cmp_*`, `find_*`), merge/no-overwrite tests, popularity rules (`standard`/`exotic`), libxml error-handler reset check.
- **Dependencies:** `libxml2`, `xkbcommon/xkbregistry.h`, temp-dir helpers from test utils.
- **Integration role:** End-to-end validation of registry ingestion and multi-source precedence semantics.
- **Risks:** Temp file cleanup path logic is permissive (ignores unlink/rmdir failures), so cleanup regressions may go unnoticed.
- **Study notes:** Strong source for understanding user/system merge precedence and layout/option ordering guarantees.

## FILE: `sources/input/libxkbcommon/test/rules-file-includes.c`
- **Purpose:** Verifies include handling in rules files, including nested includes, loop detection, option expansion, and relative include paths.
- **Important symbols/config:** `test_data` cases with expected `kccgst` outputs or `should_fail`; uses `xkb_components_names_from_rules`.
- **Dependencies:** `xkbcomp/rules.h`, context/test utils, `TEST_XKB_CONFIG_ROOT` via environment.
- **Integration role:** Protects rules include resolver correctness and failure handling.
- **Risks:** Assertions are output-string exact; minor formatting/ordering changes require fixture updates.
- **Study notes:** Clear targeted cases for include graph correctness (simple, nested, looped, malformed newline handling).

## FILE: `sources/input/libxkbcommon/test/rules-file.c`
- **Purpose:** Broad rules-engine conformance suite covering encodings, wildcards, extended wildcard semantics, layout indices/ranges, `:all` qualifier, layout-specific options, and partial rules behavior.
- **Important symbols/config:** Dual-path verification of private/public APIs (`xkb_components_from_rules_names` and `xkb_components_names_from_rules`), `explicit_layouts` checks, generated stress inputs for max/overflow layout counts.
- **Dependencies:** rules parser internals (`xkbcomp/rules.h`), context/keymap helpers, constants like `XKB_MAX_GROUPS`.
- **Integration role:** Core regression suite for RMLVO-to-KcCGST resolution semantics.
- **Risks:** Extremely matrix-heavy expected strings can be fragile; misspelled helper name (`test_extended_wilcards`) is cosmetic but hints at maintainability pressure.
- **Study notes:** Best file for studying practical rules resolution edge cases and group/index behavior.

## FILE: `sources/input/libxkbcommon/test/rulescomp.c`
- **Purpose:** Integration tests for compiling keymaps from RMLVO via both classic and builder APIs, including env-default fallback paths and runtime key-sequence validation.
- **Important symbols/config:** `test_rmlvo*` wrappers, `test_rmlvo_env` sets `XKB_DEFAULT_*`, checks invalid flag rejection, `test_extended_groups` validates v1/v2 group limits.
- **Dependencies:** public `xkbcommon` APIs + internal helpers (`test_compile_rules`, `test_compile_rmlvo`, `test_key_seq_va`), evdev scancode constants.
- **Integration role:** Ensures end-user configuration paths (explicit names and environment) produce expected runtime behavior.
- **Risks:** Behavior depends on external rules data (`evdev`, `evdev-modern`); distro/keymap data changes can shift expectations.
- **Study notes:** High-signal for API parity (names API vs builder API) and for understanding format-v1 vs format-v2 group-cap behavior.

