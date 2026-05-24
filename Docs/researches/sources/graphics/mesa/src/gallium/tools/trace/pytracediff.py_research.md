# Research: sources/graphics/mesa/src/gallium/tools/trace/pytracediff.py

Source group: `group-021349-63ef85159f4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/tools/trace/README.txt`
- **Purpose:** User-facing workflow doc for Gallium trace tooling: capture (`GALLIUM_TRACE`), dump (`dump.py`), snapshot draw-state (`dump_state.py`), and compare state (`diff_state.py`).
- **Important config:** `GALLIUM_TRACE=foo.gtrace`; `.gtrace` naming convention to avoid `.trace` confusion with apitrace.
- **Integration role:** Defines the intended debugging loop for frontend regressions: good/bad trace → JSON state at target draw → diff.
- **Risk/limits:** Explicitly states state is reconstructed from call sequence only; dynamic GPU outputs (e.g., rendered textures) are not represented.
- **Study notes:** Treat this as the contract for expected tool behavior and CLI entrypoints.

## `sources/graphics/mesa/src/gallium/tools/trace/TODO.txt`
- **Purpose:** Small backlog for `dump_state` quality.
- **Important items:** Track more state (constant buffers) and reorganize output by pipeline stage.
- **Integration role:** Signals known incompleteness of current state model and output structure.
- **Risk:** Existing comparisons may miss regressions tied to untracked state.
- **Study notes:** Use this as a checklist when validating whether a suspected regression can be detected by current JSON dumps.

## `sources/graphics/mesa/src/gallium/tools/trace/diff_state.py`
- **Purpose:** Structural JSON differ for dumped Gallium state files, with float tolerance and multiline-string diff support.
- **Important symbols/config:**
  - `strip_object_hook`: removes `__class__`/dunder-like metadata (and can drop whole objects with `__class__`).
  - `Comparer(ignore_added=False, tolerance=2**-24)`: recursive equality with relative float tolerance.
  - `Differ`: prints only differing subtrees and `a -> b` replacements.
  - `load(..., strip_images=True, strip_comments=True)`: supports non-standard `//` JSON comments and image/dunder stripping.
  - CLI `-k/--keep-images`: disables stripping image-like embedded objects.
- **Dependencies:** `json`, `argparse`, `re`, `difflib`, `sys`; no Mesa C bindings.
- **Integration role:** Post-processing comparator for `dump_state.py` output in regression triage.
- **Risks:**
  - `strip_object_hook` deletes keys while iterating `obj.keys()`, which can raise runtime errors in Python 3.
  - Float tolerance is fixed/global; may hide small-but-important differences or over-report depending on domain.
  - `ignore_added` behavior is wired in classes but not exposed via CLI.
- **Study notes:** Verify behavior on representative dumps with/without `-k`; review dunder stripping assumptions before relying on image/state fidelity.

## `sources/graphics/mesa/src/gallium/tools/trace/dump.py`
- **Purpose:** Thin executable wrapper around parser mainline dump flow.
- **Important symbols:** `from parse import *`; `Main().main()` entrypoint.
- **Dependencies:** Entire behavior delegated to `parse.py` (`Main`, options, formatter, parser).
- **Integration role:** Default “trace text dump” command referenced by docs and shell wrappers.
- **Risk:** Any change in `parse.Main` directly alters `dump.py` behavior; no local safeguards.
- **Study notes:** Real logic is in `parse.py`; this file is mostly a stable CLI alias.

## `sources/graphics/mesa/src/gallium/tools/trace/dump_state.py`
- **Purpose:** Interprets Gallium trace calls into a reconstructed pipeline/context state and emits JSON at a selected call/draw.
- **Important symbols/config:**
  - `serialize`: custom JSON serializer for blobs/struct-like objects.
  - `Struct`: lightweight object with `__json__`.
  - `Translator(model.Visitor)`: converts parsed AST nodes to Python values/objects.
  - Dispatch model: `Global`, `Screen`, `Context`, `Transfer`.
  - `Context._state`: central mutable state (shaders, samplers/views, buffers, FB, draw data, etc.).
  - Draw trigger: `-c/--call`, `-d/--draw`; exits immediately after `_dump_state()`.
  - `Interpreter(parser.SimpleTraceDumper)`: replays calls via method dispatch and pointer object table.
- **Dependencies:** Internal modules `model`, `format`, `parse`; stdlib `copy`, `json`, `struct`, `argparse`, `re`, etc.
- **Integration role:** Core “state snapshot” engine used before `diff_state.py`; key piece for frontend regression isolation.
- **Risks:**
  - Many methods are stubs (`pass`), so replay is partial by design.
  - Heavy reliance on `assert` for invariants can abort on imperfect traces.
  - Vertex unpacking supports only a fixed format map; unknown formats will fail.
  - Some API handling is simplified/deprecated-path-based; non-zero starts and newer patterns may be under-modeled.
- **Study notes:** Most value comes from normalization logic (removing irrelevant variance) and deterministic snapshotting, but completeness is intentionally limited.

## `sources/graphics/mesa/src/gallium/tools/trace/format.py`
- **Purpose:** Output formatting abstraction for plain, ANSI, and Windows console modes.
- **Important symbols/config:**
  - `Formatter`: base writer.
  - `AnsiFormatter`, `WindowsConsoleFormatter`: colorized output implementations.
  - `DefaultFormatter(stream)`: platform switch (`linux/cygwin`→ANSI, `win32`→Win console, else plain).
