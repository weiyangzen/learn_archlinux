# Research: sources/base-system/gawk/doc/it/texinfo.tex

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/gawk/doc/it/texinfo.tex`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/gawk/doc/it/texinfo.tex/chunk-53b6733e0b06-00001-of-00002_research.md` |
| 2 | 262144-394159 | `Docs/researches/chunks/sources/base-system/gawk/doc/it/texinfo.tex/chunk-53b6733e0b06-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-53b6733e0b06-00001-of-00002`

# Chunk Research Report

## 1) Scope and Boundary
- Target file: `sources/base-system/gawk/doc/it/texinfo.tex`
- Chunk id: `chunk-53b6733e0b06-00001-of-00002`
- Byte range analyzed: `0-262144`
- Approximate covered lines in decoded slice: `1-8420`
- Boundary status: this chunk **ends mid-macro definition** at line 8420 (`\def\addtomacrolistxxx#1{% ...`), so macro-processing internals are incomplete here and continue in chunk 2.

This chunk contains the bulk of Texinfo TeX macro runtime: parser primitives, command/environment dispatch, conditional handling, variable system, index write/read flow, sectioning and TOC generation, many display environments, `@def*` family layout, PDF/XeTeX integration paths, and start of `@macro` support.

## 2) Visible APIs, Commands, Config, and Data Surfaces

## 2.1 Core command parsing and execution surfaces
- `\parsearg`, `\parseargusing`, `\parseargdef` (around lines 428-470): line-based Texinfo argument parsing, comment stripping (`@comment`, `@c`), trailing-space trimming, then pass to command handlers.
- `\envdef`, `\envparseargdef`, `\end` (around 521-558): environment entry/exit machinery with environment consistency checks via `\checkenv`.
- `\include` + `\filenamecatcodes` + file stack (`\pushthisfilestack` / `\popthisfilestack`) (785-830): implements `@include FILE` with controlled catcodes and nesting state.
- `\bye` exists in this chunk (line ~977; not all internals re-listed here): end-of-run checks and closure pipeline.

## 2.2 Document variables and conditionals
- Variable API:
  - `@set`: `\set` (`\parseargdef`) with optional value (4760-4784).
  - `@clear`: `\clear` (4785-4792).
  - `@value{...}`: `\value` / `\expandablevalue` / `\dummyvalue` (4794-4833).
- Conditional API:
  - Pass-through/succeeding conditionals registered by `\makecond` (e.g., `iftex`, `ifnothtml`, `ifnotxml`) (4649-4666).
  - Ignored blocks: `@ifhtml`, `@ifinfo`, `@iflatex`, `@ignore`, etc., via `\doignore` nesting scanner (4667-4757).
  - Stateful checks: `@ifset`, `@ifclear`, `@ifcommanddefined`, `@ifcommandnotdefined` (4845-4903).
  - Compatibility variable: `\set txicommandconditionals` (4901-4904).

## 2.3 Indexing API/data surfaces
- Index definition and aliasing:
  - `@defindex`, `@defcodeindex`, `@synindex`, `@syncodeindex` (4932-4973).
  - Default indices declared: `cp`, `fn`, `vr`, `tp`, `ky`, `pg` (4946-4952).
- Entry emit path:
  - `\doind`/`\docind` and write implementations (5300+).
  - Lazy file open via `\requireopenindexfile` (5324-5338).
- Sort/control directives embedded in index text:
  - `@sortas`, `@seealso`, `@seeentry` extraction (5358-5431).
  - Segment splitting with `@subentry` and sort key derivation (`\splitindexentry`, `\doindexsegment`) (5374-5487).
- Output files and format:
  - Writes `\entry{sort}{page}{topic}[{subtopic}]` to `\jobname.??` files.
  - Read/print from sorted `\jobname.??s` in `@printindex` (5660-5751).
- Localized strings in this Italian variant:
  - `\putwordSeeAlso` redefined as `Si veda anche`; `\putwordSiVeda` used by `\seeentry` (5364-5369).

## 2.4 Sectioning, TOC, and navigation surfaces
- Top-level and sectional commands:
  - `@part` (`\part`), `@chapter`, `@appendix`, `@unnumbered`, `@centerchap`, `@top`.
  - `@section`, `@subsection`, `@subsubsection` variants for numbered/appendix/unnumbered modes (6430-6598).
