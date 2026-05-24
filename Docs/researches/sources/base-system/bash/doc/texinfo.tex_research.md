# Research: sources/base-system/bash/doc/texinfo.tex

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/doc/texinfo.tex`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/doc/texinfo.tex/chunk-2d0f92379638-00001-of-00002_research.md` |
| 2 | 262144-362217 | `Docs/researches/chunks/sources/base-system/bash/doc/texinfo.tex/chunk-2d0f92379638-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2d0f92379638-00001-of-00002`

# Chunk Research Report

- Worker slot: 28
- Chunk id: `chunk-2d0f92379638-00001-of-00002`
- Source: `sources/base-system/bash/doc/texinfo.tex`
- Byte range: `0-262144`
- Line span in extracted chunk: `1-8128`
- Scope note: This chunk covers Texinfo core bootstrap through the beginning of `@macro/@rmacro` expansion code; it ends in the middle of `\defmacro`.

## High-Level Module Map

The chunk is internally segmented by `\message{...}` markers:

1. `Loading texinfo` bootstrap and output/page core (lines 1-1097)
2. `pdf` backend behavior (lines 1098-1464)
3. `fonts` and typography system (lines 1465-2233)
4. `markup` behavior, quoting, URL/code formatting (lines 2234-2959)
5. `glyphs` and symbol/accent commands (lines 2960-3277)
6. `page headings` / title page / heading policies (lines 3278-3576)
7. `tables` and list environments (lines 3577-4130)
8. `conditionals` (`@ifset`, `@ifclear`, etc.) (lines 4131-4381)
9. `indexing` and two-column index output (lines 4382-5592)
10. `sectioning` chapter/section counters and heading production (lines 5593-6318)
11. `toc` write/read/format pipeline (lines 6319-6602)
12. `environments` (`@example`, `@verbatim`, etc.) (lines 6603-7174)
13. `defuns` family (`@deffn`, `@deftypefn`, etc.) (lines 7175-7578)
14. `macros` (`@macro`, `@rmacro`, `@unmacro`) initial machinery (lines 7579-8128)

## Visible APIs / Commands / Macros

This chunk defines many user-visible Texinfo command handlers (TeX macro layer).

1. Core parser/framework
- `\parsearg`, `\parseargdef`, `\parseargusing` parse end-of-line Texinfo arguments and remove trailing comments.
- `\envdef` / `\envparseargdef` establish `@foo ... @end foo` environment lifecycle.
- `\end` checks environment/conditional type and dispatches `\Efoo` end handlers.

2. File inclusion and document switches
- `\include` (`@include`) reads another file outside local grouping.
- `\setfilename` is intentionally ignored in TeX mode (`\let\setfilename=\comment`).
- `\bye` final TeX termination wrapper.

3. Page/output APIs
- `\cropmarks` toggles crop marks.
- `\onepageout` main per-page output routine; installs headers/footers/crop marks, index-safe context, optional pdf destination.
- `\finalout` disables overfull box rule marks.

4. Spacing and punctuation commands
- `\:`, `\*`, `\/`, `\.`, `\!`, `\?`, `\w` implement Texinfo punctuation semantics.
- `@frenchspacing on|off` parser via `\frenchspacing` command handler.

5. Option/config commands
- `@firstparagraphindent none|insert`
- `@fonttextsize 10|11`
- `@codequoteundirected on|off`
- `@codequotebacktick on|off`
- `@allowcodebreaks true|false`
- `@urefbreakstyle after|before|none`
- `@kbdinputstyle distinct|example|code`
- `@deftypefnnewline on|off`

6. Link and URL commands
- `\uref` / `\url` / `\email` (pdf-aware link behavior and line-break handling in URLs).

7. Heading/title controls
- `@headings off|on|double|single|after|doubleafter|singleafter`
- `@evenheading`, `@oddheading`, `@evenfooting`, `@oddfooting`, `@everyheading`, `@everyfooting`
- `@setchapternewpage off|on|odd`
- `@part`, `@chapter`, `@appendix`, `@unnumbered`, `@top`, section/subsection/subsubsection family.

