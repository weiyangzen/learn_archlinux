# Research: sources/input/libxkbcommon/tools/introspection-query.py.in

Source group: `group-022792-ea812d5fd522`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/tools/check-messages.c`
- **Purpose:** Small validator CLI (`xkb-check-messages`) that checks whether provided message codes exist in libxkbcommon’s message registry.
- **Important symbols/config:** `parse_message_code()` accepts either numeric or `XKB-###` format; bitmask exit codes `MALFORMED_MESSAGE` and `UNSUPPORTED_MESSAGE`; `EXIT_INVALID_USAGE` from shared tool conventions.
- **Dependencies:** `messages-codes.h`, `messages.h`, `utils.h` (`istreq_prefix`), libc locale/stdio.
- **Integration role:** Build-time/internal QA utility to validate message-code references against current compiled message table (`xkb_message_get*` APIs).
- **Risks/study notes:** `atoi`-based parsing is permissive (`"123abc"` partially parses). `0` is treated as invalid, so behavior depends on whether code `0` is intentionally reserved.

## FILE: `sources/input/libxkbcommon/tools/compile-compose.c`
- **Purpose:** `xkbcli-compile-compose` compiles Compose data from file/stdin/locale and optionally dumps normalized compose table.
- **Important symbols/config:** CLI flags `--file` (deprecated), positional file, `--locale`, `--test`, `--verbose`; format fixed to `XKB_COMPOSE_FORMAT_TEXT_V1`.
- **Dependencies:** Public libxkbcommon compose APIs, internal compose dump helper (`src/compose/dump.h`), shared tool helpers (`tools-common.h`).
- **Integration role:** Developer/operator tool for validating compose files and inspecting what libxkbcommon actually compiled.
- **Risks/study notes:** Locale fallback logic relies on `setlocale(LC_CTYPE, NULL)` state; stdin/path branching is clear and test-friendly.

## FILE: `sources/input/libxkbcommon/tools/compile-keymap.c`
- **Purpose:** `xkbcli-compile-keymap` is the main keymap compilation/serialization tool (RMLVO or raw keymap input; multiple output modes).
- **Important symbols/config:** `input_format` vs `output_format` state machine; include path stack with `DEFAULT_INCLUDE_PATH_PLACEHOLDER`; parser/serializer flags (`STRICT`, `NO_PRETTY`, `DROP_UNUSED`, `EXPLICIT`); special outputs `--kccgst`, `--kccgst-yaml`, `--rmlvo`, `--modmaps`.
- **Dependencies:** libxkbcommon core APIs + internal formatting/introspection helpers from `tools-common.h` and `src/keymap-formats.h`.
- **Integration role:** Central CLI frontend for compiling, transforming, and introspecting keymaps; also used by other tooling (e.g., introspection workflow expecting `--kccgst-yaml`).
- **Risks/study notes:** Strong option-conflict enforcement (good). `load_keymap()` opens files but does not close them in this function path (potential fd leak unless consumed/closed by callee semantics).

## FILE: `sources/input/libxkbcommon/tools/export-keysyms.c`
- **Purpose:** Dumps keysym metadata (name/codepoint/case mappings), with optional Unicode character names.
- **Important symbols/config:** Positional mode toggles: `"all"` (include non-explicit?) and `"names"` (requires ICU); `xkb_keysym_iterator_*`; ICU path in `print_char_name()`.
- **Dependencies:** libxkbcommon internal keysym iterator API (`src/keysym.h`), optional ICU (`u_charName`).
- **Integration role:** Data-export/inspection tool for generating or auditing keysym tables.
- **Risks/study notes:** If ICU is absent and `names` requested, it prints an error but continues execution; also `main` has no explicit return (implicit 0 in C, but style-inconsistent).

## FILE: `sources/input/libxkbcommon/tools/how-to-type.c`
- **Purpose:** `xkbcli-how-to-type` finds key combinations (direct and Compose-based) producing a target Unicode codepoint or keysym.
- **Important symbols/config:** `parse_char_or_codepoint()` multi-format parser (`char`, `U+`, decimal/hex); keymap source modes (`AUTO/RMLVO/FILE`); compose sequence search and cartesian-product expansion with layout-consistency filtering.
- **Dependencies:** libxkbcommon keymap/state/compose APIs, internal darray/utf8/keymap-format helpers, tool parser helpers.
- **Integration role:** Diagnostic/UX tool to answer “how do I type X on this keymap?” including dead-key compose paths.
- **Risks/study notes:** Combinatorial explosion is actively mitigated (mask dedup, level filtering, layout consistency). `load_keymap()` also opens file/stdin without explicit `fclose` in this function.

## FILE: `sources/input/libxkbcommon/tools/info.c`
- **Purpose:** `xkbcli-info` prints build/runtime metadata: version, feature toggles, built-in defaults, env variables, include paths.
- **Important symbols/config:** compile-time macros (`LIBXKBCOMMON_VERSION`, `DFLT_*`, `HAVE_XKB_EXTENSIONS_DIRECTORIES`), runtime `secure_getenv`.
- **Dependencies:** libxkbcommon context API, shared utils/tool constants.
- **Integration role:** Support/debug command for environment diagnosis and packaging verification.
- **Risks/study notes:** Good for reproducing environment-sensitive failures; outputs both configured defaults and active env overrides side by side.

