# Research: sources/base-system/glibc/manual/texinfo.tex

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/manual/texinfo.tex`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/manual/texinfo.tex/chunk-b75ca3eba4c2-00001-of-00002_research.md` |
| 2 | 262144-380222 | `Docs/researches/chunks/sources/base-system/glibc/manual/texinfo.tex/chunk-b75ca3eba4c2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b75ca3eba4c2-00001-of-00002`

## `sources/base-system/glibc/manual/texinfo.tex` (chunk 1/2)

**Purpose**
- Core Texinfo TeX macro runtime (`\texinfoversion{2018-12-28.17}`) used to typeset manuals (here vendored under glibc docs).
- Implements parsing of Texinfo commands, page layout/output routines, sectioning, TOC/index generation, environments, inline markup, and PDF/XeTeX integration.

**Important symbols/configuration**
- Engine/version setup: `\ifx\pdfoutput...`, `\ifx\luatexversion...`, `\ifx\XeTeXrevision...`, `\ifpdf`, `\ifpdfmakepagedest`.
- Parsing framework: `\parsearg`, `\parseargdef`, `\envdef`, `@end` checker (`\checkenv`, `\thisenv`), `\doignore`.
- Output/page model: `\output`, `\onepageout`, mark packing via `\domark`, heading mark selectors (`\gettopheadingmarks`, etc.).
- Sectioning state: `\chapno`, `\secno`, `\subsecno`, `\appendixno`, `\genhead`, `\chapmacro`, `\sectionheading`.
- Index/TOC I/O: `\newindex`, `\doind`, `\dosubindwrite`, `\writetocentry`, `\printindex`, double-column index output routines.
- Fonts/sizes: `\definetextfontsizexi`, `\definetextfontsizex`, `\fonttextsize`, `\definefontsetatsize`.
- Markup behavior: `\code`, `\kbd`, `\uref`, quote behavior (`@codequote...`), code-break policy (`@allowcodebreaks`).
- PDF plumbing: `\pdfurl`, `\pdfmkdest`, `\pdfmakeoutlines`, outline and destination name escaping (`\txiescapepdf...`).

**Dependencies**
- TeX primitives/plain TeX (`\input plain` fallback), optional e-TeX features (`\scantokens` emulation if absent).
- Engine-specific primitives/APIs for pdfTeX/LuaTeX/XeTeX (`\pdfextension`, `\special{pdf:...}`, Lua helpers via `\directlua`).
- External helper tools/workflow implied by comments: `texindex`, multiple TeX passes (`texi2dvi` style build).
- Reads/writes aux files: `.toc`, index files (`.cp`, `.fn`, etc.), temporary macro-scan file (`\jobname.tmp` when no e-TeX).

**Integration role in repo**
- This file is the formatting engine for glibc manual `.texi` sources; it controls final TeX/PDF behavior independently of code/runtime.
- Build correctness of manual output (headings, links, index sort/display, page breaking) depends heavily on these macros.

