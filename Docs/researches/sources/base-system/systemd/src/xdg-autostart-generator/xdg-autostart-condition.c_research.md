# Research: sources/base-system/systemd/src/xdg-autostart-generator/xdg-autostart-condition.c

Source group: `group-008895-d71fe1371618`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/xdg-autostart-generator/fuzz-xdg-desktop.c`
- Purpose: libFuzzer entrypoint for `.desktop` parsing + unit generation path; stress-tests parser and generator with arbitrary input.
- Important symbols/config:
  - `LLVMFuzzerTestOneInput()`
  - Size guard `outside_size_range(size, 0, 65536)`
  - Temporary file/dir lifecycle via `_cleanup_` helpers.
  - Calls `xdg_autostart_service_parse_desktop()` and `xdg_autostart_service_generate_unit()`.
- Dependencies: `fd-util`, `tmpfile-util`, `rm-rf`, `fuzz.h`, `xdg-autostart-service`.
- Integration role: fuzz target linked against generator object (`meson.build` fuzz template) to catch parser/formatting crashes and memory issues.
- Risks:
  - Uses `assert_se` heavily, so malformed behavior can hard-abort quickly (intended for fuzzing, but can reduce multi-path exploration after fatal asserts).
  - Writes untrusted bytes directly to temp file; correctness depends on parser robustness.
- Study notes: good entry to understand parser invariants and expected non-crashing behavior under random inputs.

### FILE: `sources/base-system/systemd/src/xdg-autostart-generator/fuzz-xdg-desktop.options`
- Purpose: libFuzzer runtime options for this target.
- Important symbols/config: `max_len = 65536` aligns with in-code size check.
- Dependencies: consumed by fuzzing infrastructure, not runtime generator logic.
- Integration role: bounds fuzz corpus input length and keeps target behavior consistent with source guard.
- Risks: larger semantic inputs beyond 64 KiB are intentionally out of scope.
- Study notes: confirms intended fuzz envelope and should stay synchronized with `outside_size_range()`.

### FILE: `sources/base-system/systemd/src/xdg-autostart-generator/meson.build`
- Purpose: build wiring for xdg-autostart generator components.
- Important symbols/config:
  - Feature gate: `ENABLE_XDG_AUTOSTART`
  - Targets:
    - `systemd-xdg-autostart-generator` (main generator binary)
    - `systemd-xdg-autostart-condition` (ExecCondition helper)
    - `test-xdg-autostart`
    - `fuzz-xdg-desktop`
- Dependencies: Meson templates (`executable_template`, `libexec_template`, `test_template`, `fuzz_template`), shared object extraction from generator sources.
- Integration role: ties production binary, helper binary, test, and fuzz into one module build graph.
- Risks: if feature flag disabled, entire subtree skipped (`subdir_done()`), so tests/fuzz for this area also disappear.
- Study notes: useful map of deliverables and where logic is expected to be linked/reused.

### FILE: `sources/base-system/systemd/src/xdg-autostart-generator/test-xdg-autostart.c`
- Purpose: unit tests for name translation, Exec formatting, and desktop file parsing behavior.
- Important symbols/config:
  - `TEST(translate_name)` validates `.desktop` -> unit-name escaping.
  - `TEST(xdg_format_exec_start)` covers stripping known `%` tokens, escaping unknown `%`, quoting, and `~` expansion behavior.
  - `TEST(xdg_desktop_parse)` validates parser handling of whitespace, duplicate keys, escaped `;`, and `Hidden`.
- Dependencies: `xdg-autostart-service` APIs, `tests.h` framework, strv/string/user/tmp helpers.
- Integration role: codifies compatibility/behavioral contract for parser and Exec normalization.
- Risks:
  - Focused cases; may not cover full edge-space of escaped values or locale/translation-key interactions.
  - Uses host home dir (`get_home_dir`) so environment can affect expected expansion strings (handled dynamically in test).
- Study notes: fastest place to learn intended semantics before reading full parser implementation.

### FILE: `sources/base-system/systemd/src/xdg-autostart-generator/xdg-autostart-condition.c`
- Purpose: helper executable for `ExecCondition=` to evaluate `OnlyShowIn` / `NotShowIn` against `XDG_CURRENT_DESKTOP`.
- Important symbols/config:
  - `run(argc, argv)` expects exactly 2 colon-separated sets (`argv[1]`, `argv[2]`).
  - Desktop list split from env var by `:`.
  - Decision order: for each current desktop token, allow on `only_show_in` match, deny on `not_show_in` match, fallback deny if `only_show_in` non-empty.
- Dependencies: `strv` utilities, `log`, `main-func`.
- Integration role: generated units call this binary to implement matching logic too complex for plain `ConditionEnvironment=`.
- Risks:
  - Exit semantics depend on ordering in `XDG_CURRENT_DESKTOP`.
  - Colon-separated encoding assumes no escaped `:` in values.
- Study notes: key to understanding runtime filtering behavior after unit generation.

### FILE: `sources/base-system/systemd/src/xdg-autostart-generator/xdg-autostart-generator.c`
- Purpose: generator main flow: discover XDG autostart desktop files, parse them, deduplicate, generate user units.
- Important symbols/config:
  - `xdg_base_dirs()` resolves config/data dirs from env or defaults (`/etc/xdg`, `/usr/local/share`, `/usr/share`).
  - `enumerate_xdg_autostart()` scans user + system autostart dirs, keeps first-seen unit-name key in hashmap.
  - `run(dest, ..., dest_late)` creates hashmap and emits units to `dest_late`.
- Dependencies: generator framework, directory/stat/path helpers, hashmap, strv, parser/generator service API.
- Integration role: top-level systemd generator executed at session startup stage to synthesize autostart units.
- Risks:
  - Dedup by translated unit name means later directories are masked even if content differs.
  - Parser failure yields hidden service object (from service parser behavior), preserving masking but potentially hiding recoverable entries.
- Study notes: clarifies precedence and masking model across XDG directories.

### FILE: `sources/base-system/systemd/src/xdg-autostart-generator/xdg-autostart-service.c`
- Purpose: core library for `.desktop` parsing, normalization, and systemd unit emission.
- Important symbols/config:
  - Memory lifecycle: `xdg_autostart_service_free`.
  - Name mapping: `xdg_autostart_service_translate_name`.
  - Parser callbacks:
    - `xdg_config_parse_string`, `xdg_config_parse_bool`, `xdg_config_parse_strv`
    - `xdg_unescape_string` supports `\s \n \t \r \\ \;`
    - Duplicate key handling logs warning and keeps first value.
    - Ignores translation-suffixed keys via `xdg_config_item_table_lookup` (`[...]`).
  - Parse entry: `xdg_autostart_service_parse_desktop` with relaxed parse flags.
  - Exec normalization: `xdg_autostart_format_exec_start`
    - tokenizes, resolves executable path, strips standardized `%` fields, escapes unknown `%`, KDE-style `~` expansion.
  - Unit generation: `xdg_autostart_service_generate_unit`
    - filters `hidden`, `systemd_skip`, non-`Application`, missing `Exec`, failing `TryExec`
    - emits `ExecCondition` for show-in rules and desktop-specific condition binaries
    - links unit into `xdg-desktop-autostart.target`.
- Dependencies: config parser, escaping/parsing libs, executable lookup, unit/generator helpers, user/path utilities.
- Integration role: shared engine used by generator, tests, and fuzz target.
- Risks:
  - Behavior intentionally diverges from strict spec in some compatibility areas (`~` expansion, single-quote tolerance via tokenizer mode).
  - Unknown escape sequences in some contexts can suppress value parsing.
  - `%` handling assumes placeholders are whole arguments, not embedded substrings.
- Study notes: this is the main semantic source; test file maps directly to many branches here.

### FILE: `sources/base-system/systemd/src/xdg-autostart-generator/xdg-autostart-service.h`
- Purpose: public interface and data model for autostart service parsing/generation.
- Important symbols/config:
  - `XdgAutostartService` fields mirror relevant desktop entry keys + generator control flags (`hidden`, `systemd_skip`).
  - API:
    - `xdg_autostart_service_translate_name`
    - `xdg_autostart_format_exec_start`
    - `xdg_autostart_service_parse_desktop`
    - `xdg_autostart_service_generate_unit`
- Dependencies: `shared-forward.h`, cleanup macro support.
- Integration role: contract between generator main, tests, and fuzz harness.
- Risks: struct is mutable and field-based; callers must respect ownership/lifetime and semantic expectations (e.g., `name` must be set before generation in some call paths).
- Study notes: good schema reference before tracing parser table in `.c`.