## FILE: `sources/input/libxkbcommon/tools/interactive-evdev.c`
- **Purpose:** Raw `/dev/input/event*` interactive debugger for key events, state transitions, and optional Compose handling.
- **Important symbols/config:** backend switch between new events API (`xkb_machine` + `xkb_events`) and legacy `xkb_state_update_key`; `evdev_offset` (default +8); rich CLI for controls/modifier/shortcut tweaks.
- **Dependencies:** Linux evdev (`linux/input.h`, `ioctl`, `poll`), libxkbcommon internals/public APIs, `tools-common` printers/parsers.
- **Integration role:** Low-level backend-specific diagnostic tool; also a reference implementation for state-machine APIs.
- **Risks/study notes:** Requires privileged device access; several FIXME/TODO comments for error handling after synthetic/event processing.

## FILE: `sources/input/libxkbcommon/tools/interactive-wayland.c`
- **Purpose:** Wayland interactive debugger (or keymap dump tool under `KEYMAP_DUMP`) for compositor-provided keyboard events/keymaps.
- **Important symbols/config:** seat lifecycle (`wl_seat` add/remove), optional local-state simulation (`--local-state`, machine options), optional custom keymap override, SHM surface bootstrap for focus/capture.
- **Dependencies:** Wayland client + generated xdg-shell/decoration protocol bindings; libxkbcommon state/compose APIs.
- **Integration role:** Protocol-specific frontend mirroring X11/evdev tools; validates compositor event semantics and keymap updates.
- **Risks/study notes:** Complex lifecycle and conditional compile paths (`KEYMAP_DUMP`) increase maintenance load; state-reset behavior differs depending on `use_local_state`.

## FILE: `sources/input/libxkbcommon/tools/interactive-x11.c`
- **Purpose:** X11 interactive debugger (or keymap dump under `KEYMAP_DUMP`) using XKB extension and core keyboard events.
- **Important symbols/config:** `xkb_x11_setup_xkb_extension`, device-specific event subscriptions, repeat-key detection via detectable autorepeat, optional local state engine.
- **Dependencies:** XCB/XKB (`xcb/xkb.h`), libxkbcommon-x11 bridge APIs, compose/state helpers.
- **Integration role:** X11 backend companion to Wayland/evdev tools; tracks keymap/state notifications and key presses.
- **Risks/study notes:** Handles only core keyboard device; comments document roadmap for multi-device support. Event/state split between server-sourced and local emulation is key to understand.

## FILE: `sources/input/libxkbcommon/tools/interactive.c`
- **Purpose:** Thin dispatcher binary selecting best available backend (`wayland`, `x11`, or `evdev`) for `interactive` / `dump-keymap`.
- **Important symbols/config:** `TOOL` macro toggled by `KEYMAP_DUMP`; backend availability via compile-time `HAVE_XKBCLI_INTERACTIVE_*`; `tools_exec_command`.
- **Dependencies:** `tools-common.h` backend selection/execution helpers, compile-time feature macros.
- **Integration role:** User-facing entrypoint abstraction so callers don’t need backend-specific executable names.
- **Risks/study notes:** Fixed `new_argv[64]` argument cap; extra args beyond cap are dropped via `MIN(...)`.

## FILE: `sources/input/libxkbcommon/tools/introspection-query.py.in`
- **Purpose:** Post-processing/query utility over introspection RDF/YAML; can compute dependencies, used/unused sections, run custom SPARQL, and batch rules/tree analysis.
- **Important symbols/config:** domain models (`Component`, `Layout`, `RMLVO`, `XkbFileRef`, `KcCGSTAcc`, `Registry`); multiprocessing-based KcCGST sampling; subcommands `dependencies|use|query|pretty|tree|rules`.
- **Dependencies:** Python libs `rdflib`, `yaml`, `argparse`, `multiprocessing`; external tools `introspection`, `xkbcli-list`, `xkbcli-compile-keymap`.
- **Integration role:** Bridges raw C introspection output with higher-level analysis workflows (dependency graphs, rule coverage, unused detection).
- **Risks/study notes:** Heavy subprocess dependence and path-resolution assumptions; inference logic in `run_use` mutates graph with synthetic `used-in-rules` triples.

## FILE: `sources/input/libxkbcommon/tools/introspection.c`
- **Purpose:** C introspection engine for XKB files with YAML/DOT/RDF/resolved-path outputs and optional recursive include traversal.
- **Important symbols/config:** input/source/output enums; include-failure policy (`XKB_FILE_ITERATOR_FAIL_ON_INCLUDE_ERROR`); `xkb_file_iterator_*` and `xkb_file_section_*` APIs; output formatters (`print_yaml`, `print_dot`, `print_rdf`).
- **Dependencies:** libxkbcommon internals (AST/iterator/path utils), tool shared helpers, file mapping helpers.
- **Integration role:** Foundational analyzer used directly and by `introspection-query.py` for downstream graph/rules processing.
- **Risks/study notes:** Path-resolution behavior differs for absolute vs typed relative inputs; `--resolve` disables include traversal and changes semantics intentionally.

## FILE: `sources/input/libxkbcommon/tools/meson.build`
- **Purpose:** Build/install orchestration for all CLI tools, optional backends, completions, and generated introspection script.
- **Important symbols/config:** feature flags (`enable-x11`, `enable-wayland`, `enable-xkbregistry`, completion toggles), per-tool `configh_data.set10(...)`, conditional deps (ICU, Wayland, XCB), `KEYMAP_DUMP` dual-build pattern.
- **Dependencies:** Meson dependency discovery + generated protocol code via `wayland-scanner`; links against `tools_shared_lib`, `libxkbcommon_test_internal`, and backend libs.
- **Integration role:** Defines which binaries exist on a platform and emits macros consumed by dispatcher/runtime code.
- **Risks/study notes:** Build matrix complexity is high; correctness depends on synchronized man pages/CLI behavior across many conditional targets.