- Structural controls:
  - `@raisesections`, `@lowersections` via `\secbase` and absolute level mapping (`\genhead`) (6342-6423).
  - chapter page behavior via `@setchapternewpage` with `off/on/odd` (6656-6674).
- Heading state surfaces:
  - `\thischapter`, `\thissection`, corresponding num/name macros, and mark-based updates (`\domark`, `\current*defs`) (258+ and 6687+).
- TOC outputs:
  - `\writetocentry` opens/writes `\jobname.toc` lazily (6948-6991).
  - `@contents` (`\contents`) and `@summarycontents`/`@shortcontents` (7136-7199).
  - TOC read-back path with width prepass (`\findsecnowidths`) and rendering entry macros (`\numchapentry`, `\numsecentry`, etc.) (7018-7375+).

## 2.5 PDF/XeTeX/image/link-related surfaces
- Engine and output integration in-chunk includes:
  - PDF destination/bookmark helpers: `\setpdfdestname`, `\setpdfoutlinetext`, `\pdfmkdest` (1351-1418).
  - PDF outlines generated from `.toc` re-read (`\pdfmakeoutlines` flow visible in this chunk) with destination naming and counts (1450+ / 1680+).
  - Image inclusion probes for `pdf/png/jpg/jpeg/JPG` for pdfTeX and XeTeX (`\dopdfimage`, `\doxeteximage`) (1300+, 1755+).
  - Color helpers and mark-coupled color restoration (`\setcolor`, `\currentcolordefs`) (1810+).

## 2.6 Display/environment and formatting surfaces
- Basic inline/spacing controls: `@*`, `@/`, `@-`, `@.`, `@!`, `@?`, `@w`, etc. (575+).
- Block environments:
  - `@group` (`\group` / `\Egroup`) with page-fit heuristics (625-670).
  - `@tex` raw-TeX escape environment with catcode reset and plain macro restoration (7405-7454).
  - Example-family nonfill environments (`@lisp`, `@example`, `@display`, `@format`, `@flushleft`, `@flushright`) via `\nonfillstart` and environment constructors (7600-7726).
  - `@quotation`, `@indentedblock` (7742+).
  - `@cartouche` boxed framing with custom corner font (`lcircle10`) lazily loaded (7514+).
  - Verbatim path: `@verb`, `@verbatim`, `@verbatiminclude` with tab expansion and catcode overrides (7800-7947).
- Frontmatter capture APIs:
  - `@copying` / `@insertcopying`, `@publication` / `@insertpublication` (7949-7983).

## 2.7 Definition-list (`@def*`) surfaces
- Generic defun pipeline:
  - `\startdefun`, `\printdefunline`, `\makedefun`/`\domakedefun` (7993+).
  - Command families include `@deffn`, `@defop`, `@deftypefn`, `@deftypeop`, `@defvr`, `@deftp`, and shortcut aliases (`@defun`, `@defvar`, etc.) (8120-8194).
- Formatting toggles:
  - `@deftypefnnewline on|off` via variable `SETtxideftypefnnl` (8099-8116).
- Special active-char rendering for signature punctuation:
  - `\activeparens`, `\parenbrackglyphs`, counter checks with warnings on unbalanced parens/brackets (8301-8369).

## 2.8 Macro-system entry point (partial)
- `@macro` support begins at end of chunk:
  - `\scantokens` fallback for non-e-TeX writes to `\jobname.tmp` (8375-8386).
  - `\scanmacro`, `\scanexp`, `\macrolist`, `\addtomacrolist` start here.
- Implementation is truncated mid-definition at line 8420; full behavior is deferred to chunk 2.

## 3) Data Model and Mutable Global State
Major mutable state visible in this chunk:
- File/runtime identity: `\thisfile` and include stack.
- Mark-driven heading state: `\currentchapterdefs`, `\currentsectiondefs`, `\prev*`, `\currentcolordefs`.
- Section counters: `\chapno`, `\secno`, `\subsecno`, `\subsubsecno`, `\appendixno`, `\unnumberedno`.
- Section mode flags: `\chapheadtype`, `\unnlevel`, `\secbase`.
- TOC/index IO state:
  - `\tocfileopened`, `\tocfile`, `\tocreadfilename`.
  - per-index write handles `\<xx>indfile`.
