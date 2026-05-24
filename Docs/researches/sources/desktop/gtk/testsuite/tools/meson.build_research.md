# Research: sources/desktop/gtk/testsuite/tools/meson.build

Source group: `group-010800-74f488c8f0d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/testsuite/tools/meson.build`

**Purpose**
- Defines Meson test wiring for GTK “tools” tests, mostly around `gtk4-builder-tool` transformations/validation and `gtk4-query-settings`.
- Expands declarative test matrices (`builder_tool_tests`) into concrete Meson `test()` entries.

**Important symbols/configuration**
- `run_command = find_program('run-command', dirs: meson.current_source_dir())`: custom Python harness used by every test.
- `builder_tool_tests`: table-driven test spec with:
  - `name` (suite prefix),
  - `executable` (`gtk4_builder_tool` or `gtk4_query_settings`),
  - `command` template (`@0@` executable, `@1@` input file),
  - `inputdir`/`outputdir`,
  - `tests` list (case IDs mapping to `*.ui` and expected outputs).
- Nested `foreach` generates test names like `"simplify test1"`.
- `test(..., protocol: 'exitcode', suite: 'tools')`: pass/fail is purely process exit status.
- Test env is forced for determinism:
  - `GTK_A11Y=test`
  - `GSETTINGS_BACKEND=memory`
  - `GDK_DEBUG=default-settings,no-portals`

**Dependencies**
- Meson functions/features (`find_program`, `get_variable`, `test`, `foreach`).
- Build-time variables from elsewhere: `gtk4_builder_tool`, `gtk4_query_settings`.
- Local script `testsuite/tools/run-command`.
- Input fixtures under source tree and generated outputs under build tree.

**Integration role**
- Acts as orchestration glue between GTK tool executables, fixture directories, and the diffing harness.
- Centralizes coverage across multiple subcommands (`simplify`, `simplify --3to4`, `validate --deprecations`, `enumerate --callbacks`, settings query).

**Risks / fragility**
- Uses shell command strings passed through harness (`shell=True` downstream), increasing quoting/escaping sensitivity.
- Assumes naming convention `<test>.ui` and matching expected/error files; mismatch silently shifts failure mode to harness behavior.
- Determinism depends on env overrides; any missing override could cause host-dependent outputs.

**Study notes**
- Start with this file to understand full test surface and fixture layout.
- Then inspect `run-command` to see actual comparison semantics and artifact generation.

---

### FILE: `sources/desktop/gtk/testsuite/tools/run-command`

**Purpose**
- Executes a command for one test case, compares stdout/stderr against expected files, and writes diff artifacts on mismatch.

**Important symbols/configuration**
- `run_command(command, name, inputdir, resultsdir)`:
  - Runs command via `subprocess.run(..., shell=True, capture_output=True, text=True)`.
  - Reads expected stdout from `Path(inputdir) / (name + '.expected')`.
  - Intended diff outputs:
    - stdout diff: `<resultsdir>/<name>.diff`
    - stderr diff vs `<resultsdir>/<name>.errors`: `<name>.errors.diff`
    - failure captures: `<name>.out`, `<name>.ref`
- CLI contract: exactly 4 args (`COMMAND NAME INPUTDIR OUTPUTDIR`).

**Dependencies**
- Python stdlib only: `pathlib`, `sys`, `subprocess`, `difflib` (plus unused `os` import).
- File naming conventions shared with Meson-generated args.

**Integration role**
- This is the executable invoked by Meson `test()` entries; it is the pass/fail authority through exit code.
- Bridges raw tool output and fixture-based regression checks.

**Risks / defects**
- Critical logic break: after printing expected lines, script calls `sys.exit(0)` unconditionally before any diffing.
  - Effect: tests always pass (unless argument parsing fails), and no `.diff`/`.out` artifacts are produced.
- `shell=True` introduces command injection/escaping risk if command content is not strictly controlled.
- `ret.returncode` is ignored; failures are only inferred via output diffs (and currently bypassed by early exit).
- `expected_errors` fallback is `''` (string), not list, causing type inconsistency for diff input.
- Reads expected file without context manager; files may remain open until GC.

**Study notes**
- First fix candidate for trustworthy test results is removing the unconditional early `sys.exit(0)`.
- After that, validate intended stderr baseline location (`resultsdir/<name>.errors`) versus source fixture location expectations.