8. TOC/index commands
- `@contents`, `@summarycontents`/`@shortcontents`
- `@defindex`, `@defcodeindex`, `@synindex`, `@syncodeindex`
- `@findex`, `@vindex`, `@cindex`, `@kindex`, `@tindex`, `@pindex`
- `@printindex`

9. Environment commands
- `@group`, `@cartouche`
- display family: `@lisp/@example`, `@display`, `@format`, `@flushleft`, `@flushright`
- paragraph-fill environments: `@quotation`, `@indentedblock`, `@ragged*`
- verbatim family: `@verb`, `@verbatim`, `@verbatiminclude`
- `@copying` / `@insertcopying`

10. Definition commands (`@def...`)
- `@deffn`, `@defop`, `@deftypefn`, `@deftypeop`, `@deftypevr`, `@deftypecv`, `@defvr`, `@defcv`, `@deftp`
- shortcuts: `@defun`, `@defmac`, `@defspec`, `@defvar`, `@defopt`, `@defmethod`, etc.

11. Macro system commands
- `@macro`, `@rmacro`, `@unmacro` front half plus scanner/context setup.
- Full expansion dispatcher (`\defmacro`) starts here but is cut off at chunk boundary.

## Configuration / Data Surfaces

1. Booleans and mode flags
- `\ifcropmarks`, `\ifpdf`, `\ifpdfmakepagedest`, `\ifallowcodebreaks`, `\ifurefurlonlylink`, `\ifrecursive`, `\ifdoingtypefn`, `\ifrettypeownline`, plus many implicit flags through `\csname SET...\endcsname` variables.

2. Layout and spacing tunables
- Page geometry registers: `\pagewidth`, `\pageheight`, `\bindingoffset`, `\normaloffset`, `\topandbottommargin`, `\cornerlong`, `\cornerthick`.
- Heading/section spacing: `\chapheadingskip`, `\secheadingskip`, `\subsecheadingskip`.
- Index/column layout: `\tocindent`, `\entryrightmargin`, `\doublecolumnhsize`, `\doublecolumntopgap`, penalties and skips for orphan protection.

3. Counter/state model
- Sectioning state: `\chapno`, `\secno`, `\subsecno`, `\subsubsecno`, `\appendixno`, `\unnumberedno`, `\secbase`, `\unnlevel`.
- Heading mark state is serialized through `\lastchapterdefs`, `\prevchapterdefs`, `\lastsectiondefs`, `\prevsectiondefs`, `\lastcolordefs`.
- TOC/page state: `\tocfileopened`, `\savepageno`, `\lastnegativepageno`.

4. Font profiles
- Two full font sets for text sizes 10pt/11pt (`\definetextfontsizex`, `\definetextfontsizexi`) and role-specific families (text/title/chapter/section/subsection/smaller/reduced).

5. Persistent file outputs in this chunk
- Writes/reads `\jobname.toc`.
- Writes/reads index files `\jobname.<ix>` / sorted `\jobname.<ix>s`.
- Fallback macro scanner in non-eTeX mode writes `\jobname.tmp`.

## Control Flow and Behavior

1. Argument parsing pipeline
- `\parseargusing` enters line-obeying mode, captures rest-of-line, strips `@comment`, `@c`, and internal `\texinfoc` markers, normalizes spaces/newlines, then dispatches to target macro with a clean brace argument.

2. Environment lifecycle and validation
- `\envdef` wraps each environment in a group and records current env in `\thisenv`.
- `\end` checks whether target is a conditional (`iscond.*` marker) vs real environment; real environments execute `\E<name>` and then `\endgroup`.

3. Page output lifecycle
- `\output` routes through `\onepageout{\pagecontents\PAGE}`.
- `\onepageout` computes offsets (including odd/even binding offset), materializes heading/footing boxes, runs writes in index-safe catcode context, ships page content, and advances page counter.
- Crop marks and optional pdf page destinations are injected during shipout.

