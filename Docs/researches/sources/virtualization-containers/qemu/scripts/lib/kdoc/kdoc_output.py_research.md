# Research: sources/virtualization-containers/qemu/scripts/lib/kdoc/kdoc_output.py

Source group: `group-036630-d5d3598e18e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/scripts/lib/kdoc/kdoc_files.py`
- **Purpose:** High-level orchestration for multi-file kernel-doc extraction. `GlobSourceFiles` discovers source files (`.c`, `.h` by default), and `KernelFiles` parses docs/exports, caches results, and yields formatted output.
- **Important symbols/config:** `GlobSourceFiles.parse_files()`, `KernelFiles.parse_file()`, `process_export_file()`, `msg()`, `out_style` (`OutputFormat`), env inputs `KBUILD_VERBOSE`, `KCFLAGS`, `KDOC_WERROR`, `SRCTREE`.
- **Dependencies:** `KernelDoc` for parsing (`parse_kdoc`, `parse_export`), `OutputFormat` for rendering/filtering, Python `logging`, `argparse`, `os`, `re`.
- **Integration role:** Entry point tying filesystem traversal to parser output and formatter filtering. Maintains shared caches: `results`, `export_table`, `files`, `export_files`.
- **Risks/defects:** `self.config = argparse.Namespace` sets a class, not an instance (`Namespace()` expected); `KCFLAGS` `-Werror` regex includes suspicious trailing `/`; `KDOC_WERROR` assigned without bool normalization; potential `KeyError` in `msg()` when looking up `self.export_table[f]`; module docstring typo (“lernel-doc”).
- **Study notes:** Understand this file first when tracing runtime flow. Verify caching/filter assumptions before changing parser/formatter behavior.

### FILE: `sources/virtualization-containers/qemu/scripts/lib/kdoc/kdoc_item.py`
- **Purpose:** Lightweight data container (`KdocItem`) for parsed declarations/docs passed from parser to output modules.
- **Important symbols/config:** core fields `name`, `fname`, `type`, `declaration_start_line`; section/param stores (`sections`, `parameterlist`, `parameterdescs`, `parametertypes`); compatibility access via `other_stuff`, `get()`, `__getitem__()`.
- **Dependencies:** No external module dependency; consumed heavily by formatter/parser code.
- **Integration role:** Stable handoff object between `KernelDoc.output_declaration()` and `OutputFormat` subclasses.
- **Risks/defects:** `__init__` defines `sections_start_lines`, but `set_sections()` writes `section_start_lines` (singular) instead; naming mismatch suggests stale/unused attribute and potential confusion.
- **Study notes:** This class still carries legacy flexible payload (`other_stuff`), so typed structure is incomplete by design.

### FILE: `sources/virtualization-containers/qemu/scripts/lib/kdoc/kdoc_output.py`
- **Purpose:** Output/filter layer for parsed docs. `OutputFormat` is the virtual base; `RestFormat` and `ManFormat` implement concrete rendering.
- **Important symbols/config:** filter modes (`OUTPUT_ALL/INCLUDE/EXPORTED/INTERNAL`), `set_filter()`, `msg()`, `check_doc()`, `check_declaration()`, highlight regex tables, `RestFormat.out_*`, `ManFormat.out_*`.
- **Dependencies:** `KernelDoc` constants (`undescribed`), `type_param`, regex helpers from `kdoc_re.KernRe`, `datetime`, `os`.
- **Integration role:** Consumes `KdocItem` lists from parser and applies symbol/export/internal filtering to produce final text streams (ReST or man/troff).
- **Risks/defects:** `RestFormat.out_function()` uses `function_pointer.group(3)` though regex defines two groups; likely runtime failure on function-pointer params. `ManFormat.msg()` always appends `out_tail()` even when filtered output is empty, which can emit unexpected pages. Filter state (`nosymbol`) is only reset when provided, so stale state can persist across calls.
- **Study notes:** Filter semantics and side effects are central; read `check_doc/check_declaration` before touching include/export behavior.

### FILE: `sources/virtualization-containers/qemu/scripts/lib/kdoc/kdoc_parser.py`
- **Purpose:** Core kernel-doc parser using a line-oriented state machine to extract doc comments, declarations, params/sections, and exported symbols from C-like sources.
- **Important symbols/config:** parser states (`state.*`), `KernelEntry` accumulation buffers, regex suite (`doc_*`, `export_*`), transforms (`struct_xforms`, `function_xforms`), declaration dump methods (`dump_function`, `dump_struct`, `dump_enum`, `dump_typedef`), `parse_kdoc()`.
- **Dependencies:** `kdoc_re` (`KernRe`, `NestedMatch`), `KdocItem`, `re`, `sys`, logging through `config`.
- **Integration role:** Produces canonical parsed entries and export symbol sets consumed by `KernelFiles` and output formatters.
- **Risks/defects:** In `dump_declaration()` fallback branch calls `self.emit_message(...)` (method does not exist; should be `emit_msg`), which would crash if hit. Parsing relies on many regex heuristics; edge C syntax may be misparsed silently. State transitions are complex; warning emission is deferred and context-sensitive.
- **Study notes:** Best studied in order: `parse_kdoc()` loop -> state handlers -> `dump_*` finalizers. Transforms are critical for understanding why raw C tokens become documentation members.

### FILE: `sources/virtualization-containers/qemu/scripts/lib/kdoc/kdoc_re.py`
- **Purpose:** Regex utility layer: `KernRe` wrapper with optional caching and `NestedMatch` for delimiter-balanced substitutions not possible with standard `re` alone.
- **Important symbols/config:** global `re_cache`, `KernRe.match/search/sub/group`, `NestedMatch._search()/sub()/search()`, delimiter maps.
- **Dependencies:** Python `re` only.
- **Integration role:** Foundational helper used throughout parser/output modules for consistent regex handling and special nested macro rewriting (e.g., `STRUCT_GROUP(...)`-style patterns).
- **Risks/defects:** Cache key ignores flags (`re_cache[string]`), so same pattern with different flags can reuse wrong compiled regex. `NestedMatch.sub()` `count` check is inverted (`count >= n`) and can stop too early when `count > 1`. `line[pos]` access may raise `IndexError` when match ends at string end.
- **Study notes:** If parser behavior looks inconsistent across patterns/flags, inspect this file first; small helper bugs can cascade widely.

