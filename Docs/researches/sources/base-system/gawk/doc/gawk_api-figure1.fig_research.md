# Research: sources/base-system/gawk/doc/gawk_api-figure1.fig

Source group: `group-002122-e1d8ceed5776`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/doc/awkcard.in`
- **Purpose:** Source `troff` manuscript for the AWK reference card; documents POSIX awk plus `gawk`/`mawk`/One True Awk differences in compact form.
- **Important symbols/configuration:** Heavy use of macros (`.ds`, `.de`) for product names/colors/fonts and section framing (`.ES`, `.EB`, `.BT`, `.SL`, `.TD`). Uses semantic color tags (`\*(CB`, `\*(CL`, `\*(CR`, `\*(CD`) to mark GNU-only/common/deprecated/POSIX features.
- **Dependencies:** Includes `SRCDIR/ad.block`; assumes macro/font/color definitions from sibling doc assets (e.g., `cardfonts`, `colors`) and a formatter pipeline with `troff`/PostScript support.
- **Integration role:** Canonical quick-reference artifact feeding generated printable/reference outputs; mirrors many topics from full manual/man page but optimized for at-a-glance usage.
- **Risks:** Drift risk vs `gawk.1`/Texinfo manual; formatter portability risk due to custom macros and color escapes; typo-level doc regressions are easy in very long monolithic files.
- **Study notes:** Treat this as a structured data source for feature inventory by section (options, vars, functions, I/O semantics, extensions), including extension boundaries and portability warnings.

## `sources/base-system/gawk/doc/awkforai.txt`
- **Purpose:** Maintainer note explaining why an older teaching article was removed from distribution.
- **Important symbols/configuration:** Contains date stamp, provenance, copyright uncertainty rationale, and two external references (WUSTL draft + ACM final).
- **Dependencies:** No code/runtime dependency; documentation-history metadata only.
- **Integration role:** Preserves project decision context for removed content and points readers to external sources.
- **Risks:** URLs may rot; content is historical and not guaranteed current.
- **Study notes:** Use as archival context, not technical spec.

## `sources/base-system/gawk/doc/bc_notes`
- **Purpose:** Internal design notes for gawk bytecode/VM instruction model, instruction struct layout, list-building, runtime stack behavior, and debugger relation.
- **Important symbols/configuration:**  
  `OPCODE` enum (`Op_*`), `INSTRUCTION` struct with unions `d`/`x`, macro aliases (`memory`, `target_jmp`, `func_body`, `exec_count`, etc.), list ops (`list_create`, `list_append`, `list_merge`), stack growth rule (blocks of 256 `NODE`s), debugger flag mention (`-DBCDEBUG`).
- **Dependencies:** Refers to core runtime/compiler internals (`eval.c`, `NODE`, parser/list builder, dgawk debugger).
- **Integration role:** Bridge document between parser output and VM execution model; useful for profiling/debugging and extension of opcodes.
- **Risks:** Explicitly informal (“I think” appears), likely stale vs current code; can mislead if treated as authoritative without source verification.
- **Study notes:** Cross-check every opcode/macro against current headers/sources before implementation work.

## `sources/base-system/gawk/doc/cardfonts`
- **Purpose:** Central font string definitions for the AWK reference card.
- **Important symbols/configuration:** Defines `FR/FI/FC` inline switches and named families (`RN`, `IN`, `CN`), plus `AM` book reference string.
- **Dependencies:** Consumed by `awkcard.in` macro expansions.
- **Integration role:** Separates style from content for consistent card typography.
- **Risks:** Old font assumptions (`Courier Bold`, `Times`) may render differently across systems.
- **Study notes:** Safe customization point when changing card typography without touching core content.

## `sources/base-system/gawk/doc/colors`
- **Purpose:** Central color string definitions for reference card semantic highlighting.
- **Important symbols/configuration:** Defines `CR/CG/CL/CB/CD/CX` via PostScript `setcmykcolor` escapes.
- **Dependencies:** Consumed by `awkcard.in`; requires formatter honoring `\X'ps: exec ...'`.
- **Integration role:** Encodes meaning-by-color (extension class, deprecation, etc.) used throughout card.
- **Risks:** Output-device dependence; poor fallback on non-PostScript or monochrome pipelines.
- **Study notes:** If migrating to modern output formats, map these symbolic color roles first.

## `sources/base-system/gawk/doc/gawk.1`
- **Purpose:** Full Unix man page for `gawk` CLI and language behavior (dated March 2, 2026).
- **Important symbols/configuration:**  
  Defines standard/GNU options (`-f/-F/-v`, `--csv`, `--sandbox`, `--profile`, etc.), execution order, built-ins, records/fields, I/O, regex, arrays, namespaces, i18n, env vars (`AWKPATH`, `AWKLIBPATH`, `GAWK_*`, `POSIXLY_CORRECT`), signals, exit status, examples.
- **Dependencies:** Man macro processing; semantically depends on Texinfo manual as declared “source of truth.”
- **Integration role:** Primary CLI reference for system users and packagers; complements quick card and full manual.
- **Risks:** Documented warning that man page may be truncated/removed; contradiction risk with Texinfo; broad scope increases maintenance drift.
- **Study notes:** For behavioral certainty, reconcile with Texinfo when implementing tooling/tests from this page.

## `sources/base-system/gawk/doc/gawk_api-figure1.eps`
- **Purpose:** EPS rendering of API figure showing extension loading interaction.
- **Important symbols/configuration:** PostScript prolog with pattern fills (`P2`), drawn regions for main address space/extension/API struct, labeled `dl_load(api_p, id);`.
- **Dependencies:** Generated by `fig2dev`; PostScript/EPS toolchain.
- **Integration role:** Print-quality illustration asset for extension API docs.
- **Risks:** Hard to diff semantically; PostScript complexity and tool compatibility issues.
- **Study notes:** Treat as generated/render target from `.fig`/`.svg` rather than edit source.

## `sources/base-system/gawk/doc/gawk_api-figure1.fig`
- **Purpose:** Editable Xfig source for API Figure 1.
- **Important symbols/configuration:** Primitive objects (arcs/boxes/text), hatching fill, labels for main program/extension/API and `dl_load(api_p, id);`.
- **Dependencies:** Xfig ecosystem; can be transformed via `fig2dev`.
- **Integration role:** Likely original editable master for EPS pipeline.
- **Risks:** Legacy format/tooling; manual coordinate edits are error-prone.
- **Study notes:** Prefer editing this (or SVG) then regenerate render outputs.

## `sources/base-system/gawk/doc/gawk_api-figure1.jpg`
- **Purpose:** JPEG raster export of API Figure 1.
- **Important symbols/configuration:** Binary compressed image; not text-editable.
- **Dependencies:** Image viewers/docs embedding.
- **Integration role:** Lightweight bitmap variant for environments not using vector formats.
- **Risks:** Lossy compression artifacts; no semantic structure; difficult review in diffs.
- **Study notes:** Use only as distribution artifact, not source-of-truth.

## `sources/base-system/gawk/doc/gawk_api-figure1.pdf`
- **Purpose:** PDF vector document packaging Figure 1 for publication.
- **Important symbols/configuration:** Single-page PDF 1.5 with embedded fonts/pattern resources; producer metadata indicates modern conversion tooling.
- **Dependencies:** PDF renderers; conversion pipeline from vector source.
- **Integration role:** Portable print/web doc embedding format.
- **Risks:** Binary diff opacity; possible mismatch with newer SVG/FIG if not regenerated consistently.
- **Study notes:** Validate visual parity against master source during doc release.

## `sources/base-system/gawk/doc/gawk_api-figure1.png`
- **Purpose:** PNG raster export of Figure 1.
- **Important symbols/configuration:** Lossless bitmap with Inkscape metadata.
- **Dependencies:** Image viewers/docs embedding.
- **Integration role:** Web-friendly static figure.
- **Risks:** Resolution scaling issues on high-DPI; no semantic editability.
- **Study notes:** Keep regeneration parameters documented to avoid inconsistent dimensions.

## `sources/base-system/gawk/doc/gawk_api-figure1.svg`
- **Purpose:** Modern editable vector version of Figure 1 with metadata and explicit semantics.
- **Important symbols/configuration:**  
  Metadata links title/description/source/license; defines stripe pattern (`hatching`), grouped elements (`main`, `extension`, `api`, arrows), and key label `dl_load(api_p, id);`.
- **Dependencies:** SVG-capable renderers/editors (Inkscape etc.), font availability (`FreeMono`, `Fira Sans` fallbacks).
- **Integration role:** Best human-readable/editable source for current figure maintenance.
- **Risks:** Font substitution changes layout; possible divergence from legacy `.fig`/`.eps`.
- **Study notes:** Strong candidate for canonical source going forward due to readability and version control friendliness.

## `sources/base-system/gawk/doc/gawk_api-figure1.txt`
- **Purpose:** ASCII-art fallback of Figure 1.
- **Important symbols/configuration:** Text-mode diagram of API struct, arrows, main address space, extension region, and `dl_load(api_p, id);`.
- **Dependencies:** None beyond plain text.
- **Integration role:** Accessibility/plain-terminal documentation companion.
- **Risks:** Easy drift vs graphical versions.
- **Study notes:** Useful for quick conceptual understanding without graphics.

## `sources/base-system/gawk/doc/gawk_api-figure2.eps`
- **Purpose:** EPS rendering of API Figure 2, showing registration from extension into main program tables.
- **Important symbols/configuration:** Includes label `register_ext_func({ "chdir", do_chdir, 1 });`, patterned regions, arrow from registration call into address-space diagram.
- **Dependencies:** `fig2dev`/PostScript toolchain.
- **Integration role:** Second-stage conceptual diagram in extension API docs.
- **Risks:** Same EPS maintenance/diff limitations as Figure 1.
- **Study notes:** Interpret as “after load” registration step complementing Figure 1 load call.

## `sources/base-system/gawk/doc/gawk_api-figure2.fig`
- **Purpose:** Editable Xfig source for API Figure 2.
- **Important symbols/configuration:** Objects for main/extension memory blocks, hatched slots, arc arrow, registration call text.
- **Dependencies:** Xfig/fig2dev pipeline.
- **Integration role:** Editable source behind Figure 2 EPS and likely other derived assets.
- **Risks:** Legacy editing constraints and coordinate fragility.
- **Study notes:** Keep this synchronized with any SVG/bitmap derivatives if both are retained.

