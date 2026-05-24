# Research: sources/base-system/gawk/build-aux/texinfo.tex

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/gawk/build-aux/texinfo.tex`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/gawk/build-aux/texinfo.tex/chunk-1c00e18c350c-00001-of-00002_research.md` |
| 2 | 262144-393460 | `Docs/researches/chunks/sources/base-system/gawk/build-aux/texinfo.tex/chunk-1c00e18c350c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1c00e18c350c-00001-of-00002`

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

### Chunk 2: `chunk-1c00e18c350c-00002-of-00002`

# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-1c00e18c350c-00002-of-00002`
- Source: `sources/base-system/gawk/build-aux/texinfo.tex`
- Byte range: `262144-393460`
- Note: chunk starts mid-token (`"M off a string, then call #1"`), so some definitions begin before this range.

## Scope Summary

This chunk contains late/core TeX macro machinery for Texinfo processing, including:
- `@macro` / `@rmacro` / `@linemacro` definition and expansion internals.
- Argument parsing and substitution logic (including a special path for macros with >=10 args).
- Cross-reference storage/lookup and link emission (`@xref`, `@ref`, `@link`, `@anchor`, `@node`, `@listoffloats`).
- Insertions/footnotes and insertion-saving logic for contexts where direct `\insert` would be lost.
- `@image` and `@float` handling, plus list-of-floats materialization through `.aux` data.
- Localization loader (`@documentlanguage`) and language/hyphenation setup helper.
- Document encoding and Unicode handling pipelines (bytewise engines vs native-unicode engines).
- Massive Unicode mapping table (`\unicodechardefs`) used by both direct input and `@U{...}`.
- Page/layout presets and paper-size configuration commands.
- Microtype toggles and per-engine protrusion/expansion hooks.
- Final input bootstrap: active-character setup, delayed `texinfo.cnf` loading, and backslash/catcode transition into runtime Texinfo parsing mode.

## Visible APIs and Commands

## Macro definition APIs
- `\macro`, `\rmacro` -> parse `@macro` / `@rmacro` declarations (`\macroxxx`).
- `\unmacro` -> undefines previously defined texinfo macro and updates macro list bookkeeping.
- `\linemacro` -> defines line-oriented macros ending at `@end linemacro`.
- `\alias` -> defines command aliases with optional spaces around `=`.

Key helper surface:
- `\getargs`, `\parsemargdef`, `\parsemacbody`, `\parsermacbody`, `\macrodef`.
- `\braceorline` to support one-argument macro call style (`{...}` or whole line).
- `\passargtomacro` state-machine-style argument scanner that compresses doubled backslashes.

## Cross-reference APIs
- `\inforef`
- `\node` (tracks `\lastnode` for xref definitions)
- `\anchor`, `\namedanchor`
- `\xrefautomaticsectiontitle` (`on|off`)
- `\xref`, `\pxref`, `\ref`
- `\link`
- `\listoffloats`

Cross-reference backend helpers:
- `\setref`, `\refx`, `\getrefx`, `\xrdef`, `\requireauxfile`, `\tryauxfile`, `\readdatafile`.

## Footnotes/insertions APIs
- `\footnote`, `\dofootnote`
- `\startsavinginserts`, `\saveinsert`, `\checkinserts`
- `\supereject`

## Float/image APIs
- `\image`
- `\float` env parser (`\envparseargdef\float...`)
- `\caption`, `\shortcaption`
- `\Efloat` (float close/emit path)

## Localization/encoding APIs
- `\documentlanguage` (tries `txi-<locale>.tex`, fallback to language component before `_`)
- `\txisetlanguage` (called by language files)
- `\documentencoding` / `\documentencodingzzz`
- `\U{...}` for codepoint-based output

## Layout and formatting APIs
- Paper/layout presets: `\letterpaper`, `\smallbook`, `\afourpaper`, `\afivepaper`, `\afourlatex`, `\afourwide`, `\bsixpaper`, `\pagesizes`.
- Microtype toggle: `\microtype on|off` via `\microtypeON`, `\microtypeOFF`.

## Bootstrap/runtime setup APIs
- `\turnoffactive`, `\normalturnoffactive`
- `\newlineloadsconf`, `\loadconf`, `\everyjobreset`
- `\otherbackslash`, `\texinfochars`

## Config/Data Surfaces

