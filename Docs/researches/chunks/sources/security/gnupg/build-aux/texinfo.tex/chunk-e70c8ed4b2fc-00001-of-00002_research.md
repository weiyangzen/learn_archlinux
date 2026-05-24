### `sources/security/gnupg/build-aux/texinfo.tex` (chunk 1/2)

**Purpose**
- Core Texinfo TeX macro runtime used to typeset `.texi` manuals into DVI/PDF.
- Acts as a full formatting engine: parsing `@` commands, page building, headings/TOC/indexes, cross-references, floats, tables, conditionals, and encoding support.

**Important symbols/configuration**
- Version/init: `\texinfoversion`, `\everyjob`, many `\let` saves of plain TeX primitives.
- Parsing framework: `\parsearg`, `\parseargdef`, `\envdef`, `\end`, `\checkenv`.
- Page/output: `\output`, `\onepageout`, crop marks (`\ifcropmarks`), binding offset, headline/footline boxes.
- PDF path: `\ifpdf`, `\dopdfimage`, `\pdfmkdest`, `\pdfmakeoutlines`, link coloring, URL handling.
- Fonts: `\setfont`, size profiles (`\definetextfontsizexi`, `\definetextfontsizex`), style switchers (`\textfonts`, `\chapfonts`, etc.), OT1 ToUnicode CMaps.
- Structure: section counters (`\chapno`, `\secno`, etc.), heading dispatch (`\genhead`), TOC writers/readers.
- Indexing/xref: `\newindex`, `\doind`, `\dosubind`, `\setref`, `\xrefX`, aux/toc/index file IO.
- Locale/encoding: `@documentlanguage`, `@documentencoding`, Latin1/2/9 + UTF-8 character maps via `\DeclareUnicodeCharacter`.

**Dependencies**
- Plain TeX base (`\input plain` fallback).
- Optional pdfTeX primitives (`\pdfoutput`, `\pdfoutline`, `\pdfximage`, etc.).
- Optional files: `pdfcolor.tex`, `epsf.tex`, `texinfo.cnf`, `txi-<lang>.tex`.
- External toolchain expectations: repeated TeX runs + `texindex` for sorted indexes.
- Reads/writes build artifacts: `.aux`, `.toc`, `.cp/.fn/.vr/...` index files.

**Integration role**
- Vendored in `build-aux` to provide reproducible doc formatting independent of system Texinfo version.
- Critical for building/managing GnuPG manual outputs and cross-reference/index correctness during documentation builds.

**Risks / sharp edges**
- Heavy global catcode/state mutation; macro ordering and grouping bugs can cascade.
- Complex output routine/penalty logic (page breaks, inserts, footnotes, headings) is fragile.
- Silent fallback behavior (missing aux/xref/image support) can degrade output quality without hard failure.
- File inclusion commands (`@include`, `@verbatiminclude`) trust filesystem paths from source.
- Backward-compat branches (older TeX/pdfTeX) increase maintenance/test complexity.

**Study notes**
- Read this file subsystem-first: parsing/envs → output/page builder → sectioning/TOC/index/xref → PDF path → encoding/macros.
- For debugging doc build issues, focus first on: `\parsearg*`, `\sectionheading/\chapmacro`, `\writetocentry`, `\dosubindwrite`, `\setref`, and `\safewhatsit`.
- This chunk ends mid-formatting defaults; remaining behavior likely continues in chunk 2/2.