4. PDF branch control
- `\ifpdf` is set only when `\pdfoutput` exists and is non-relax/non-zero.
- In PDF mode, the chunk defines link, destination, outline, color, and image loaders (file extension probing order: `.pdf`, `.PDF`, `.png`, `.jpg`, `.jpeg`, `.JPG`).
- In non-PDF mode, these paths are stubbed (`\pdfmkdest`, `\pdfurl`, `\setcolor`, etc.).

5. Index generation flow
- `@*index` commands route to `\dosubind`.
- `\dosubind` ensures index file is open, computes sort key with dummyized font/command expansion, writes `\entry{sort}{folio}{text}` records via `\write`.
- `@printindex` checks index-sorted file existence/non-emptiness, then typesets entries in double columns with balancing logic and orphan-avoidance penalties.

6. Sectioning/TOC interaction
- Chapter/section macros update section counters, build mark payloads (`\domark`), write TOC entries, then call `\donoderef` (defined later) so xref/pdf destinations can be tied to the heading location.
- `\contents`/`\summarycontents` close TOC write stream, read TOC back under data-file catcodes, and optionally build pdf outlines.

7. Display/verbatim environments
- `\nonfillstart` establishes non-filling line-based behavior for example-like environments.
- `@verbatim` uses line capture up to `@end verbatim`; `@verb` uses delimiter-based inline capture.
- `@verbatiminclude` reuses verbatim setup and inputs external file content directly.

8. Macro subsystem (partial in this chunk)
- If e-TeX lacks `\scantokens`, a temporary-file emulation is installed.
- Macro body scanning uses dedicated catcode contexts (`\macrobodyctxt`, `\macroargctxt`, `\macrolineargctxt`) and argument maps `macarg.*`.
- Support for 10+ arguments switches to token-register substitution logic.
- `\defmacro` starts its recursive/non-recursive case split but is truncated by chunk boundary.

## Dependencies

1. TeX engine / primitive dependencies
- Heavy use of TeX primitives: marks, shipout, catcode mutation, token registers, `\write`/`\openin`/`\openout`, box splitting, output routine overrides.
- Optional PDF primitives: `\pdfoutput`, `\pdfdest`, `\pdfoutline`, `\pdfimage`/`\pdfximage`, `\pdfobj`, `\pdffontattr`, etc.
- Optional e-TeX primitive: `\scantokens`.

2. External file/runtime dependencies
- `plain.tex` is loaded when running under initex.
- Includes and reads arbitrary user files via `@include` / `@verbatiminclude`.
- Generates and consumes TOC/index artifacts; expects external `texindex` pass for sorted index files.

3. Intra-file dependencies on definitions outside this chunk
- This chunk calls several macros that are not defined before byte 262144, notably:
  - `\donoderef`, `\iflinks`, `\setupdatafile`, `\readdatafile`, `\resetallfloatnos`
- These are resolved in the second chunk.

## Risks / Edge Cases

1. Catcode fragility
- Nearly every subsystem mutates catcodes; incorrect ordering or missing group boundaries can silently corrupt parsing/output.

2. Output routine complexity
- Index and double-column logic temporarily replaces `\output` multiple times; interaction bugs can manifest as lost marks, wrong headings, or overfull pages.

3. Multi-pass correctness requirements
- TOC and index rendering depend on generated auxiliary artifacts and repeated TeX runs.

4. Temp-file fallback for `\scantokens`
- Non-eTeX path writes/reads `\jobname.tmp`; this is sensitive to filesystem permissions and concurrent builds sharing `\jobname`.

5. PDF/non-PDF behavioral split
- Separate branches for linking/images/color increase divergence risk; e.g., pdf destination timing vs DVI output behavior.

6. Deferred/global side effects
- Widespread use of `\global` and `\xdef` means local changes can leak unexpectedly if grouping assumptions are violated.

## Unresolved Cross-Chunk References

The chunk ends mid-definition and leaves unresolved references that must be completed by chunk 2.

1. Truncated implementation
- `\defmacro` is cut off at line 8127 (incomplete recursive/non-recursive expansion logic).

