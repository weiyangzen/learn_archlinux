### `sources/security/gnupg/build-aux/texinfo.tex` (chunk `00002-of-00002`)

**Purpose (from this chunk)**
- Defines core page-layout presets and runtime character-category behavior for Texinfo-on-TeX.
- Sets default paper/layout (`\letterpaper`) and installs active-character/backslash handling needed for Texinfo source parsing and rendering.

**Important symbols and configuration**
- Layout helpers:
  - `\setemergencystretch`: sets `\emergencystretch` relative to `\hsize` (line-breaking resilience).
  - `\internalpagesizes{...}`: central setter for text area, offsets, binding, top skip, physical page size; also updates PDF page size when `\ifpdf`.
- Preset page modes:
  - `\letterpaper`, `\smallbook`, `\smallerbook`, `\afourpaper`, `\afivepaper`, `\afourlatex`, `\afourwide`.
  - `\pagesizes` parser (`\parseargdef`) allows custom textheight/[textwidth] override.
- Typography/layout knobs touched by presets:
  - `\parskip`, `\textleading`, `\tolerance`, `\hfuzz`, `\defbodyindent`, `\contentsrightmargin`, `\tableindent`, `\lispnarrowing`.
- Catcode and active-character system:
  - Normal forms: `\normaldoublequote`, `\normaltilde`, `\normalunderscore`, etc.
  - Conditional renderers: `\ifusingtt`, `\ifusingit`.
  - Active definitions for `" ~ ^ _ | < > + $` and especially `\` (backslash).
  - Transition/control macros: `\otherifyactive`, `\turnoffactive`, `\normalturnoffactive`, `\rawbackslash`, `\otherbackslash`, `\fixbackslash`, `\eatinput`.

**Dependencies visible in chunk**
- TeX primitives: `\catcode`, `\chardef`, `\fontdimen`, `\hsize`, `\vsize`, `\voffset`, `\topskip`, `\pdfpageheight`, `\pdfpagewidth`, etc.
- Assumes surrounding Texinfo macro environment provides symbols such as `\parseargdef`, `\setleading`, `\textleading`, `\ifpdf`, and `@...`-prefixed control sequence style.

**Integration role**
- Acts as low-level formatting/parsing substrate for Texinfo documents in the GnuPG build pipeline.
- Presets determine output geometry for different publication targets; catcode machinery ensures Texinfo syntax and literal character rendering coexist correctly, including `.fmt` preloaded-format workflows.

**Risks / fragility**
- Heavy global state and catcode mutation: ordering-sensitive; small changes can break parsing/rendering in non-obvious ways.
- Backslash bootstrap logic (`\eatinput`/`\fixbackslash`) is delicate; failure can cause early-file parse errors.
- Font-dependent heuristics (`\ifusingtt`, `\ifusingit`) may misbehave with non-CM/custom fonts.
- PDF sizing only under `\ifpdf`; engine/path differences could lead to mismatched physical page dimensions.
- Preset constants are printer/workflow tuned (notably A4 comments); portability may require manual recalibration.

**Study notes**
- Read this in two passes:
  1. Page geometry path: `\internalpagesizes` -> preset macros -> default `\letterpaper`.
  2. Tokenization path: normal char defs -> active char defs -> `.fmt` compatibility toggles.
- For debugging, track catcodes of `_`, `+`, and `\` at each stage (`\otherifyactive`, `\fixbackslash`, `\turnoffactive`).
- Treat this chunk as late-stage initialization/runtime behavior; earlier file sections likely define prerequisite Texinfo macros and registers.
