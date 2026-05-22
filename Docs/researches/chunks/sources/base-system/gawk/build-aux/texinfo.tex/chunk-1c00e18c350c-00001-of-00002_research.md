# Chunk Research Report

## Scope
- Source: `sources/base-system/gawk/build-aux/texinfo.tex`
- Chunk: `chunk-1c00e18c350c-00001-of-00002`
- Byte range analyzed: `0-262144` (inclusive start, exclusive end)
- Approximate coverage in decoded text: file start through around logical line ~8418 in this slice.
- Boundary condition: chunk ends mid-stream in the macro-processing area, at/after the comment beginning `"% Trim a single leading ^^"` (definition sequence continues outside this chunk).

## What This Chunk Is
This is the first large body of `texinfo.tex` (TeX macro runtime for Texinfo documents). It contains core runtime infrastructure and most user-facing command implementations up through:
- initialization and portability setup,
- output/page shipping and mark handling,
- argument/environment parsing,
- PDF engine integration (pdfTeX/XeTeX/LuaTeX conditionals),
- conditionals and variable system (`@set`, `@value`, etc.),
- index file generation/printing machinery,
- sectioning and TOC writing/reading/typesetting,
- display/verbatim/copying/publication environments,
- `@def...` family formatting and indexing,
- start of `@macro` support internals.

---

## Visible APIs / Commands / Config Surface

## 1) Global/runtime setup
- Version token: `\texinfoversion` (`2026-04-19.19`).
- Logging helpers: `\typeout`, `\loggingall`, `\gloggingall`.
- Error helper: `\errormsg{...}`.
- Break variants: overridden `\smallbreak`, `\medbreak`, `\bigbreak` with `\lastpenalty` checks.
- `\bye`: terminates run, emits page labels, checks `\byeerror`.

## 2) Localization string surface (`putword*`)
Default English strings are conditionally defined if not already provided (translation override point), e.g.:
- `\putwordAppendix`, `\putwordChapter`, `\putwordTOC`, `\putwordShortTOC`, month names, and `@def` labels.

## 3) Parsing primitives and environment framework
- Line argument parsing: `\parsearg`, `\parseargusing`, `\parseargdef`.
- Environment framework:
  - `\envdef`, `\envparseargdef`, `\startenvironment`, `\checkenv`.
  - `@end` implementation dispatches `\E<env>` and closes group unless command is marked as conditional (`iscond.*`).

## 4) Page/output APIs
- Output routine state and helpers:
  - `\defaultoutput`, `\onepageout`, `\pagecontents`, `\pagebody`, `\savetopmark`.
- Mark extraction API used by headings/footings:
  - `\domark`, `\gettopheadingmarks`, `\getbottomheadingmarks`, `\getcolormarks`.
- Layout dimensions:
  - `\bindingoffset`, `\normaloffset`, `\txipagewidth`, `\txipageheight`.

## 5) File inclusion and external input
- `@include` path parsing + file stack helpers (`\include`, `\includezzz`, push/pop stack macros).
- `@verbatiminclude` reads arbitrary files verbatim.

## 6) Conditionals and variable commands
- True/no-op conditionals declared via `\makecond`: `@iftex`, `@ifnotdocbook`, etc.
- Ignored blocks handled by scanning until matching `@end ...` with nesting accounting:
  - `@ignore`, `@ifhtml`, `@ifinfo`, `@menu`, etc. map to `\doignore{...}`.
- Variable APIs:
  - `@set`, `@clear`, `@value`, internal `\expandablevalue`, `\dummyvalue`, `\indexnofontsvalue`.
- Command-existence conditionals:
  - `@ifcommanddefined`, `@ifcommandnotdefined`.

## 7) PDF / engine feature surface
- Engine detection flags: `\ifpdf`, `\ifxetex`, `\ifluatex`, `\ifpdforxetex`.
- PDF-specific escaping and compatibility shims:
  - `\txiescapepdf`, `\txiescapepdfutfsixteen`, outline text conversion (`\defpdfoutlinetextunicode` pipeline).
- LuaTeX embedded Lua helpers for string escaping / UTF-16BE emission.
- PDF page labels builder: `\pagelabels`.

## 8) Indexing APIs
- Index definitions and aliases:
  - `@defindex`, `@defcodeindex`, defaults (`cp`, `fn`, `vr`, `tp`, `ky`, `pg`).