2. Symbols referenced but not yet defined in this chunk
- `\braceorline` (called from `\defmacro`, not yet defined).
- `\norecurse` (referenced by comment/flow in many-arg macro path, definition appears later).
- `\passargtomacro` and downstream macro-call parser helpers (not yet present here).

3. Upstream services consumed by sectioning/TOC/index before definition
- `\donoderef`, `\iflinks`, `\setupdatafile`, `\readdatafile`, `\resetallfloatnos`.
- These unresolved names are expected to be defined in the second chunk and are required for full runtime behavior.

## Notes for Reconciliation

- This report is strictly limited to byte range `0-262144`.
- No per-file merged report was created.

### Chunk 2: `chunk-2d0f92379638-00002-of-00002`

# Chunk Research Report

- Worker slot: 32
- Chunk id: `chunk-2d0f92379638-00002-of-00002`
- Source: `sources/base-system/bash/doc/texinfo.tex`
- Byte range: `262144-362217`
- Scope note: This chunk starts in the middle of macro-definition machinery and ends near file-final backslash/active-character bootstrap logic.

## Visible APIs / Macros

This byte range defines or completes the following externally relevant TeX/Texinfo macros and behaviors.

1. Macro argument plumbing and aliasing
- `\norecurse#1`: saves macro state for non-recursive expansion control.
- `\passargtomacro#1#2`: normalized argument forwarding with doubled-backslash collapsing.
- Internal parser state machine helpers: `\look_ahead`, `\gobble_and_check_finish`, `\add_segment`, `\call_the_macro`, finish sentinels (`\_finish`, etc.).
- `\braceorline MAC`: one-arg dispatch between brace form and line form arguments.
- `\alias`: alias definition with space-tolerant `=` parsing (`\aliasxxx`, `\aliasyyy`).

2. Cross-reference and node APIs
- `\inforef`, `\inforefzzz`: Info-format reference text output.
- `\node`, `\donode`, `\dodonode`: node parsing and `\lastnode` capture.
- `\donoderef{TYPE}`: emits reference metadata for captured node.
- `\anchor{NAME}`: define arbitrary xref target at current position.
- `\setref{NAME}{SNT}`: central xref metadata writer (title/snt/page, plus PDF destination creation).
- `\xrefautomaticsectiontitle on|off`: toggle auto section-title behavior in xrefs.
- Ref commands: `\xref`, `\pxref`, `\ref` routed via `\xrefXX/\xrefXXX/\xrefX`.
- `\crossmanualxref`, `\xrefprintnodename` (override point for node display shape).
- Number/type formatters: `\Ynothing`, `\Yomitfromtoc`, `\Ynumbered`, `\Yappendix`.
- `\refx{NAME}{SUFFIX}`: runtime xref lookup with undefined handling.
- `\xrdef{KEY}{VALUE}`: aux-file callback to install xref values and float lists.

3. Aux-file lifecycle / validation toggles
- `\novalidate` (via `\linksfalse`) disables aux/index/xref style validation writes.
- `\requireauxfile`: one-time aux bootstrap and openout.
- `\tryauxfile`: reads prior aux if present and sets `\ifhavexrefs`.
- `\setupdatafile`, `\readdatafile{ext}`: defensive catcode sandbox for reading `.aux`/data files.

4. Footnote and insertion handling
- `\supereject` resets page and `\footnoteno`.
- `\footnote`, `\dofootnote`: numbered footnotes with spacing preservation and paragraph reset.
- Error helpers: `\errfootnotenest`, `\errfootnoteheading`.
- Insert-capture system for unsafe contexts:
  - `\startsavinginserts`, `\saveinsert`, `\savetobox`, `\checksaveins`, `\placesaveins`
  - `\newsaveins`, `\checkinserts`

5. Image API
- `\image` and `\imagexxx`: include figure with optional width/height and mode-sensitive spacing/centering.
- EPS dependency bootstrap (`epsf.tex` probing, one-time warning via `\ifwarnednoepsf`).

