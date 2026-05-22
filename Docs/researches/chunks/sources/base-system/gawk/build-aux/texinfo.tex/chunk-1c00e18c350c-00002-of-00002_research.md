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
