# Research: sources/input/xkeyboard-config/rules/generator/compatibility.py

Source group: `group-022851-6922c2a01570`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/rules/generator/__init__.py`
- **Purpose**: High-level generation entrypoints for rules text and compat symbols files.
- **Important symbols/config**:
  - `generate_rules(...)`: parses template, loads `base.xml` registries, computes static option map by section, loads compat mappings, renders final rules, normalizes via `RulesFile.render(...)`.
  - `SymbolsFile`: `(path, content)` payload for write stage.
  - `generate_symbols(destination)`: appends compat `partial xkb_symbols` aliases per symbols file after collision checks.
  - `SYMBOLS_TEMPLATE`: fixed alias->target stanza.
- **Dependencies**: `Template`, `Registry`, `Section`, `CompatMappings`, `RulesFile`, plus `ROOT/RULES/SYMBOLS` paths from `compatibility.py`.
- **Integration role**: Core orchestration layer used by CLI (`__main__.py`) and likely build tooling (Meson) to materialize generated artifacts.
- **Risks**:
  - Collision scan strips `//` comments only; unusual formatting may evade regex match.
  - Full-file read/append model can be costly for very large symbols files.
  - Compat behavior depends heavily on `skip_if_source_file_exists` semantics in mapping loader.
- **Study notes**: This file is the best starting point for end-to-end flow; follow into `options.py` and `compatibility.py` for filtering logic.

## `sources/input/xkeyboard-config/rules/generator/__main__.py`
- **Purpose**: CLI wrapper exposing two subcommands: `rules` and `symbols`.
- **Important symbols/config**:
  - `rules` args: template file, `--ruleset {base,evdev}`, `--compat`, `--version`, `--debug`, `--output`.
  - `symbols` args: destination directory, `--dry-run`.
  - `run_generate_symbols` prints generated filenames to stdout (for Meson path collection).
- **Dependencies**: imports `generate_rules`, `generate_symbols`, and `Version.parse`.
- **Integration role**: Build-time executable interface; bridges generator library code and filesystem/output streams.
- **Risks**:
  - No explicit guard if no subcommand is provided (`args.func` may be missing).
  - `--output` is not required; behavior depends on argparse/default stream handling.
- **Study notes**: Useful for reproducing generation locally and understanding build invocation contract.

## `sources/input/xkeyboard-config/rules/generator/compatibility.py`
- **Purpose**: Parse and load compatibility mapping lists for layout/variant/vendor aliasing.
- **Important symbols/config**:
  - Path constants: `ROOT`, `RULES`, `SYMBOLS` with startup assertions.
  - `Layout`: parsed form of `layout(variant)` plus `model` and `symbols_prefix`; custom ordering handles wildcards and missing variants.
  - `CompatSymbolsMapping.parse(...)`: supports normal 2/4-field formats and vendor-specific 4-field format.
  - `CompatMappings.load(...)`: conditionally loads/sorts mappings; filters by source-symbol-file existence policy.
- **Dependencies**: `re`, `Path`, dataclasses, and symbols directory contents.
- **Integration role**: Shared mapping backend for both rule generation and compat symbol synthesis.
- **Risks**:
  - Filtering function naming is confusing (`layout` arg is actually a mapping).
  - Subtle wildcard ordering impacts deterministic output; changes can reorder generated files/rules.
  - Parsing is strict; malformed mapping lines fail hard.
- **Study notes**: Verify intended semantics of `skip_if_source_file_exists` before changing filters.

## `sources/input/xkeyboard-config/rules/generator/options.py`
- **Purpose**: Resolve XML registry options to actual KcCGST directives per XKB section.
- **Important symbols/config**:
  - `Section` (`keycodes`, `compatibility`, `geometry`, `symbols`, `types`) with `parse`.
  - `Section.get_options(...)`: loads registry options, skips options already explicitly defined in parsed rules, resolves filesystem targets, filters by section.
  - `Option.resolve(...)`: checks normal and `*_vndr` paths, follows symlinks, scans files for matching `xkb_<section> "<name>"` headers.
  - Adds `("custom:types", "custom")` sentinel for `types`.