6. Float and list-of-floats APIs
- `\float ... \Efloat`: float body lifecycle, caption assembly, xref registration, saved-insert replay.
- `\caption`, `\shortcaption`, `\docaption`, `\defcaption`.
- `\getfloatno`: per-float-type counters and chapter-reset registration.
- `\Yfloat`: xref text for float refs.
- Float discriminator: `\floatmagic`, `\iffloat`, `\doiffloat`.
- `\listoffloats{FLOATTYPE}`, `\listoffloatsdo`, `\listoffloatsdoentry`.

7. Localization / encoding / Unicode APIs
- `\documentlanguage{lang_or_locale}` with locale fallback stripping `_REGION`.
- `\txisetlanguage{name}{lefthyphenmin}{righthyphenmin}`.
- Catcode helpers: `\setnonasciicharscatcode`, `\setnonasciicharscatcodenonglobal`.
- `\documentencoding{ENC}` for `US-ASCII`, `ISO-8859-1`, `ISO-8859-2`, `ISO-8859-15`, `UTF-8`.
- Character tables/macros:
  - `\latonechardefs`, `\latninechardefs`, `\lattwochardefs`.
  - UTF-8 machinery: `\UTFviiiTwoOctets`, `\UTFviiiThreeOctets`, `\UTFviiiFourOctets`, `\UTFviiiDefined`.
  - Unicode declaration/lookup: `\DeclareUnicodeCharacter`, `\U{XXXX}`, `\utfeightchardefs`.

8. Active-character and backslash bootstrap
- Typeface-sensitive emitters: `\ifusingtt`, `\ifusingit`.
- Active char definitions for `"`, `~`, `^`, `_`, `|`, `<`, `>`, `+`, `$`, `-`, and backslash handling.
- Context reset helpers: `\texinfochars`, `\turnoffactive`, `\normalturnoffactive`, `\rawbackslash`, `\otherbackslash`.
- Startup hack for `\input texinfo` compatibility:
  - `\enablebackslashhack`, `\eatinput`, `\fixbackslash`.
- Site config include hook: conditional input of `texinfo.cnf` in `\fixbackslash`.

## Configuration/Data Surfaces

1. Boolean flags and state
- Xref/aux state: `\iflinks`, `\ifhavexrefs`, `\ifwarnedxrefs`.
- Image availability warning: `\ifwarnednoepsf`.
- Image layout state: `\ifimagevmode`.

2. Persistent cross-reference data model (aux)
- Keys written/read as `XR<name>-title`, `XR<name>-snt`, `XR<name>-pg`, and for floats `XR<label>-lof`.
- Float-type index list stored as control sequence `\floatlist<safe_float_type>` containing `\do{...}` entries.

3. Counters and numbering
- `\footnoteno` for footnotes.
- Per-floattype counters created lazily as `<safe_type>floatno` and aliased through `\floatno`.
- Section/chapter counters consumed in `\Ynumbered`, `\Yappendix`, `\Yfloat`.

4. External file dependencies and formats
- Reads/writes `\jobname.aux`.
- Optional reads: `epsf.tex`, `txi-<lang>.tex` / `txi-<lang_prefix>.tex`, `texinfo.cnf`.

## Control Flow Summary

1. Xref generation lifecycle
- Node/anchor/float creation calls `\setref`.
- `\setref` writes deferred metadata into aux (title/snt immediately, page via shipout-safe write).
- Subsequent `\xref`/`\ref` resolve via `\refx` against loaded `XR...` symbols.
- Missing refs degrade to placeholder text and trigger either “rerun TeX” warning or specific undefined warning depending on `\ifhavexrefs`.

2. Float lifecycle
- `\float` enters a `\vtop`, captures type/label/location, starts insert-saving, optionally allocates/increments per-type counter, and sets special xref title marker (`\floatmagic=<type>`).
- `\caption`/`\shortcaption` populate deferred caption vars.
- `\Efloat` composes printable caption, writes list-of-floats aux entry, closes box, and replays saved inserts.

3. Encoding and character behavior
- `\documentencoding` switches high-byte catcodes and activates relevant mapping tables.
- UTF-8 path uses active-byte dispatch for 2/3/4-octet sequences and lookup control sequences in `u8:*` namespace.
- `\DeclareUnicodeCharacter` compiles codepoint mappings and additional `uni:XXXX` aliases used by `\U{}`.

