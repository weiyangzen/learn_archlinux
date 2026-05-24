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