**Risks / fragility points**
- Heavy catcode mutation (`@`, `\`, braces, active chars) makes behavior context-sensitive and easy to break with small macro changes.
- Global mutable state (counters, marks, conditionals, `\let` overrides) can cause cross-feature regressions.
- Engine-branch complexity (pdfTeX/LuaTeX/XeTeX) risks divergence and edge-case inconsistencies (dest names, outline encoding, links).
- File I/O assumptions (`@include`, image extension probing, aux/index files) are sensitive to path/encoding/toolchain differences.
- Macro parsing is brittle around unusual whitespace/comments/brace patterns; many defensive hacks indicate historical parser edge cases.

**Study notes**
- Treat this as a state machine with phases: parse line args -> build semantic state -> write marks/aux -> shipout.
- For debugging, follow one vertical feature path end-to-end (e.g., `@section` → `\sectionheading` → marks → TOC write → PDF dest).
- Pay special attention to places using `\safewhatsit` and penalty/skip logic; they are crucial for page-break correctness.
- Chunk ends during `@macro` implementation setup (`\macro`, `\rmacro`, `\scanmacro`), so full macro-expansion flow continues in chunk 2.

### Chunk 2: `chunk-b75ca3eba4c2-00002-of-00002`

## CHUNK Notes: `sources/base-system/glibc/manual/texinfo.tex` (chunk-b75ca3eba4c2-00002-of-00002)

### Purpose
This chunk implements most of Texinfo’s TeX-side runtime: macro definition/expansion (including high-arity macros), cross-reference persistence via `.aux`, float/image/footnote handling, language/encoding setup (Latin/UTF-8/native Unicode), page layout presets, and final catcode/input-mode activation.

### Important symbols and configuration
- Macro engine:
  - `\unmacro`, `\parsemargdef`, `\defmacro`, `\getargvals@`, `\macvalstoargs@`.
  - Distinguishes `<10` vs `>=10` parameters; high-arity path uses token registers (`\toksN`) and a second expansion pass.
  - One-arg path uses `\braceorline` + `\passargtomacro` to support `{...}` or line argument styles.
- Cross-references:
  - Writers/readers: `\setref`, `\refx`, `\xrdef`, `\requireauxfile`, `\tryauxfile`.
  - Types: `\Ynothing`, `\Ynumbered`, `\Yappendix`, `\Yfloat`.
  - Xref formatting and PDF/XeTeX link generation in `\xrefX`.
- Insertions:
  - Footnotes: `\footnote`, `\dofootnote`, nested-footnote guard.
  - Saved insertions for boxed/alignment contexts: `\startsavinginserts`, `\saveinsert`, `\checkinserts`.
- Figures/floats/images:
  - `\image` + `epsf.tex` fallback warning.
  - `\float`/`\caption`/`\shortcaption`/`\listoffloats` with per-type counters and aux-backed LOF entries.
- Localization/encoding:
  - `\documentlanguage` loads `txi-<lang>.tex` with locale fallback (`de_DE` -> `de`).
  - `\documentencoding` dispatches ASCII, ISO-8859-1/2/15, UTF-8.
  - Unicode machinery: `\DeclareUnicodeCharacter...`, UTF-8 byte-sequence parser, native XeTeX/LuaTeX handlers, `@U` support.
- Page/layout setup:
  - `\internalpagesizes`, presets (`\letterpaper`, `\afourpaper`, `\smallbook`, etc.), `\pagesizes`.
  - Typographic penalties and line-breaking controls (`\widowpenalty`, `\clubpenalty`, `\setemergencystretch`).
- Final input mode:
  - Activates/deactivates special chars and backslash behavior (`\turnoffactive`, `\normalturnoffactive`, `\fixbackslash`, `\enablebackslashhack`), and optional `texinfo.cnf` load.

### Dependencies
- Engine-specific branches for TeX/pdfTeX/XeTeX/LuaTeX (`\ifpdf`, `\XeTeXrevision`, `\luatexversion`).
- External files:
  - `epsf.tex` for EPS images.
  - `txi-*.tex` language files.
  - `\jobname.aux` for xrefs/floats.
  - optional `texinfo.cnf` for site-wide defaults.
- Relies heavily on prior definitions in same file (context/catcode helpers like `\macroargctxt`, `\scanmacro`, `\indexnofonts`, `\markupsetup*`, etc.).

### Integration role
This is the core “execution layer” of `texinfo.tex`: it connects parsed Texinfo commands to TeX behavior, persists document metadata across runs, adapts output/link behavior per engine, and finalizes character/catcode semantics so source text is interpreted in Texinfo mode.

### Risks and edge cases
- Catcode fragility: many behaviors depend on exact catcode state; small edits can break parsing subtly.
- Macro complexity: high-arity and backslash-compression paths are expansion-heavy and hard to debug.
- Multi-pass correctness: xrefs/floats require `.aux` convergence; first pass can be incomplete.
- Encoding pitfalls:
  - Non-UTF-8 with XeTeX warns about aux-file non-ASCII limitations.
  - Partial Unicode coverage uses fallback warnings (`not defined`, `missingcharmsg`).
- Footnote constraints: nested footnotes unsupported; special handling needed in boxes/alignments.
- `@image` silently degrades (warn-once) when `epsf.tex` missing.

### Study notes
- Read this chunk in functional blocks: macro engine -> xrefs -> insertions/floats -> encodings -> catcode bootstrap.
- For debugging, inspect emitted `.aux` (`@xrdef{...}` lines) first; many runtime issues surface there.
- When changing encoding or active-char behavior, test on all engines (pdfTeX, XeTeX, LuaTeX) because branches diverge significantly.
