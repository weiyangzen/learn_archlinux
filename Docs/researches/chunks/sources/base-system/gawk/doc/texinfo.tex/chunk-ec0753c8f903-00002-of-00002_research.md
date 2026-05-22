# Chunk Research Report

## Scope
- Source file: `sources/base-system/gawk/doc/texinfo.tex`
- Chunk id: `chunk-ec0753c8f903-00002-of-00002`
- Byte range: `262144-393460`
- Analysis constraint: Only this byte slice was inspected.
- Boundary note: The chunk starts mid-token/comment (`M off a string, then call #1`), so the first helper-comment context is partially truncated.

## Visible APIs / Config / Data

### Macro system APIs (Texinfo command handlers)
- `\macro`, `\rmacro`: define Texinfo macros, recursive and non-recursive variants.
- `\unmacro`: remove macro and restore previous binding from `macsave.*`.
- `\linemacro`: define macros that parse whole-line arguments ending at `\endlinemacro`.
- `\alias`: creates command alias with optional spaces around `=`.

### Cross-reference and link APIs
- `\node` / `\donode`: records node name into `\lastnode`.
- `\anchor`, `\namedanchor`: define xref destinations via `\setref`.
- `\xref`, `\pxref`, `\ref`: formatted cross references (`\xrefX` pipeline).
- `\link`: plain hyperlink text without page number.
- `\inforef`: Info-style reference formatting.
- `\xrefautomaticsectiontitle` (`on|off`): controls automatic section-title use in xrefs.

### Float/image APIs
- `\image`: image inclusion dispatch with engine-specific branches.
- `\float` + `\caption` + `\shortcaption`: displayed float content, numbering, labels.
- `\listoffloats`: emits list entries for a float type from aux data.

### Localization / encoding / unicode APIs
- `\documentlanguage`: loads `txi-<lang>.tex` or fallback locale stem (`xx_YY` -> `xx`).
- `\txisetlanguage{lang}{leftmin}{rightmin}`: sets TeX language/hyphenation minima.
- `\documentencoding`: switches encoding behavior (ASCII, ISO-8859-1/2/15, UTF-8).
- `\U{HEX}`: emit Unicode code point by mapping or native-engine fallback.

### Layout / typography APIs
- Page presets: `\letterpaper`, `\smallbook`, `\afourpaper`, `\afivepaper`, `\afourlatex`, `\afourwide`, `\bsixpaper`.
- `\pagesizes`: user-set textheight/textwidth wrapper.
- `\microtype{on|off}`: toggles protrusion/expansion where supported.

### Notable data/config structures in this chunk
- Macro metadata namespaces:
  - `macarg.*`, `macsave.*`, `ismacro.*`
  - for 10+ arg macros: `mac.<name>.body`, `mac.<name>.recurse`
- Xref namespaces:
  - `XR<target>-title`, `XR<target>-snt`, `XR<target>-pg`, and float `-lof`
- Aux flags:
  - `\iflinks`, `\ifhavexrefs`, `\ifwarnedxrefs`
- Unicode maps:
  - Latin1/Latin2/Latin9 byte maps
  - large `\unicodechardefs` table (ASCII, Latin Extended, Greek, math symbols, punctuation, combining marks)

## Control Flow

### 1. Macro definition and invocation pipeline
- `\macroxxx` parses macro signature (`\getargs`), counts arguments (`\parsemargdef`), enters macro-body catcode context, then reads body (`\parsemacbody` / `\parsermacbody`) and finalizes with `\macrodef`.
- Two invocation strategies:
  - `<10 args`: standard TeX parameter text (`#1...#9`) with generated helper control sequences.
  - `>=10 args`: deferred substitution path:
    - parse values (`\getargvals@`)
    - assign arg values into generated macros and token registers (`\putargsintokens@`)
    - expand body once through token registers (`\macvalstoargs@`)
    - execute via `\scanmacro`.
- Backslash handling for macro arguments (`\passargtomacro`) is expansion-based and collapses doubled backslashes through a small state machine (`\look_ahead`, `\gobble_and_check_finish`, `\add_segment`).

### 2. Xref lifecycle
- Definition phase:
  - `@node`, `@anchor`, `@namedanchor`, and labeled `@float` feed into `\setref`.
  - `\setref` writes `@xrdef` records to `\jobname.aux` when `\iflinks`.
- Read phase:
  - `\requireauxfile` lazily loads existing aux via `\tryauxfile` and opens new aux output.
  - `\xrdef` defines `XR...` control sequences and, for float refs, appends entries to `floatlist<type>`.
- Render phase:
  - `\xrefX` distinguishes float refs via `\iffloat` on magic title marker.
  - Node/anchor refs emit node name + optional page; cross-manual variants include manual or file name.
  - PDF/XeTeX link annotations created in `\startxreflink`.

### 3. Footnotes and insertion handling
- `\footnote` auto-increments `\footnoteno`, emits marker text, and calls `\dofootnote`.
- `\dofootnote`:
  - inserts into `\footins`,
  - blocks nested footnotes (`\errfootnotenest`),
  - resets paragraph/layout settings for stable footnote formatting.