- Conditional/value namespace encoded as dynamic control sequences:
  - `SET<varname>` for `@set`/`@value`.
  - `iscond.<name>` for conditional registration.
- Formatting/env state:
  - `\thisenv` stack semantics via grouped environments.
  - skips, penalties, and suppress-indent controls.

## 4) Control Flow and Execution Pipelines

## 4.1 Parse-and-dispatch pipeline
1. Command reads rest-of-line using `\parsearg*`.
2. Line comments removed; trailing spaces normalized.
3. Handler macro invoked with cleaned argument.
4. For environment commands, `\startenvironment` grouping and `\end` enforce matching names (except registered conditionals).

## 4.2 Include pipeline
1. `@include` enters with filename catcode adjustments.
2. Pushes current `\thisfile` to manual stack.
3. Builds deferred `\input` outside local group to preserve definitions.
4. Pops file stack after include returns.

## 4.3 Conditional ignore scanner
1. `\doignore{kind}` enters verbatim-like line scanner with `@`/braces as ordinary.
2. Searches for matching `@end kind` while counting nested same-kind openings.
3. Exits at outermost close and consumes trailing newline cleanly.

## 4.4 Index write/read pipeline
1. User entry (`@cindex`, `@findex`, etc.) routes to `\doind`/`\docind`.
2. Index file opened lazily (`\jobname.<suffix>`).
3. Entry text split into segments/subentries; sort keys and see/seealso fields extracted.
4. `\entry{...}` emitted with page token/override and raw text payload.
5. Later `@printindex` opens sorted `.??s`, validates non-empty and escape format, then typesets in double columns.

## 4.5 Section/TOC pipeline
1. Sectioning command resolves effective level/type through `\genhead` and `\secbase`.
2. Counters update; `\chapmacro`/`\sectionheading` set `\thischapter`/`\thissection` definitions.
3. Marks emitted before and after heading breaks for page-top/page-bottom correctness.
4. TOC entry written (`\writetocentry`) with title, number, node, page.
5. `@contents`/`@summarycontents` later close toc writer, reopen `.toc`, optionally pre-scan widths, render entries, then restore page numbering mode.

## 4.6 PDF outline linkage flow
- For PDF/XeTeX paths, `.toc` is read to derive hierarchy counts and emit outline objects whose destinations tie back to node/page targets created during sectioning.

## 5) Dependencies and Integration Points

## 5.1 TeX engine/runtime assumptions
- Requires plain TeX bootstrap (`\input plain` when needed).
- Branches for e-TeX presence (`\scantokens` fallback when absent).
- Engine-specific hooks for pdfTeX/XeTeX/LuaTeX behavior throughout PDF/image/bookmark logic.

## 5.2 Filesystem and external tool coupling
- Reads source/includes via `\input`.
- Reads/writes auxiliary files:
  - `.toc`
  - unsorted index files (`.cp`, `.fn`, etc.)
  - sorted index files (`.??s`)
  - temporary macro scratch file `\jobname.tmp` in non-e-TeX path
- Expects external `texindex` (or equivalent wrapper tooling) between TeX runs to produce sorted index files.

## 5.3 Font/resource coupling
- Uses multiple TeX fonts and explicitly loads `lcircle10` only when `@cartouche` is used.
- Embedded/PostScript/PDF resource assumptions are present in font and PDF sections.

## 6) Risks, Failure Modes, and Maintenance Concerns
- Catcode sensitivity risk: extensive runtime catcode switching (`@`, spaces, braces, punctuation) can break if command ordering or grouping is altered.
- Global mutable state risk: many `\global` counter/definition updates; accidental grouping changes can silently desynchronize numbering or headings.
- Include and aux file trust boundary: `@include` and aux file `\input` execute TeX code; malformed or stale files can cause hard failures.
- Obsolete index-format behavior: explicit skip/error path for sorted index files with backslash escapes; build systems mixing old/new texindex can yield missing indexes.
- Temp-file collision risk: fallback `\scantokens` writes `\jobname.tmp`; concurrent same-job runs in same directory could interfere.
- Layout fragility around whatsits/penalties: code works around subtle TeX pagination edge cases (`\safewhatsit`, marker penalties). Regressions are easy when refactoring.
- Engine-specific branch drift: image/bookmark and encoding behavior differs by pdfTeX/XeTeX/LuaTeX; partial changes may break one engine only.

