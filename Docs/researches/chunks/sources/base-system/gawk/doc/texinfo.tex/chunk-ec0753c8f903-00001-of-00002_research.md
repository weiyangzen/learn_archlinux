# Chunk Research Report

## Scope
- Source file: `sources/base-system/gawk/doc/texinfo.tex`
- Chunk id: `chunk-ec0753c8f903-00001-of-00002`
- Byte range: `0-262144`
- Decoded coverage: approximately lines `1-8418` in this slice.
- Hard boundary note: chunk ends mid-comment at line `8418` (`% Trim a single leading ^^...`), so trailing trim/macro helpers are incomplete here.

## What This Chunk Implements
This chunk contains the bulk of Texinfo TeX runtime infrastructure for document processing. It defines:
- TeX startup compatibility and default localization tokens.
- Page output routine and page-mark plumbing.
- Line-argument parsing and environment framework.
- Core user commands (`@include`, `@group`, `@need`, `@contents`, `@def*`, etc.).
- PDF/XeTeX/LuaTeX support and outline/page-destination handling.
- Conditional processing (`@ifset`, `@ifclear`, ignored backends).
- Index write/read/print pipeline and double-column index layout.
- Sectioning/chapter/appendix flow and TOC generation.
- Verbatim/display/quotation/cartouche environment mechanics.
- Beginning of `@macro` machinery (scan/token trimming setup) before truncation.

## Visible APIs and Config Surfaces

### Document/runtime metadata
- `\texinfoversion` = `2026-04-19.19`.
- `\bye` finalization path includes `\chappager`, `\pagelabels`, deferred `\byeerror`, and `\tracingstats`.

### Localization/default word hooks
- Conditional defaults (`if undefined`) for words used across headings/index/defuns:
  - `\putwordChapter`, `\putwordAppendix`, `\putwordTOC`, `\putwordShortTOC`, etc.
  - Month names `\putwordMJan` ... `\putwordMDec`.
  - Def labels (`\putwordDeffunc`, `\putwordDefvar`, `\putwordDefmac`, ...).
- This is a key override point for translated `txi-*.tex`-style layers.

### Parser and environment API
- Argument parsing family:
  - `\parsearg`, `\parseargusing`, `\parseargdef`.
- Environment framework:
  - `\envdef`, `\envparseargdef`, `\checkenv`, `\startenvironment`, `@end` dispatcher.
- `@end` behavior checks `iscond.<name>` to avoid closing groups for conditional pseudo-environments.

### Sectioning/headings/content APIs
- Chapter/section families:
  - `@part`, `@chapter`, `@appendix`, `@unnumbered`, `@centerchap`, `@top`.
  - `@section`, `@subsection`, `@subsubsection` plus appendix/unnumbered variants.
  - `@heading`, `@subheading`, `@subsubheading`, `@majorheading`.
- Structure modifiers:
  - `@raisesections`, `@lowersections`, `@setchapternewpage`, `@headings ...`.
- TOC APIs:
  - `@contents`, `@shortcontents`/`@summarycontents`.
  - Internal writer `\writetocentry` and reader path through `\readtocfile`.

### Index APIs
- `@defindex`, `@defcodeindex`, `@synindex`, `@syncodeindex`.
- Default indices created: `cp`, `fn`, `vr`, `tp`, `ky`, `pg`.
- Index command dispatch through `\doind` / `\docind` and generated `\<xx>index` commands.
- Print path via `@printindex` reads sorted `\jobname.<xx>s` files.

### Conditional/config APIs
- Variable storage:
  - `@set`, `@clear`, `@value` backed by `\csname SET<var>\endcsname`.
- Conditionals:
  - `@ifset`, `@ifclear`, `@ifcommanddefined`, `@ifcommandnotdefined`.
- Always-true placeholders (`\makecond`) for TeX output path:
  - `iftex`, `ifnotdocbook`, `ifnothtml`, `ifnotinfo`, `ifnotlatex`, `ifnotplaintext`, `ifnotxml`.
- Ignored block commands via `\doignore`:
  - `@ifhtml`, `@ifinfo`, `@menu`, `@ignore`, `@xml`, etc.

### Inclusion/content capture APIs
- `@include` with filename catcode adaptation (`\filenamecatcodes`) and include-stack bookkeeping (`\pushthisfilestack`, `\popthisfilestack`, `\thisfile`).
- `@verbatiminclude` performs verbatim-mode include.
- Frontmatter capture/insert:
  - `@copying` + `@insertcopying`
  - `@publication` + `@insertpublication`