## File-based inputs
- Optional site config: `texinfo.cnf` loaded by `\loadconf` at first practical parse point.
- Optional localization files: `txi-<lang_or_locale>.tex`.
- Optional image support package: `epsf.tex`.
- `.aux` sidecar file (`\jobname.aux`) read/write for xrefs and float lists.

## Runtime feature flags and state
- `\iflinks` (`@novalidate` turns off xref/index/toc aux generation).
- `\ifhavexrefs`, `\ifwarnedxrefs` for xref availability/diagnostics.
- `\ifmicrotype` for microtypographic settings.
- `\iftxinativeunicodecapable`, `\iftxiusebytewiseio` based on engine.
- `\ifpassthroughchars` controls whether active non-ASCII chars expand to printable substitutions or literal forms.
- `\ifutfbytespdf` controls Unicode-byte behavior for pdf output branches.

## Persistent registries built by this chunk
- Macro registry markers: `\csname ismacro.<name>\endcsname`, `macsave.<name>`, `\macrolist`.
- Xref registry: `\csname XR<key>\endcsname` entries loaded via `\xrdef`.
- Float type list: `\csname floatlist<safe-type>\endcsname` and per-type counters `<safe-type>floatno`.
- Unicode lookup registry:
  - UTF-8 sequence macros (`u8:<bytes>`)
  - codepoint macros (`uni:<hex>`)

## Control Flow and Logic

## 1) Macro definition pipeline
1. `\macro`/`\rmacro` parse declaration line (`\getargs`) into macro name + parameter list.
2. `\parsemargdef` builds argument hooks (`macarg.<paramname>`) and parameter count.
3. Body is read in altered catcode context (`\macrobodyctxt`, active `\\` remapped by `\mbodybackslash`).
4. `\macrodef` emits generated TeX macro definitions by arity:
   - 0 args: scan body directly after whitespace skip.
   - 1 arg: brace-or-line mode.
   - 2-9 args: generated helper chain with argument normalization.
   - >=10 args: alternate token-register strategy (`\getargvals@`, `\macvalstoargs@`).

Special branch (>=10 args):
- Arguments are bound into `macarg.<name>` definitions and also staged via token registers (`\toksN`) to permit one-level expansion semantics while avoiding premature expansion in `\edef`.

## 2) Backslash normalization in macro arguments
- `\passargtomacro` and related private helpers implement a stream machine that compresses doubled backslashes in arguments before passing to target macro.
- State is encoded in expandable argument stream segments (`THE_MACRO ARG_RESULT ! {PENDING_BS} NEXT_TOKEN ...`).

## 3) Cross-reference lifecycle
1. Definition points (`@node`, `@anchor`, floats) call `\setref`.
2. `\setref` writes `@xrdef{...}{...}` lines to `.aux` (title/snt/pg), with page emitted later via whatsit-safe machinery.
3. Next run `\tryauxfile` reads existing `.aux` into `XR...` control sequences via `\xrdef`.
4. `\xref`/`\ref`/`\link` resolve values (`\getrefx`, `\refx`) and format output.
5. Engine-specific link start logic in `\startxreflink` uses `pdfTeX` primitives or `XeTeX` specials.

Failure behavior:
- Undefined xrefs render placeholder `<undefined>` and emit messages.
- If xrefs not yet known, warn once to re-run TeX.

## 4) Float and list-of-floats flow
1. `@float` parses `(type,label,loc)` and starts a vtop container.
2. Optional label drives per-type counter increment and xref definition via magic title marker (`!!float!!`).
3. `@caption`/`@shortcaption` capture caption text in scan context.
4. On `\Efloat`, caption line is assembled from type+number+caption and emitted.
5. If labeled, `-lof` text is written into `.aux`; later `@listoffloats` iterates saved labels and renders entries.

## 5) Encoding/unicode selection
- `\documentencodingzzz` compares declared encoding token against known encodings.
- ASCII: no special action.
- ISO-8859-1/2/15: make 128..255 active and install per-byte maps; for native-unicode engines it flips to bytewise I/O.
- UTF-8:
  - native engines: activate native replacement definitions;
  - bytewise engines: activate non-ASCII bytes and rely on UTF-8 sequence parser macros.
- Unknown encoding: logged and ignored.

