# Research: sources/desktop/gtk/testsuite/diff/diffreg.c

Source group: `group-010738-8f1ea2b07192`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/diff/README.md`
- **Purpose**: Documents provenance: this GTK testsuite diff code is adapted from OpenBSD BSD `diffreg.c`.
- **Important symbols/config**: No code symbols; key policy note is to keep patches potentially upstreamable to OpenBSD.
- **Dependencies**: External dependency is conceptual/process-level on OpenBSD source history.
- **Integration role**: Sets maintenance expectations for this subtree (port fidelity, legal provenance, upstream compatibility mindset).
- **Risks**:
  - Stated base revision in README (`rev 1.95`) may be stale versus current source header (`rev 1.96` in `diffreg.c`), which can confuse future rebases/audits.
- **Study notes**:
  - Treat this directory as a maintained fork, not a greenfield implementation.
  - When changing behavior, compare against OpenBSD first.

## `sources/desktop/gtk/testsuite/diff/diff.h`
- **Purpose**: Public interface for the testsuite diff engine.
- **Important symbols/config**:
  - Flags: `D_FOLDBLANKS`, `D_MINIMAL`, `D_PROTOTYPE`, `D_EXPANDTABS`, `D_IGNOREBLANKS`.
  - Status codes: `D_SAME`/`D_DIFFER`.
  - API: `int diffreg(const char *filename, GInputStream *file1, GInputStream *file2, GOutputStream *out, int flags);`
- **Dependencies**: GLib/GIO (`glib.h`, `gio/gio.h`), C-callable ABI guarded with `G_BEGIN_DECLS`.
- **Integration role**: Thin contract consumed by GTK tests or helpers that need unified diff output over streams rather than raw file paths.
- **Risks**:
  - Flag semantics are bitmask-driven; invalid combinations are not validated at API boundary.
  - Return code only indicates same/different, not rich error signaling.
- **Study notes**:
  - Behavior is controlled almost entirely through `flags`; understanding each flag’s downstream effect is key.

## `sources/desktop/gtk/testsuite/diff/diffreg.c`
- **Purpose**: Core diff algorithm and unified-diff rendering, ported/adapted from OpenBSD `diffreg.c` to GLib stream APIs.
- **Important symbols/config**:
  - Central state: `DiffOperation` (line tables, match vector `J`, seek indexes `ixold/ixnew`, context accumulation, output stream).
  - Pipeline: `files_differ` → `prepare` (line hashing) → `prune` (common prefix/suffix) → `sort/equiv/unsort` → `stone` (LCS candidate search) → `unravel` (build `J`) → `check` (verify hash matches + build offsets) → `output/change/dump_unified_vec`.
  - Formatting controls: `diff_context` (3), `FUNCTION_CONTEXT_SIZE` (55), `D_PROTOTYPE` function-name context, `D_EXPANDTABS`, whitespace flags.
  - Stream adaptation: `make_seekable_stream` clones non-seekable input into memory for random access.
- **Dependencies**:
  - GLib/GIO streams and memory utilities (`GInputStream`, `GOutputStream`, `GSeekable`, `g_malloc0_n`, `g_realloc_n`, `g_output_stream_vprintf`).
  - Standard C libs (`ctype`, `string`, etc.).
- **Integration role**:
  - Provides deterministic unified diff text for GTK testsuite comparisons, with optional whitespace/prototype behavior close to classic BSD/GNU diff expectations.
- **Risks**:
  - **Error strategy is fatal**: many failures call `g_error`, aborting process rather than returning error codes.
  - **Memory pressure**: non-seekable inputs are fully buffered in memory.
  - **Subtle comparison edge cases**: whitespace/newline handling in `check` is complex; one branch uses `if (d != '\n' && c != EOF)` (likely intended `d != EOF`), worth targeted review/testing.
  - **Large-file bounds**: size heuristic in `prepare` is approximate; correctness should hold, but performance/memory behavior may degrade on huge inputs.
- **Study notes**:
  - Read this as a classic Stone/LCS diff with hashing plus post-verification against collisions.
  - Distinguish “candidate generation” (`stone`) from “truth correction” (`check`) and “presentation” (`dump_unified_vec`).
  - For maintenance, keep OpenBSD parity in mind and isolate GTK/GLib-specific adaptations when patching.