4. Startup and catcode normalization
- End-of-file bootstrap (`\enablebackslashhack`) transiently tolerates `\input texinfo` header form.
- `\fixbackslash` restores expected active-char behavior and loads optional site config.

## Dependencies

1. Internal macro dependencies (defined outside or earlier in file)
- Heavy reliance on primitives/utilities not defined in this slice: `\parseargdef`, `\envparseargdef`, `\scanmacro`, `\macroargctxt`, `\macrolineargctxt`, `\parsearg`, `\unsepspaces`, `\indexnofonts`, `\atdummies`, `\safewhatsit`, `\pdfmkdest`, `\pdfmkpgn`, `\startlink`, `\endlink`, `\putword...` family, `\entry`, `\checkenv`, `\restorefirstparagraphindent`, etc.
- Uses preexisting punctuation/spacing helpers and typography commands (`\tie`, `\cite`, `\code`, `\smallfonts`, `\footstrut`, etc.).

2. External/runtime dependencies
- TeX engine primitives (catcodes, inserts, box operations, conditional expansion).
- Optional `epsf.tex` for non-PDF image inclusion.
- Language resource files `txi-*.tex`.
- Optional site config `texinfo.cnf`.

## Risks and Edge Cases

1. Fragile catcode/expansion context
- Many paths rely on exact catcode regimes (`@` as escape, active/non-active toggles). Small ordering changes can break parsing or aux stability.

2. Aux-file correctness and multi-pass behavior
- Correct xrefs require aux read/write consistency and repeated TeX runs.
- Unknown refs degrade to placeholder text and warnings.

3. Heuristic “Top” detection in cross-manual refs
- `\crossmanualxref` compares box widths (with `\kern7sp`) to detect `Top`; theoretically collision-prone with unusual fonts/content.

4. Filename and whitespace handling caveats
- Comments in `\xrefX` note known limitations with spaces in filename/node normalization for PDF destination derivation.

5. Insert preservation complexity
- Saved insert mechanism handles footnotes in vboxes/alignments, but interplay with future true floating behavior is explicitly marked as cautionary.

6. Unicode coverage incompleteness
- UTF-8 support is partial and macro-table driven; unsupported code points emit warnings/errors (`\UTFviiiDefined`, `\U`).
- Some mapped characters intentionally degrade to `\missingcharmsg{...}`.

7. EPS dependency behavior
- Missing `epsf.tex` silently drops images after one warning, which may hide rendering regressions in non-PDF modes.

## Unresolved Cross-Chunk References

Because this is chunk `00002-of-00002`, many referenced symbols are defined earlier (chunk 1) or in auxiliary included files. Unresolved here (not defined in this byte range) include:

1. Macro-system foundations
- `\parseargdef`, `\envparseargdef`, `\scanargctxt`, `\scanmacro`, `\getargvals@`, `\macrobody`, `\paramlist`, and related parser scaffolding.

2. Output and layout framework
- Sectioning counters/prefixes (`\chapno`, `\secno`, `\chaplevelprefix`, etc.), `\lastsection` management, TOC/index entry writer `\entry`.

3. PDF/backend hooks
- `\pdfmkdest`, `\pdfmkpgn`, `\startlink`, `\endlink`, `\dopdfimage`, `\txiescapepdf`, link color setup.

4. Language/wording token set
- `\putword...` localization macros and quote/markup setup (`\markupsetuplqdefault`, `\markupsetuprqdefault`).

5. Charset support utilities
- `\asciichardefs` (referenced by `\documentencoding`), plus numerous accent/symbol macros expected from base TeX/Texinfo setup.

6. Included resource contracts
- Structure/content expectations for `txi-*.tex`, `epsf.tex`, and `texinfo.cnf` are consumed but not defined in this chunk.

## Notes for Reconciliation

- This report is strictly chunk-scoped to byte range `262144-362217`.
- No merged per-file report was generated.