### Display and defun APIs
- Display/no-fill families and small variants:
  - `@example/@small...`, `@lisp`, `@display`, `@format`, `@flushleft`, `@flushright`, `@quotation`, `@indentedblock`, `@cartouche`, `@verbatim`, `@verb`.
- Defun/definition families via `\makedefun` metaprogramming:
  - `@deffn`, `@deftypefn`, `@defop`, `@deftypeop`, `@defvr`, `@deftypevr`, `@deftp`, and shortcut aliases (`@defun`, `@defmac`, `@defvar`, etc.).

### Runtime flags and control vars seen in this chunk
- PDF/engine flags: `\ifpdf`, `\ifxetex`, `\ifluatex`, `\ifpdforxetex`, `\ifpdfmakepagedest`, `\iftxiuseunicodedestname`.
- Environment/page flags: `\ifchapterpage`, `\iftopmarksaved`, `\iftocfileopened`, `\ifafterpartentry`, `\iflinkentrytext`.
- Index and dummy-expansion flags: `\ifdummies`, `\ifindexnofonts`, `\ifincodeindex`.
- Known feature flags checked with `\ifflagclear` include:
  - `txiindexescapeisbackslash`, `txiskipindexfileswithbackslash`, `txilinkindextext`
  - `txiindexlquoteignore`, `txiindexbackslashignore`, `txiindexhyphenignore`, `txiindexlessthanignore`, `txiindexatsignignore`
  - `txideftypefnnl`, `txidefnamenospace`, `txicodevaristt`, `txicodequoteundirected`, `txicodequotebacktick`

## Control Flow and Internal Mechanics

### 1) Boot/compatibility
- If `\fmtname` is missing, `plain` is input.
- Plain macros that Texinfo rebinds are preserved under `\ptex*` aliases.
- Catcodes/newline behavior and error line-number formatting (`\inputlineno`) are configured early.

### 2) Output routine and mark model
- Default output token register (`\defaultoutput`) routes to `\savetopmark` then `\onepageout{\pagecontents\PAGE}`.
- `\domark` serializes chapter/section/color state into one mark payload using `\ifcase` branches.
- Heading extraction uses:
  - `\gettopheadingmarks`, `\getbottomheadingmarks`, `\getcolormarks`.
- `\onepageout`:
  - applies binding offset by page parity,
  - computes chapter-page transitions (`\checkchapterpage`),
  - assembles headline/footline boxes,
  - emits optional PDF page destination,
  - ships body+footnotes and increments `\pageno`.

### 3) Argument parsing path
- `\parseargusing` enters `\obeylines` mode, reads rest-of-line, removes trailing `@comment` / `@c`, and normalizes spaces.
- Result is passed as a normal undelimited TeX argument to target macro.
- This parser underpins a large percentage of Texinfo commands in the chunk.

### 4) Conditional-ignore flow
- Ignored blocks use `\doignore{tag}` scanner with nesting count (`\doignorecount`) and delimiter search for `@end <tag>`.
- `@ifset`/`@ifclear` and command-defined conditionals branch to either execute body or invoke `\doignore`.
- `@end` checks `iscond.<name>` to avoid erroneous `\endgroup` for conditionals.

### 5) Index pipeline
- Index entries are written lazily: `\requireopenindexfile` opens output channels on first use.
- `\atdummies`/`\definedummies` prevent macro expansion during `\write` to auxiliary/index files.
- Entry normalization pipeline:
  - `\splitindexentry`, `\doindexsegment`, trimming (`\eatspaces`),
  - sort-key extraction (`@sortas`), see/seealso handling.
- Print pipeline:
  - `@printindex` checks sorted file existence/non-empty state,
  - reads sorted `.s` files (including compatibility branch for old backslash-escape format),
  - typesets in double-column mode with custom balancing (`\begindoublecolumns`, `\doublecolumnout`, `\balancecolumns`, `\enddoublecolumns`).

### 6) Sectioning and TOC flow
- `\genhead` computes absolute level from declared level + `\secbase` (`@raise/@lowersections`) and dispatches to numbered/appendix/unnumbered handlers.
- Validates edge cases:
  - appendix nested in non-appendix chapter,
  - numbered sections under unnumbered parents.
- Chapter/section commands update counters, assign section-mode command aliases, and route to `\chapmacro` / `\sectionheading`.
- TOC writer (`\writetocentry`) lazily opens `\jobname.toc`, writes entry tuple (title, number, node, folio), and enables per-page PDF destinations.
- `@contents`:
  - prepares roman-numbered contents pages,
  - computes max section-number widths (`\findsecnowidths`),
  - reads toc file for formatting,
  - optionally emits PDF outlines.