## 7) Unresolved or Cross-Chunk References
- Hard unresolved boundary at end of chunk:
  - `\addtomacrolistxxx` starts at line 8419-8420 but body is cut off.
  - Therefore full `@macro`/`@rmacro`/`@unmacro`/alias expansion/recursion behavior is incomplete in this chunk and must be read in chunk 2.
- Any later cleanup/finalization definitions after line 8420 (if present in full file) are out of scope here.

## 8) High-Value Inventory for Later Merge
- Foundational parser/environment primitives (`\parsearg*`, `\envdef`, `\end`) are in this chunk.
- Complete `@set`/`@clear`/`@value` and command conditional family (`@ifset`, `@ifclear`, `@ifcommand*`) are in this chunk.
- Most indexing pipeline from entry capture through `@printindex` is in this chunk.
- Most sectioning + TOC write/read/render and heading mark logic is in this chunk.
- Most display and verbatim environment implementations are in this chunk.
- `@def*` family formatting engine is in this chunk.
- `@macro` subsystem is only partially present; completion required from chunk 2 before per-file conclusions.

### Chunk 2: `chunk-53b6733e0b06-00002-of-00002`

# Chunk Research Report

- Worker slot: 32
- Chunk id: `chunk-53b6733e0b06-00002-of-00002`
- Source: `sources/base-system/gawk/doc/it/texinfo.tex`
- Byte range analyzed: `262144-394159`

## Scope Summary

This chunk contains major runtime infrastructure for Texinfo TeX processing:

- Macro system internals (`@macro`, `@rmacro`, `@linemacro`, `@alias`, `@unmacro`) including argument scanning, substitution, recursion handling, and 10+ argument support.
- Cross-reference subsystem (`@node`, `@anchor`, `@namedanchor`, `@xref/@pxref/@ref/@link`, aux-file I/O, float-aware xrefs).
- Insertions and footnotes, saved insertion routing, image support via `epsf.tex`, float/caption/list-of-floats logic.
- Localization (`@documentlanguage`), language pattern selection (`\txisetlanguage`).
- Encoding/Unicode pipeline: byte-wise vs native Unicode engine paths, UTF-8 sequence decoding, `@U{...}`, large `\DeclareUnicodeCharacter` mapping set.
- Page/layout presets (`@letterpaper`, `@afourpaper`, `@pagesizes`, etc.), microtype toggles, and late-stage Texinfo catcode/bootstrap (`\loadconf`, active chars, format startup hooks).

## Visible APIs / Commands / Data Contracts

## Macro-definition and expansion APIs

- `\macro`, `\rmacro`:
  - Parse macro name + optional `{params}`.
  - Build parameter mapping (`\macarg.<name>`).
  - Capture body via `\parsemacbody` / `\parsermacbody`.
  - Register macro in `\macrolist`, track original binding as `macsave.<name>`.
- `\unmacro` (`\parseargdef\unmacro`):
  - Restores original macro binding from `macsave.<name>`.
  - Clears `ismacro.<name>`, removes entry from macro list through `\unmacrodo`.
- `\linemacro`:
  - Parses whole-line style args and body ending in `@end linemacro`.
  - Defines invocation wrapper and late `\scantokens` body expansion.
- `\alias`:
  - Parses `lhs = rhs` with space normalization and globally aliases control sequence.

Internal data/state:

- Macro registry/state: `\macrolist`, `ismacro.<name>`, `macsave.<name>`.
- Argument metadata: `\paramno`, `\paramlist`, `\argl`, `macarg.<argname>`.
- For >=10 args: macro body saved in `mac.<name>.body`, recursion control `mac.<name>.recurse`.

## Cross-reference APIs

- Node/anchors:
  - `\node` sets `\lastnode`; `\donoderef` writes pending node refs.
  - `\anchor{NAME}`, `\namedanchor{NAME, XREFNAME}` call `\setref`.
- Ref generation:
  - `\xref`, `\pxref`, `\ref` route to `\xrefX[...]`.
  - `\link`/`\linkX` emit link without page number.
  - `\inforef` produces Info-style external reference text.