- Index redirection:
  - `@synindex`, `@syncodeindex`.
- Entry commands:
  - user-facing `@findex`, `@vindex`, `@kindex`, `@cindex`, `@tindex`, `@pindex`.
- Printer:
  - `@printindex` + sorted-index file compatibility checks.

## 9) Sectioning / document structure APIs
- Top-level and sectional commands:
  - `@part`, `@chapter`, `@appendix`, `@unnumbered`, `@centerchap`, `@top`, sections/subsections/subsubsections.
- Structural behavior controls:
  - `@raisesections`, `@lowersections`, `@setchapternewpage`.
- Heading-only commands:
  - `@majorheading`, `@heading`, `@subheading`, `@subsubheading`, `@xrefname`.

## 10) TOC / short TOC APIs
- `@contents`, `@shortcontents` (`@summarycontents` alias behavior).
- TOC entry writer and reader pipeline:
  - `\writetocentry`, `\readtocfile`, `\findsecnowidths`, entry formatters (`\numchapentry`, etc.).

## 11) Display and text environments
- Raw TeX: `@tex ... @end tex`.
- Display family: `@lisp`, `@example`, `@display`, `@format`, `@flushleft`, `@flushright`, `@raggedright`, `@quotation`, `@indentedblock` and small variants.
- Framed block: `@cartouche`.
- Verbatim family: `@verb`, `@verbatim`, `@verbatiminclude`.
- Front-matter capture/insert:
  - `@copying` + `@insertcopying`, `@publication` + `@insertpublication`.

## 12) Defun family
- Generic constructor `\makedefun` creates environment macros for many `@def...` forms.
- Implementations include `@deffn`, `@defop`, `@deftypefn`, `@deftypeop`, `@defvr`, `@deftypevr`, `@deftypecv`, `@defcv`, `@deftp`, plus shortcuts (`@defun`, `@defmac`, etc.).
- Formatting controls:
  - `@deftypefnnewline on|off`, `txidefnamenospace`, `txicodevaristt`.

## 13) Macro subsystem (partial in this chunk)
- `\scantokens` fallback for non-e-TeX via `\jobname.tmp`.
- `\scanmacro`, `\scanexp`.
- Macro registry scaffolding: `\macrolist`, `\addtomacrolist`, `\cslet`, whitespace trimming helpers (`\eatspaces`, `\trim@...`).
- Parsing helpers at boundary are cut before completion.

---

## Control Flow and Data Flow

## A) Startup and feature gating
- Bootstraps `plain` if needed.
- Captures selected plain macros (`\ptex*`) before redefining command names.
- Initializes defaults (localization words, catcodes, hyphenation, tracing).

## B) Output pipeline
- Main TeX `\output` token list defaults to `\savetopmark` + `\onepageout{\pagecontents\PAGE}`.
- `\onepageout`:
  - adjusts `\hoffset` for binding and odd/even pages,
  - computes and boxes heading/footing,
  - performs `\shipout` with page destination when PDF mode requests it,
  - restores mark-save state and advances page number.
- Mark state for chapters/sections/colors is serialized into one TeX mark payload using `\ifcase` slicing.

## C) Argument/environment parsing
- `\parsearg` reads to end-of-line, strips `@comment`/`@c`, trims trailing space, and forwards a braced argument.
- `@end X` verifies active environment (`\thisenv`) and dispatches `\EX` then group close.
- Conditional pseudo-environments marked in `iscond.*` bypass environment close behavior.

## D) Ignored blocks and conditionals
- `\doignore{tag}` scans raw-ish lines with catcode reconfiguration.
- Nested matching is tracked via `\doignorecount` by detecting leading `@tag` / `@end tag` patterns.

## E) Index generation flow
- `@...index` -> `\doind`/`\docind` -> `\safewhatsit` wrapper -> write path.
- `\splitindexentry` separates primary/subentry segments, derives sort key, handles `@sortas`, `@seealso`, `@seeentry`.
- Writes unsorted index entries to `.??` files; external `texindex` expected to produce `.??s`.
- `@printindex` checks sorted file presence/content/format and then typesets in double columns.

