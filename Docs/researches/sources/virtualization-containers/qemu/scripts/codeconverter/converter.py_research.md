# Research: sources/virtualization-containers/qemu/scripts/codeconverter/converter.py

Source group: `group-036625-623198f92dbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/scripts/codeconverter/converter.py`

### Purpose
CLI entrypoint for QEMU’s `codeconverter` tooling. It loads target source files, validates requested pattern classes, runs patching passes, and emits results (in-place edits, diffs, or stdout). It also supports a metadata export mode for `TypeInfo` initializers.

### Important symbols / configuration
- `process_all_files(parser, args)`: core workflow.
  - Builds a `FileList` of `FileInfo` objects from `args.filenames`.
  - Loads file contents (`f.load()`).
  - `--table` mode: prints tab-separated table with `['filename', 'variable_name'] + TI_FIELDS` for each `TypeInfoVar`.
  - Validates pattern names from `--pattern` against `match_class_dict()` and `regexp` presence.
  - Runs transformations: `files.patch_content(max_passes=args.passes, class_names=classes)`.
  - Output behavior:
    - `--inplace`: write back to files.
    - `--diff`: print diffs.
    - default: print patched file content to stdout.
    - `--dry-run`: suppresses all patching output actions.
- `PATTERN_HELP`: generated help text from match classes with replacement rules.
- `main()`: argparse setup + logging level control:
  - `--passes` (`0` = unlimited, per help text)
  - `--pattern` (append, required)
  - `--inplace`, `--dry-run`, `--force`, `--diff`, `--debug`, `--verbose`, `--table`

### Dependencies
- Internal modules:
  - `codeconverter.patching`: `FileInfo`, `FileList`, `match_class_dict`
  - `codeconverter.qom_type_info`: `TI_FIELDS`, `TypeInfoVar`
  - `codeconverter.qom_macros` imported for side effects/registration (likely pattern registration)
- Standard libs: `argparse`, `logging`, `re`, `sys`, `os`/`os.path`, typing.

### Integration role
Acts as orchestrator between:
1. CLI/user intent (`argparse`),
2. pattern registry (`match_class_dict`),
3. file model/patch engine (`FileList`/`FileInfo`),
4. optional QOM type-info extraction (`TypeInfoVar`, `TI_FIELDS`).

It is the top-level script users invoke to run conversion rules over QEMU source files.

### Risks / edge cases
- `--pattern` is marked required even when `--table` is used; function returns early in table mode, but parser still enforces pattern input.
- `--passes 0` semantics depend on downstream `patch_content`; potential infinite/long loops if rules oscillate.
- In table mode, tab characters in values trigger assert (`assert all('\t' not in v ...)`), which can hard-fail.
- `--dry-run` currently skips all output, not just file mutation; may surprise users expecting preview.
- `sys.exit(1)` on invalid pattern names aborts whole batch.

### Study notes
- Inspect `codeconverter.patching` to confirm:
  - pass loop stop criteria,
  - safety behavior tied to `--force`,
  - diff/in-place precedence details.
- Inspect pattern class registration path (possibly via `codeconverter.qom_macros` import side effects).
- Check how `TypeInfoVar.get_raw_initializer_value()` handles missing/complex initializers and quoting/newline cleanup.

