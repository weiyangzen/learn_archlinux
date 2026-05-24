# Research: sources/input/libxkbcommon/fuzz/compose/target.c

Source group: `group-022732-3c6ad50573a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/fuzz/compose/dict`

- **Purpose**: AFL/libFuzzer-style fuzz dictionary for Compose text-format fuzzing; provides known lexical tokens to improve mutation quality.
- **Important symbols/configuration**:
  - Quoted tokens: `"Ctrl"`, `"Lock"`, `"Caps"`, `"Shift"`, `"Alt"`, `"Meta"`, `"None"`, `"acute"`.
  - These look like modifier/keysyms commonly seen in Compose definitions.
- **Dependencies**: Consumed by the fuzzing engine/tooling (not by C code directly).
- **Integration role**: Helps the `target.c` harness reach deeper parser states by seeding realistic Compose grammar fragments.
- **Risks / gaps**:
  - Very small token set; may under-cover grammar variants (locale directives, comments, multi-key sequences, escape patterns).
  - If parser behavior depends on broader symbol names, this dictionary may bias coverage.
- **Study notes**:
  - Compare against actual Compose syntax tokens in libxkbcommon docs/tests and expand dictionary with structural markers (`<`, `>`, `:`, quoted strings, `include`, etc.) if coverage is weak.

## FILE: `sources/input/libxkbcommon/fuzz/compose/target.c`

- **Purpose**: Minimal fuzz target that repeatedly parses a candidate Compose file and checks for crashes/hangs.
- **Important symbols/configuration**:
  - `xkb_context_new(XKB_CONTEXT_NO_DEFAULT_INCLUDES | XKB_CONTEXT_NO_ENVIRONMENT_NAMES)`: isolates parser from host includes/env for deterministic fuzzing.
  - `xkb_compose_table_new_from_file(..., "en_US.UTF-8", XKB_COMPOSE_FORMAT_TEXT_V1, XKB_COMPOSE_COMPILE_NO_FLAGS)`: core parse call under test.
  - AFL hooks:
    - `__AFL_INIT()`
    - `while (__AFL_LOOP(1000))`
- **Dependencies**:
  - Internal: `config.h`
  - External: `xkbcommon/xkbcommon.h`, `xkbcommon/xkbcommon-compose.h`, libc I/O/assert.
  - Optional AFL instrumentation macros at compile time.
- **Integration role**:
  - Harness for `fuzz/compose` corpus execution.
  - Reopens the same input file each iteration (persistent mode) to reduce process startup cost while repeatedly exercising parser code.
- **Risks / edge cases**:
  - `table` is printed after the loop; under AFL, if loop body never executes, `table` would be uninitialized (undefined behavior risk).
  - `assert(file)` aborts on open failure; acceptable for fuzz infra, but hard-stop behavior reduces diagnostic granularity.
  - Output status is based on last iteration only (`puts(table ? "OK" : "FAIL")`), not aggregate behavior.
- **Study notes**:
  - Confirm whether `xkb_compose_table_unref(NULL)` is guaranteed safe (current code calls unref regardless of parse success).
  - Consider clearer result handling per iteration if adapting from crash-only fuzzing to parser-quality testing.