## F) Sectioning and TOC flow
- Section command families route through `\genhead` to resolve effective level/type (numbered/appendix/unnumbered).
- `\chapmacro` and `\sectionheading` emit marks twice (before/after break) to stabilize heading semantics across page breaks.
- TOC entries written during section/chapter creation with node/page data.
- `@contents`/`@shortcontents` read back `.toc`, compute widths, typeset, optionally emit PDF outlines.

## G) Display/verbatim flow
- Environment generators (`\makedispenvdef`, `\maketwodispenvdef`) provide consistent begin/end spacing and font-size policy.
- `@verbatim` uses line boxing with real tab expansion by tab stops.
- `@verb` uses delimiter-based scanning with catcode tricks.

## H) Defun flow
- `\startdefun` manages penalties/spacing to avoid bad page breaks near adjacent definitions and section headings.
- `\printdefname` computes `\parshape` dynamically for category/return type/name layout.
- Parenthesis/bracket balancing counters are checked post-line emit and downgraded to warnings.

---

## Dependencies

## Engine / primitive dependencies
- Plain TeX baseline (`plain` macros and primitives).
- Optional engine branches:
  - pdfTeX primitives (`\pdf...` family),
  - XeTeX presence checks,
  - LuaTeX primitives and `\directlua` runtime.
- e-TeX `\scantokens` preferred; fallback emulated via temp file write/read.

## External tools / files
- Multi-pass TeX workflow plus external `texindex` is assumed.
- Runtime files read/written:
  - `.toc`, `.??` index inputs, `.??s` sorted index outputs,
  - included source files via `@include`,
  - arbitrary files via `@verbatiminclude`,
  - fallback temp macro file `\jobname.tmp`.

## Font/resource assumptions
- Computer Modern and additional fonts used by features in this slice (e.g., `lcircle10` for cartouche corners).

---

## Data and State Model
- Heavy global mutable state:
  - counters (`chapno`, `secno`, page counters, nesting counters),
  - booleans (`ifpdf`, `iftocfileopened`, `ifdoingtypefn`, etc.),
  - token lists (`savedtopmark`, `macrolist`, file stack state, current heading defs),
  - catcode regimes switched per context.
- Document metadata is propagated through marks, aux/index/toc files, and global defs.

---

## Risks and Fragility

## 1) Catcode-sensitive parsing complexity
Many features depend on temporary catcode rewrites (`@ignore`, `@tex`, `@verbatim`, `@macro` scanning). Subtle tokenization regressions are likely if adjacent macros are modified.

## 2) Temp-file fallback for `\scantokens`
When e-TeX is unavailable, macro scanning writes to `\jobname.tmp` and reads it back. Risks:
- file clobbering / stale temp interactions,
- behavior differences vs true `\scantokens`.

## 3) External pipeline coupling
Index correctness depends on external `texindex` and file format compatibility. The code has compatibility branches and deferred `\byeerror` for obsolete sorted files, but this is still an integration risk.

## 4) High global-state coupling
Sectioning/TOC/output routines rely on tightly coupled globals and exact ordering (`\domark` before/after breaks, penalty conventions like 10001/10002/10003). Local edits can cause non-local pagination/reference bugs.

## 5) Untrusted file inclusion surface
`@include` and `@verbatiminclude` directly `\input` files; operationally useful but broadens attack/misconfiguration surface in automated builds.

## 6) Engine-branch divergence
Different escape/outlining behavior across pdfTeX/XeTeX/LuaTeX paths can produce output discrepancies; Unicode outline conversion path is particularly intricate.

---

## Unresolved Cross-Chunk References (Boundary)
The chunk ends before completion of the macro parser block. Specifically unresolved in this slice:
- The helper sequence after whitespace trimmers starts but is truncated around `"% Trim a single leading ^^..."`.
- Definitions that continue from `\eatleadingcrthen` / trailing-CR trimming and subsequent `@macro` implementation are not fully present in this byte range.
- Any commands/types relying on that continuation (macro definition parsing/execution details beyond scaffolding) must be resolved from chunk `...00002-of-00002`.

---

## Notable Internal Anchors (for follow-up)
- Output/marks core: around early lines ~230-401.
- PDF engine setup and escaping: ~970-1265 and surrounding region.
- Conditionals and `@set`/`@value`: ~4628-4885.
- Index machinery: ~4894-5765+.
- Sectioning and TOC: ~6218-7375.
- Environments/verbatim/defuns/macro prelude: ~7375 to chunk end.