## 6) Input bootstrap and delayed config load
- Near file end, catcodes and active-character behavior are finalized for Texinfo runtime parsing.
- `\newlineloadsconf` arranges for `\loadconf` invocation at first newline/first parse trigger.
- `\loadconf` restores normal parsing hooks, re-enables relevant active chars for filenames, and conditionally inputs `texinfo.cnf`.

## Dependencies

## Engine dependencies
- Distinct branches for `\ifpdf`, `\ifxetex`, `\ifluatex`, `\ifpdforxetex`.
- Uses engine primitives where available:
  - pdfTeX/LuaTeX PDF link and page-size primitives.
  - XeTeX specials and encoding directives.
  - LuaTeX `\directlua` callbacks for bytewise conversion.

## Macro dependencies likely defined outside this chunk
This chunk references many foundational macros/vars not defined in-range, including (non-exhaustive):
- Parsing/core: `\parsearg`, `\parseargdef`, `\envparseargdef`, `\parseargusing`, `\scanmacro`, `\checkenv`, `\doignore`, `\startenvironment`.
- Formatting/text: `\putword...` family, `\file`, `\samp`, `\code`, `\cite`, `\entryinternal`, `\setleading`, `\normaldash`, `\setregularquotes`, `\unsepspaces`.
- PDF/link infra: `\pdfmkdest`, `\endlink`, `\setpdfdestname`, `\getfilename`, `\startlink`, `\safewhatsit`.
- Font/math helpers used in Unicode mappings: `\ensuremath`, `\dotaccent`, `\udotaccent`, `\ubaraccent`, etc.
- Misc core variables/registers: `\chapno`, `\secno`, `\subsecno`, `\appendixno`, `\tocindent`, `\txipagewidth`, `\textleading`, `\bindingoffset`, `\voffset`, `\hoffset`.

## External file dependencies
- `epsf.tex` (optional for `@image` in non-pdf/non-xetex path).
- `txi-*.tex` language definition files.
- `texinfo.cnf` site config.
- `\jobname.aux` data continuity across runs.

## Risks and Edge Cases

- Chunk starts mid-definition: initial `\eatleadingcrthen` comment/body begins before this range; full provenance is cross-chunk.
- Macro arity > 256 without e-TeX support raises fatal error path.
- Macro names can collide with existing control sequences; code warns/errors but behavior depends on existing namespace state.
- `\passargtomacro` is subtle expansion-only machinery; regressions here can affect contexts that require full expansion (e.g., writes).
- Xref resolution requires reruns; first pass may produce placeholders and warnings.
- Filename/node space handling in `\startxreflink` comments admits imperfect trimming for some cases.
- `@float` “position” argument is parsed but ignored (`\floatloc` stored only).
- Nested footnotes explicitly unsupported in TeX path (hard error).
- Insert-saving logic only wraps macro forms (`\insert\footins{...}` or `\insert\footins\bgroup...`), not numeric insert classes like `\insert27{...}`.
- `@image` silently ignored after one warning when `epsf.tex` unavailable on relevant engine path.
- XeTeX non-UTF-8 warning: auxiliary file non-ASCII limitations noted in code.
- Unicode coverage is partial by design; many code points mapped, others warn/placeholder/fallback.
- Ligature suppression differs by engine (`\nolig` uses `\kern0pt{}` on LuaTeX).

## Unresolved Cross-Chunk References

Because this chunk is byte-ranged and starts mid-stream, the following remain unresolved without earlier/later context:
- Origin/complete definition of the leading-CR helper macro block (chunk begins mid-comment).
- Definitions for core parser/formatter/link primitives used here (`\parsearg*`, `\scanmacro`, `\startlink`, `\endlink`, etc.).
- Definitions for many accent/math/rendering macros consumed by Unicode map entries.
- Final EOF behavior beyond `@newlineloadsconf` invocation is likely complete here, but global initialization order relative to pre-chunk content must be validated in merged per-file analysis.

## Implementation Character

The code relies heavily on:
- Catcode state transitions and localized grouping.
- `\xdef`/`\edef` staged expansion for persistence across `@include` groups.
- Dynamic control-sequence construction (`\csname ...\endcsname`) for registries.
- Engine-conditional branches for I/O, links, and microtype.

This chunk is core runtime infrastructure rather than isolated feature code; small changes here are high impact across parsing, references, encoding, and output behavior.
