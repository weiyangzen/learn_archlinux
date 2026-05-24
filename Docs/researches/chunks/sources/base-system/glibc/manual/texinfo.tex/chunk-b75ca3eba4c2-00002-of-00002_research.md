## CHUNK Notes: `sources/base-system/glibc/manual/texinfo.tex` (chunk-b75ca3eba4c2-00002-of-00002)

### Purpose
This chunk implements most of Texinfo’s TeX-side runtime: macro definition/expansion (including high-arity macros), cross-reference persistence via `.aux`, float/image/footnote handling, language/encoding setup (Latin/UTF-8/native Unicode), page layout presets, and final catcode/input-mode activation.

### Important symbols and configuration
- Macro engine:
  - `\unmacro`, `\parsemargdef`, `\defmacro`, `\getargvals@`, `\macvalstoargs@`.
  - Distinguishes `<10` vs `>=10` parameters; high-arity path uses token registers (`\toksN`) and a second expansion pass.
  - One-arg path uses `\braceorline` + `\passargtomacro` to support `{...}` or line argument styles.
- Cross-references:
  - Writers/readers: `\setref`, `\refx`, `\xrdef`, `\requireauxfile`, `\tryauxfile`.
  - Types: `\Ynothing`, `\Ynumbered`, `\Yappendix`, `\Yfloat`.
  - Xref formatting and PDF/XeTeX link generation in `\xrefX`.
- Insertions:
  - Footnotes: `\footnote`, `\dofootnote`, nested-footnote guard.
  - Saved insertions for boxed/alignment contexts: `\startsavinginserts`, `\saveinsert`, `\checkinserts`.
- Figures/floats/images:
  - `\image` + `epsf.tex` fallback warning.
  - `\float`/`\caption`/`\shortcaption`/`\listoffloats` with per-type counters and aux-backed LOF entries.
- Localization/encoding:
  - `\documentlanguage` loads `txi-<lang>.tex` with locale fallback (`de_DE` -> `de`).
  - `\documentencoding` dispatches ASCII, ISO-8859-1/2/15, UTF-8.
  - Unicode machinery: `\DeclareUnicodeCharacter...`, UTF-8 byte-sequence parser, native XeTeX/LuaTeX handlers, `@U` support.
- Page/layout setup:
  - `\internalpagesizes`, presets (`\letterpaper`, `\afourpaper`, `\smallbook`, etc.), `\pagesizes`.
  - Typographic penalties and line-breaking controls (`\widowpenalty`, `\clubpenalty`, `\setemergencystretch`).
- Final input mode:
  - Activates/deactivates special chars and backslash behavior (`\turnoffactive`, `\normalturnoffactive`, `\fixbackslash`, `\enablebackslashhack`), and optional `texinfo.cnf` load.

### Dependencies
- Engine-specific branches for TeX/pdfTeX/XeTeX/LuaTeX (`\ifpdf`, `\XeTeXrevision`, `\luatexversion`).
- External files:
  - `epsf.tex` for EPS images.
  - `txi-*.tex` language files.
  - `\jobname.aux` for xrefs/floats.
  - optional `texinfo.cnf` for site-wide defaults.
- Relies heavily on prior definitions in same file (context/catcode helpers like `\macroargctxt`, `\scanmacro`, `\indexnofonts`, `\markupsetup*`, etc.).

### Integration role
This is the core “execution layer” of `texinfo.tex`: it connects parsed Texinfo commands to TeX behavior, persists document metadata across runs, adapts output/link behavior per engine, and finalizes character/catcode semantics so source text is interpreted in Texinfo mode.

### Risks and edge cases
- Catcode fragility: many behaviors depend on exact catcode state; small edits can break parsing subtly.
- Macro complexity: high-arity and backslash-compression paths are expansion-heavy and hard to debug.
- Multi-pass correctness: xrefs/floats require `.aux` convergence; first pass can be incomplete.
- Encoding pitfalls:
  - Non-UTF-8 with XeTeX warns about aux-file non-ASCII limitations.
  - Partial Unicode coverage uses fallback warnings (`not defined`, `missingcharmsg`).
- Footnote constraints: nested footnotes unsupported; special handling needed in boxes/alignments.
- `@image` silently degrades (warn-once) when `epsf.tex` missing.

### Study notes
- Read this chunk in functional blocks: macro engine -> xrefs -> insertions/floats -> encodings -> catcode bootstrap.
- For debugging, inspect emitted `.aux` (`@xrdef{...}` lines) first; many runtime issues surface there.
- When changing encoding or active-char behavior, test on all engines (pdfTeX, XeTeX, LuaTeX) because branches diverge significantly.