- Aux-file schema via `\setref`/`\xrdef`:
  - Stores `NAME-title`, `NAME-snt`, `NAME-pg`.
  - Floats additionally use `NAME-lof`.
  - Control-sequence keys are `\XR<name>`.
- Config command:
  - `\xrefautomaticsectiontitle on|off`.

Related state:

- `\iflinks`, `\ifhavexrefs`, `\ifwarnedxrefs`.
- Float magic discriminator string `\floatmagic` for xref-format branching.

## Footnotes, images, floats

- Footnotes:
  - `\footnote` auto-numbers (`\footnoteno`), emits marker, then `\dofootnote`.
  - Nested footnotes error through `\errfootnotenest`.
  - Insert redirection infra: `\startsavinginserts`, `\saveinsert`, `\checkinserts`.
- Images:
  - `\image` parses up to 5 user args (`filename,width,height,alt,ext` pattern).
  - Chooses backend:
    - `\dopdfimage` for pdf path,
    - `\doxeteximage` for XeTeX,
    - `\epsfbox{<name>.eps}` fallback.
  - One-time missing `epsf.tex` warning gating via `\ifwarnednoepsf`.
- Floats:
  - `@float` via `\dofloat`.
  - Caption APIs: `\caption`, `\shortcaption`.
  - Counter-per-float-type allocation via `\getfloatno`.
  - Xref integration via `\setref{label}{Yfloat}{...}`.
  - `\listoffloats{TYPE}` reads accumulated float list from aux-driven structures.

## Localization and encoding APIs

- `\documentlanguage{ll or ll_CC}`:
  - Attempts `txi-<arg>.tex`, then fallback before `_`.
  - Special-case for `en` avoids hard failure.
- `\txisetlanguage{name}{lefthyphenmin}{righthyphenmin}`:
  - Activates `\lang@<name>` if available, always updates hyphen mins.
- Unicode/encoding:
  - `\U{XXXX}` user-level codepoint output with engine-specific behavior.
  - Character-definition entrypoints:
    - `\DeclareUnicodeCharacterUTFviii`
    - `\DeclareUnicodeCharacterNative`
    - `\DeclareUnicodeCharacterNativeAtU`
  - Character table install selectors:
    - `\utfeightchardefs`
    - `\nativeunicodechardefs`
    - `\nativeunicodechardefsatu`
    - `\asciichardefs`

Engine capability flags:

- `\iftxinativeunicodecapable`
- `\iftxiusebytewiseio`
- `\ifpassthroughchars`

## Page/layout and typography APIs

- Layout presets:
  - `\letterpaper` (default), `\smallbook`, `\afourpaper`, `\afivepaper`, `\afourlatex`, `\afourwide`, `\bsixpaper`.
- Generic sizing:
  - `\internalpagesizes{...8 params...}`
  - `\pagesizes{TEXTHEIGHT[,TEXTWIDTH]}`
- Microtype:
  - `\microtypeON`, `\microtypeOFF`, command `\microtype{on|off}`.
  - Protrusion/expansion setup via `\mtsetprotcode`, `\mtfontexpand`, `\mtadjustprotcode`.

## Startup/bootstrap APIs

- `\turnoffactive`, `\normalturnoffactive`, `\otherbackslash`, `\texinfochars`.
- Config bootstrap:
  - `\newlineloadsconf` + newline hook to force early `\loadconf`.
  - `\loadconf` reads optional `texinfo.cnf`, restores parsing hooks and active chars.
- Format startup:
  - `\everyjob` emits Texinfo version and sets special `\eatinput` behavior.

## Control Flow and Execution Patterns

## 1) Macro definition flow

1. Parse macro declaration line (`\getargs`).
2. Parse arg list (`\parsemargdef`).
3. For 0..9 args, encode params directly as `#1..#n`.
4. For >=10 args:
   - Keep substitution hooks in body,
   - Collect arg values at call time (`\getargvals@`),
   - Place values into token registers,
   - `\edef` body once to substitute without expanding argument contents.
5. Persist macro with `\xdef` to survive grouped includes.

## 2) Xref persistence and resolution flow