- **Dependencies:** `sys`, and `ctypes` lazily on Windows.
- **Integration role:** Used by parser dump flows (`parse.py`, `dump_state.py` verbose path) to render calls consistently.
- **Risks:** Platform checks are coarse; nonstandard terminals may get suboptimal formatting.
- **Study notes:** Pure presentation layer; no parsing/semantic effects.

## `sources/graphics/mesa/src/gallium/tools/trace/model.py`
- **Purpose:** Trace AST/data model and pretty-printer infrastructure.
- **Important symbols/config:**
  - Node types: `Literal`, `Blob`, `NamedConstant`, `Array`, `Struct`, `Pointer`.
  - Call graph types: `Call`, `Trace`.
  - `TraceStateData`: pointer naming/type bookkeeping.
  - `Pointer`: assigns stable symbolic names by observed parameter role.
  - `PrettyPrinter`: canonical text rendering of nodes/calls.
  - `ModelOptions`: shared flags (`plain`, `suppress_variants`, `named_ptrs`, `method_only`).
- **Dependencies:** `format` plus stdlib (`binascii`, `io.StringIO`).
- **Integration role:** Shared foundation for parsing, dumping, and diff tools (`parse.py`, `pytracediff.py`, etc.).
- **Risks:** `Call.__eq__` compares only cached hash value (possible collision-based false equality).
- **Study notes:** Understanding pointer naming logic is key for readable diffs with `--named`.

## `sources/graphics/mesa/src/gallium/tools/trace/parse.py`
- **Purpose:** XML trace tokenizer/parser plus common CLI framework for trace tools.
- **Important symbols/config:**
  - `XmlTokenizer` (Expat-backed incremental token stream).
  - `XmlParser` primitives (`element_start/end`, `character_data`).
  - `TraceParser`: builds `Call` objects and typed AST nodes from XML.
  - `SimpleTraceDumper` / `TraceDumper`: output handlers using `PrettyPrinter`.
  - `ParseOptions`, `Main`: shared argument parsing and compressed-file support (`.gz`, `.bz2`).
  - `trace_ignore_calls` + `-I/--ignore-junk`: filters high-volume nonessential calls.
- **Dependencies:** `xml.parsers.expat`, `argparse`, internal `format`, `model`.
- **Integration role:** Central parser backbone used by `dump.py`, `dump_state.py`, and `pytracediff.py`.
- **Risks:**
  - `parse_bool` converts to `int`, not Python `bool`.
  - Parser tolerates some malformed endings (`XML_ERROR_NO_ELEMENTS` code path), which may mask input issues.
  - Nested `<call>` entries are explicitly ignored in parent call parsing.
- **Study notes:** This is the core file to study first for trace schema and flow control.

## `sources/graphics/mesa/src/gallium/tools/trace/pytracediff.py`
- **Purpose:** Python-native side-by-side diff viewer for two Gallium XML traces using sequence matching on parsed `Call` objects.
- **Important symbols/config:**
  - `PKKTraceParser`: stores full call stack.
  - `PKKPrettyPrinter`: line-oriented pretty-printer tailored for column diff.
  - `difflib.SequenceMatcher(lambda x: x.is_junk, ... , autojunk=False)`.
  - CLI options: suppress variants/common, named pointers, method-only, ignore junk, output width, plain mode.
  - Optional pager integration: pipes output to `less -S -R` on TTY.
- **Dependencies:** `parse.py`/model classes, `difflib`, `argparse`, `subprocess`, terminal/signal utilities.
- **Integration role:** Higher-level alternative to `tracediff.sh`; compares semantic call sequences rather than raw text only.
- **Risks:**
  - Equality semantics inherit `Call.__eq__` hash-only comparison from `model.py`.
  - Large traces can be memory-heavy (stores both full call stacks).
  - ANSI/pager behavior depends on runtime terminal capabilities.
- **Study notes:** Useful when order/structure drift matters; complements state-level diff (`diff_state.py`).

## `sources/graphics/mesa/src/gallium/tools/trace/tracediff.sh`
- **Purpose:** Shell wrapper to compare two traces by dumping normalized text and diffing via `sdiff` or `meld`.
- **Important symbols/config:**
  - `TRACEDUMP` env override (defaults to local `dump.py`).
  - `strip_dump`: runs `dump.py --plain --suppress --ignore-junk` plus `sed` formatting tweaks.
  - Flags forwarding: `-N/-M` to dump; `-d` to `sdiff`; `-m` for Meld mode.
  - Uses FIFOs for streaming into `sdiff`; tempdir cleanup via trap.
- **Dependencies:** `bash`, `python3`, `sed`, `sdiff`, `less`, `mkfifo`, optionally `meld`, `tput`.
- **Integration role:** Legacy/portable workflow glue for human diff review without Python-side sequence engine.
- **Risks:**
  - External tool dependency surface is wide; missing `meld`/terminal quirks can break UX.
  - `sed`-based formatting is heuristic and may reshape output unexpectedly.
  - Uses terminal width from `tput cols`; non-interactive contexts may behave poorly.
- **Study notes:** Good quick path for textual diffs; for deeper semantic alignment prefer `pytracediff.py`.