- **Dependencies**: `RulesFile/RulesSet/MLVO` parser types, `Registry`, filesystem under XKB root.
- **Integration role**: Supplies template context (`options`) used to emit section-specific option rules.
- **Risks**:
  - File scanning is line-based substring match; false positives possible in comments/strings.
  - Assertions used for runtime validity; may crash generation instead of graceful diagnostics.
  - Potentially expensive: many option-file opens across sections.
- **Study notes**: If option output is wrong/missing, inspect `find_options_to_skip` and `Option.resolve` first.

## `sources/input/xkeyboard-config/rules/generator/parser.py`
- **Purpose**: Parser/serializer for XKB rules DSL (includes groups, headers, rulesets, comments, blank lines).
- **Important symbols/config**:
  - Enums: `Version`, `MLVO`, `LayoutRange`, `KcCGST`.
  - `Rule`: parses `mlvo = section` lines and rewrites `%i` placeholders via numeric layout index.
  - `RulesSet`: parses `! ... = <kccgst>` headers, expands layout ranges for V2, pretty-prints with tab alignment.
  - `RulesFile.parse/serialize/render`: streaming parser and normalized serializer with spacing/blank-line rules.
  - `Group` supports wrapped serialization and optional description/comment handling.
- **Dependencies**: regex-heavy parsing + dataclasses.
- **Integration role**: Canonical normalization engine for generated rules output.
- **Risks**:
  - Strict parser: minor format deviations raise exceptions.
  - `Include.serialize` appears malformed (`! include "<file>\n"`), likely quote/newline bug risk.
  - Comment and continuation-line handling is intricate; edge cases can shift diagnostics.
- **Study notes**: This is the highest-leverage file for format behavior and output diffs across versions.

## `sources/input/xkeyboard-config/rules/generator/registry.py`
- **Purpose**: Load option names from registry XML files.
- **Important symbols/config**:
  - `Registry.load(path)`: currently only fills `options`; `groups` is TODO/empty.
  - XML helpers: `fetch_subelement`, `fetch_text`, `fetch_name` (expects one `configItem/name`).
- **Dependencies**: `xml.etree.ElementTree`, `Path`, `Group` type import.
- **Integration role**: Feeds option universe into `options.py` resolution pipeline.
- **Risks**:
  - Minimal validation: missing/multiple elements can assert/fail.
  - `groups` not implemented; any future group-dependent logic is currently unsupported.
- **Study notes**: Keep in mind this module intentionally provides a narrow slice (options only) today.

## `sources/input/xkeyboard-config/rules/generator/template.py`
- **Purpose**: Minimal template engine compiling template text into a Python generator function and executing it.
- **Important symbols/config**:
  - `Template.parse(...)`: converts `#`-prefixed control lines into Python, literal lines into `yield f"...";` builds AST and enforces allowlist.
  - Security gates:
    - `SAFE_NODES` AST allowlist.
    - Attribute/subscript restrictions against private (`_...`) access.
    - Call restriction to `.items()` and safe builtins (`range`).
    - Simple f-string expression checks.
  - `render(**kwargs)`: executes generated function with restricted `__builtins__`.
  - Built-in `test_basic()` includes attack-pattern regression checks.
- **Dependencies**: `ast`, `exec`, regex/textwrap/dataclasses.
- **Integration role**: Rendering core for rules templates in `generate_rules`.
- **Risks**:
  - Explicitly “unsafe” by design; sandbox is heuristic, not formal.
  - Any extension to allowed nodes/calls can widen attack surface.
  - Runtime `exec` failures surface late (template parse/render time).
- **Study notes**: Security-sensitive; changes should include adversarial tests mirroring `test_basic()` patterns.