### 7) Engine-specific PDF behavior
- Engine detection branches for pdfTeX / LuaTeX / XeTeX.
- LuaTeX path defines `\directlua` helpers for UTF-16/PDF string escaping.
- XeTeX path uses `dvipdfmx` specials for destinations/outlines and Unicode handling.
- Non-PDF path stubs out link/destination/color commands to no-ops.

### 8) Environment and verbatim behavior
- `\nonfillstart` sets no-fill line discipline (`\obeylines`, space/tie behavior, indentation management).
- `@verbatim` typesets per-line boxed content with tab-stop expansion.
- `@verb` uses delimiter-driven scanner (`\doverb`) under altered catcodes.
- `@cartouche` captures content into a framed vtop and reinserts via `\addgroupbox`.

### 9) Defun heading rendering
- `\makedefun` auto-generates begin/end/continuation macros and header parser adapters.
- `\startdefun` and penalties `10002/10003` coordinate spacing and break preferences across consecutive def headers.
- `\printdefname` computes dynamic `\parshape` to reserve right-margin category labels and align wrapped argument lines.
- Parenthesis/bracket tracking (`\parencount`, `\brackcount`) yields warnings rather than hard errors.

## Data and State Structures
Notable registers and mutable state declared in this chunk include:
- Counters: `chapno`, `secno`, `subsecno`, `subsubsecno`, `appendixno`, `unnumberedno`, `secbase`, `absseclevel`, `pagecount`, `romancount`, `arabiccount`, `contentsendcount`, `itemno`, `doignorecount`, `colcount`, `parencount`, `brackcount`, `idxinitialno`, etc.
- Dimensions/skips: `txipagewidth/height`, `bindingoffset`, `chapheadingskip`, `secheadingskip`, `subsecheadingskip`, `tocindent`, `labelspace`, `contentsrightmargin`, `envskipamount`, `defbodyindent`, etc.
- I/O channels: `tocfile`, dynamically created index files (`<xx>indfile`), optional fallback temp writer `macscribble`.
- Boxes/toks: `headlinebox`, `footlinebox`, `groupbox`, `partialpage`, `balancedcolumns`, `verbbox`, and many temporary toks/boxes used in parsing and link/index formatting.

## Dependencies
- TeX runtime dependencies:
  - Plain TeX base macros.
  - Optional e-TeX primitive `\scantokens` (with fallback temp-file emulation).
  - Engine primitives for pdfTeX/XeTeX/LuaTeX branches.
- File-system/multi-pass dependencies:
  - `.toc`, raw index files (`.??`), sorted index files (`.??s`).
  - External `texindex` (or equivalent pipeline) expected between TeX passes.
  - User-provided files for `@include` / `@verbatiminclude`.

## Risks and Fragility Notes
- Heavy catcode manipulation means small changes can create non-local parse failures (especially in `@verbatim`, `@ignore`, `@tex`, macro scanning).
- Page-break correctness depends on delicate penalty/skip choreography (`10001`, `10002`, `10003` conventions, `\safewhatsit` interactions).
- Indexing relies on external sorted-file format and compatibility flags; stale or obsolete `.s` files can produce deferred failures (`\byeerror`).
- Fallback `\scantokens` temp-file path (`\jobname.tmp`) can be sensitive to parallel runs or stale artifacts.
- Include mechanisms execute TeX from referenced files directly; operationally powerful but unsafe for untrusted sources.

## Unresolved Cross-Chunk References
1. **Truncated at boundary**: chunk ends at line 8418 in the middle of trim-related helper comments/definitions; remaining logic is in `chunk-ec0753c8f903-00002-of-00002`.
2. **Macro subsystem incomplete here**: `@macro` support has begun (`\scanmacro`, `\scanexp`, `\macrolist`, trimming helpers), but full parse/definition/expansion lifecycle continues in next chunk.
3. **Trailing CR-trim helpers are partial**: `\eatleadingcrthen` setup starts near boundary; complete behavior and any callers beyond this point must be resolved in chunk 2.

## Chunk-local conclusion
This slice defines almost all core Texinfo TeX behavior up through early macro-infrastructure setup, with complete flows for output, headings, sectioning, TOC, indexing, conditionals, environment handling, and defun rendering. Final macro/trim internals are intentionally marked unresolved due to hard chunk truncation.