- `\startsavinginserts` virtualizes `\insert` as `\saveinsert` so insertions inside boxed/alignment contexts can be captured and replayed later via `\checkinserts`.

### 4. Image and float flow
- `\image`:
  - if `epsf.tex` unavailable, one-time warning and image ignored.
  - otherwise parses args and dispatches by engine path (pdf/lua, xetex, epsf fallback).
- `\float` (`\dofloat`):
  - starts local float context in `\vtop` (non-floating “here” behavior),
  - computes `safefloattype`,
  - allocates/increments per-type counters (`\getfloatno`),
  - writes xref metadata for label,
  - `\Efloat` emits caption line and writes `-lof` aux text if label exists.

### 5. Encoding and unicode flow
- Engine capability detection sets:
  - `\iftxinativeunicodecapable` and `\iftxiusebytewiseio`.
- `\documentencodingzzz` dispatches:
  - ASCII: no-op.
  - ISO-8859-* encodings: non-ASCII chars active + encoding-specific byte mappings; native engines switch to bytewise I/O mode.
  - UTF-8:
    - native engines: active Unicode mappings via `\DeclareUnicodeCharacterNative`.
    - bytewise engines: active-byte UTF-8 sequence decoding (`\UTFviii*`) and mapping macros.
- `\setbytewiseio` alters XeTeX/LuaTeX input/output behavior for non-UTF8 documents.

### 6. End-of-file bootstrap in this chunk
- Default encoding forced to UTF-8 (`\documentencodingzzz{UTF-8}`).
- Active-character behavior installed for Texinfo syntax.
- `\newlineloadsconf` defers `\loadconf` until first newline/parse to allow flexible startup and optional `texinfo.cnf` loading.

## Dependencies

### External/runtime dependencies
- Optional files:
  - `epsf.tex` (image fallback path),
  - `txi-*.tex` localization files,
  - `texinfo.cnf` site config,
  - `\jobname.aux` for xref/listoffloats state.
- Engine-specific primitives:
  - XeTeX: `\XeTeXinputencoding`, `\XeTeXdefaultencoding`, specials.
  - LuaTeX: `\directlua` callback registration.
  - pdfTeX/LuaTeX: protrusion/expansion primitives.

### Internal dependencies unresolved in this chunk
- Parsing/environment helpers are used but defined elsewhere:
  - `\parsearg`, `\parseargdef`, `\envparseargdef`, `\parseargusing`, `\checkenv`, `\startenvironment`.
- Utility/state helpers defined outside this slice:
  - `\cslet`, `\addtomacrolist`, `\scanmacro`, `\makecsname`, `\atdummies`, `\definedummies`, `\setregularquotes`, `\unsepspaces`.
- PDF/link and filename helpers expected upstream:
  - `\pdfmkdest`, `\startlink`, `\endlink`, `\setpdfdestname`, `\getfilename`.

## Risks and Edge Cases
- Catcode sensitivity:
  - Macro parsing/execution depends on tightly controlled catcode regimes; nested/odd contexts can break assumptions.
- Divergent macro execution paths:
  - `<10` vs `>=10` arg pipelines are different and can drift behaviorally.
- eTeX requirement boundary:
  - Explicit error for macros with >256 args on non-eTeX path.
- Aux-pass dependency:
  - Unresolved xrefs during first run are expected; warnings emitted until rerun populates aux.
- Float/non-float discrimination:
  - Uses sentinel string (`!!float!!`) and parsing assumptions in `\iffloat`; malformed data could misclassify.
- Cross-manual “Top” heuristic:
  - `\crossmanualxref` uses width comparison with `Top\kern7sp`; heuristic, not semantic compare.
- Image fallback degradation:
  - Missing `epsf.tex` silently skips images after initial warning.
- Unicode coverage gaps:
  - Not all code points mapped; some produce `\missingcharmsg` or hard error in `@U`.
- Native non-UTF8 caveat:
  - Warning indicates XeTeX non-UTF8 aux handling limitations for non-ASCII.
- Startup hook fragility:
  - Deferred `\loadconf` via newline/parsearg interception is subtle and timing-dependent.

## Unresolved Cross-Chunk References
- Because the chunk starts mid-file and references preexisting infrastructure, these items must be resolved in chunk 1 or broader `texinfo.tex` context:
  - Parser/environment core (`\parsearg*`, `\startenvironment`, `\checkenv`)
  - Dummy/index infrastructure (`\atdummies`, `\definedummies`, `\indexnofonts`)
  - Link/PDF primitives (`\pdfmkdest`, `\startlink`, `\endlink`)
  - Global localization words (`\putword*` family, `\onword`, `\offword`)
  - Typography helpers (`\setleading`, `\normaldash`, quote controls, etc.)

## Contract Notes
- No web browsing was used.
- Only the requested byte range was analyzed.
- Only chunk output file under `Docs/researches/chunks/...` was modified.
- No per-file merged report was created.