1. During parse, `\setref` schedules writes of title/snt/page entries into `.aux`.
2. `\requireauxfile` lazily opens output `.aux` and imports prior `.aux` once via `\tryauxfile`.
3. Imported `@xrdef` entries define `\XR...` controls (`\xrdef`).
4. `\xrefX` retrieves values via `\getrefx`/`\refx`; emits warnings or placeholder if unresolved.
5. Floats use special title marker (`\floatmagic`) so display format switches from node-style to float-style.

## 3) Encoding flow

1. Engine detection sets native-unicode capability and I/O mode defaults.
2. Non-UTF-8 cases can force byte-wise I/O (`\setbytewiseio`) especially for XeTeX/LuaTeX.
3. UTF-8 byte sequences are decoded through active-byte macros (`\UTFviiiTwo/Three/FourOctets` families).
4. `\unicodechardefs` maps known codepoints to TeX sequences; missing glyphs can resolve via `\missingcharmsg` or errors depending on path.
5. `\documentencodingzzz{UTF-8}` is set near end of chunk for default input encoding.

## Dependencies and External Inputs

External files opened/read:

- `epsf.tex` (image support fallback path).
- `txi-<lang>.tex` localization files.
- `texinfo.cnf` site/user config.
- `\jobname.aux` for xref and float data round-tripping.
- `\jobname.<ext>` generic reader via `\readdatafile`.

Engine/platform primitives relied on:

- pdfTeX: `\pdfpageheight`, `\pdfpagewidth`, `\pdffontexpand`, `\pdfadjustspacing`, `\pdfprotrudechars`.
- XeTeX: `\XeTeXprotrudechars`, `\XeTeXinputencoding`, `\XeTeXdefaultencoding`, PDF specials.
- LuaTeX: `\directlua`, `\expandglyphsinfont`, `\adjustspacing`, `\protrudechars`.
- DVI/others: `\special{papersize=...}`.

Macro dependencies likely defined outside this chunk:

- Parsing/environment infra (`\parsearg`, `\envparseargdef`, `\checkenv`, `\scanmacro`, `\scanexp`, `\doignore`).
- Output/link helpers (`\startlink`, `\endlink`, `\setpdfdestname`, `\pdfmkdest`, `\safewhatsit`).
- Style/localization words (`\putword...` family), typography helpers (`\setleading`, `\textleading`, font macros).

## Risks and Edge Cases

- High-arity macro limits:
  - Explicit error path for >256 args without e-TeX.
  - Complex token-register substitution path for >=10 args is fragile under unusual token content.
- Width-based `Top` detection in cross-manual refs:
  - Uses box-width heuristic (`Top\kern7sp`), can theoretically false-match.
- Filename and spacing handling:
  - Comments note `\startxreflink` path handling ignores all spaces in filename argument.
- Active-char and catcode mutability:
  - Many global/local catcode switches (`\`, `_`, `+`, `"`, newline) can leak if control-flow is interrupted.
- Config/code injection surface by design:
  - `\loadconf` inputs `texinfo.cnf`; aux and language files are executable TeX.
- Unicode coverage incompleteness:
  - Many entries map to placeholders/missing-char messages; rendering fidelity depends on engine/font.
- Footnote constraints:
  - Nested footnotes are hard error.
  - Insert-saving mechanism does not support all raw `\insert<number>{...}` forms.
- Float implementation is non-floating:
  - Explicitly “always here”; semantics differ from true float placement expectations.

## Unresolved Cross-Chunk References

The following behaviors cannot be fully validated from this chunk alone and should be resolved against other chunk(s):

- Definitions of foundational parsers/macros used here (`\parsearg*`, `\scanmacro`, `\makecsname`, `\startenvironment`, `\definedummies`, `\atdummies`, `\entryinternal`, etc.).
- Output backend helpers for links/destinations and image commands (`\dopdfimage`, `\doxeteximage`, `\startlink`, `\endlink`).
- `\documentencodingzzz` and non-UTF encoding selectors outside this range.
- Any invariants around `\everyjobreset`, `\eatinput`, and format-dump boot order that begin earlier than this chunk.

## Notes for Merge Stage

- This report is chunk-local only and does not attempt to produce a merged per-file report.
- Significant Unicode tables are present in this chunk; merge logic should deduplicate repetitive mapping descriptions across sibling chunk reports.
