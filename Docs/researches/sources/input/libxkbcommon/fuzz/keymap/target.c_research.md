# Research: sources/input/libxkbcommon/fuzz/keymap/target.c

Source group: `group-022734-be367869ebab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/fuzz/keymap/dict`
- **Purpose**: Token dictionary for keymap-format fuzzing inputs. The quoted entries look like an AFL/libFuzzer-style mutation dictionary targeting XKB text grammar.
- **Important symbols/configuration**:
  - Grammar section names: `xkb_keymap`, `xkb_symbols`, `xkb_types`, `xkb_compat`, `xkb_geometry`, etc.
  - Semantic keywords: `include`, `augment`, `override`, `replace`, `partial`, `virtual_modifiers`, `modifier_map`, etc.
  - Common values/states: `true/false`, `yes/no`, `on/off`, `none/all`, `lock/unlock`, `groupswrap/groupsclamp/groupsredirect`.
  - Representative identifiers and literals: `Control`, `Shift`, `Mod1`, `Group1`, `0x1`, `U1`.
- **Dependencies**: No code-level dependency here; intended to be consumed by the fuzzing harness/tooling as a dictionary input.
- **Integration role**: Increases fuzzing effectiveness by seeding syntactically meaningful tokens, helping mutations reach deeper parser/semantic paths than random bytes alone.
- **Risks**:
  - Staleness vs current parser grammar can reduce coverage.
  - Bias toward listed tokens may under-explore rare/unlisted constructs.
- **Study notes**: Useful as a compact “grammar keyword index” for understanding what parser paths the fuzz campaign is expected to exercise.

## `sources/input/libxkbcommon/fuzz/keymap/target.c`
- **Purpose**: Minimal fuzz target executable that repeatedly parses an XKB keymap text file and checks for crashes/hangs.
- **Important symbols/configuration**:
  - `xkb_context_new(XKB_CONTEXT_NO_DEFAULT_INCLUDES | XKB_CONTEXT_NO_ENVIRONMENT_NAMES)`: disables environment/default include influence for more deterministic parsing.
  - `xkb_keymap_new_from_file(..., XKB_KEYMAP_FORMAT_TEXT_V1, XKB_KEYMAP_COMPILE_NO_FLAGS)`: core parse call under test.
  - `__AFL_HAVE_MANUAL_CONTROL`, `__AFL_INIT()`, `__AFL_LOOP(1000)`: AFL persistent-mode integration.
- **Dependencies**:
  - `xkbcommon/xkbcommon.h` API.
  - `config.h` and libc I/O/assert facilities (`FILE`, `fopen`, `fclose`, `fprintf`, `puts`, `assert`), with some reliance on transitive includes.
- **Integration role**: Acts as the execution target paired with fuzz corpus/dictionary (`dict`) to drive parser robustness testing in CI or local fuzz runs.
- **Risks**:
  - `keymap` is printed after loop; in AFL mode, if loop body does not execute, it may be uninitialized when evaluated in `puts(keymap ? ...)`.
  - Heavy `assert` usage aborts immediately (good for fuzz crash detection, but no graceful diagnostics).
  - Transitive include reliance for stdio symbols can be fragile across build environments.
- **Study notes**:
  - This harness is intentionally simple; most behavior under test is inside libxkbcommon parser internals.
  - Determinism flags in context creation are important for reproducible fuzzing results.

