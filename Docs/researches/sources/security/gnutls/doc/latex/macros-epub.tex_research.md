# Research: sources/security/gnutls/doc/latex/macros-epub.tex

Source group: `group-026535-663956a31dcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/doc/latex/.gitignore`
- **Purpose:** Ignores LaTeX build artifacts and many generated `.tex` chapter/API files so doc builds don’t pollute version control.
- **Important symbols/config:** Explicit entries for `gnutls.*` aux outputs, generated chapter files (e.g., `cha-*.tex`), generated API files (`*-api.tex`), and wildcard `invoke-*.tex`.
- **Dependencies:** Mirrors outputs produced by `Makefile.am` rules and TeX toolchain (`pdflatex`, `bibtex`, `makeindex`, `htlatex`).
- **Integration role:** Keeps generated/manual-transient docs out of commits while allowing source templates (`gnutls.tex`, `macros*.tex`, etc.) to stay tracked.
- **Risks:** Some listed files (e.g., generated chapter `.tex`) can hide accidental local edits if developers forget they’re generated/ignored.
- **Study notes:** Compare this ignore list with `clean-am` and generation targets to spot stale or missing artifact patterns.

## `sources/security/gnutls/doc/latex/Makefile.am`
- **Purpose:** Automake recipe for building GnuTLS manual outputs (PDF + EPUB) and generating intermediate API/chapter `.tex` content.
- **Important symbols/config:**
  - `TEX_OBJECTS`, `GEN_TEX_OBJECTS`, `SOURCE_GEN_FILES`, `PDF_FILES`, `PNG_FILES`.
  - Many `*.tex` generation rules from `../*.texi` via `../scripts/mytexi2latex`.
  - API extraction via `../scripts/gdoc -tex`, then `sort1.pl` / `split.pl`.
  - Dynamic tables: `error_codes.tex`, `algorithms.tex`, `alerts.tex` generated from build helpers (`errcodes`, `printlist`, `alert-printlist`).
  - `gnutls.pdf` target runs `sed -i 's/\@VERSION\@/$(VERSION)/g' $^`, then LaTeX/bib/index passes.
  - `epub.html` target uses `htlatex`, builds `epub/gnutls-epub.zip`.
- **Dependencies:** TeX stack (`pdflatex`, `bibtex`, `makeindex`, `htlatex`), shell utilities (`sed`, `zip`, `mv`, `cp`), doc scripts in `doc/scripts`, generated tools from parent dir.
- **Integration role:** Central orchestrator connecting C source/header comments and Texinfo chapters into distributable manuals.
- **Risks:**
  - In-place `sed -i` on all prerequisites can mutate generated/source inputs during build.
  - Multiple hardcoded relative paths; brittle if directory layout changes.
  - Toolchain assumptions (htlatex/zip availability) may break reproducibility.
- **Study notes:** Trace `split.pl` outputs into `functions/` and `enums/`; verify whether build is expected in-tree vs out-of-tree.

## `sources/security/gnutls/doc/latex/cover-epub.tex`
- **Purpose:** EPUB front matter cover/copyright page.
- **Important symbols/config:** Uses `\thispagestyle{empty}`, `\vspace*{\stretch{2}}`, centered title text, license notice text.
- **Dependencies:** Included by `epub.tex` via `\input{cover-epub}`.
- **Integration role:** EPUB-specific lightweight cover (logo include is commented out).
- **Risks:** Copyright years end at 2012 here, potentially inconsistent with PDF cover and current project history.
- **Study notes:** Compare with `cover.tex` to understand EPUB vs print/PDF legal/front-matter divergence.

## `sources/security/gnutls/doc/latex/cover.tex`
- **Purpose:** PDF/manual cover and acknowledgments page, including logo page.
- **Important symbols/config:** Contributor paragraph, ISBN, copyright ranges, FDL permission statement, `\includegraphics{../gnutls-logo.pdf}`.
- **Dependencies:** Included by `gnutls.tex`; depends on external logo PDF.
- **Integration role:** Primary print-style front matter for the book build.
- **Risks:** Static metadata (ISBN/copyright years/contributors) can become outdated.
- **Study notes:** Keep synchronized with release/legal updates and with EPUB variant where needed.

## `sources/security/gnutls/doc/latex/epub.tex`
- **Purpose:** Main LaTeX entrypoint for EPUB conversion flow.
- **Important symbols/config:**
  - `\documentclass{book}` plus packages tuned for `htlatex`.
  - `\DeclareGraphicsExtensions{.png}` for EPUB image path expectations.
  - Includes `macros-epub`, front matter, selected chapter inputs, appendices, index, bibliography.
- **Dependencies:** Generated chapter `.tex` from Makefile, `macros-epub.tex`, `fdl.tex`, `gnutls.bib`, PNG assets copied by make target.
- **Integration role:** EPUB-specific content assembly (subset/order differs from `gnutls.tex`).
- **Risks:** Chapter list includes `cha-tls-app`, while Makefile generation list emphasizes `sec-tls-app`; mismatch risk if expected file is absent.
- **Study notes:** Diff include list against `gnutls.tex` and generation targets to identify intentional content differences vs drift.

## `sources/security/gnutls/doc/latex/fdl.tex`
- **Purpose:** Full embedded GNU Free Documentation License text for the manual.
- **Important symbols/config:** Unnumbered chapter + TOC insertion, many manual section headings, heavy `\scriptsize` formatting, embedded URLs.
- **Dependencies:** Included by both `gnutls.tex` and `epub.tex`; relies on `hyperref`/`\url`.
- **Integration role:** Legal compliance artifact packaged directly in outputs.
- **Risks:** Large static legal text is high-friction to maintain; accidental edits could introduce legal inconsistencies.
- **Study notes:** Treat as controlled text; changes should be deliberate and reviewed with licensing policy.

## `sources/security/gnutls/doc/latex/gnutls.bib`
- **Purpose:** Bibliography database for standards papers, RFCs, books, and related references.
- **Important symbols/config:** BibTeX entries keyed by RFC/alias (e.g., `RFC5246`, `rfc9266`, `TLSPSK`), mixed entry types and formatting conventions.
- **Dependencies:** Consumed by `\bibliography{gnutls}` in both main documents.
- **Integration role:** Provides citation backing for protocol/history/security discussion chapters.
- **Risks:**
  - Inconsistent casing/key style and occasional metadata quality issues (typos, legacy URLs).
  - Some references are old drafts or moved resources; link rot risk.
- **Study notes:** Useful map of protocol scope covered by manual; modern RFC updates may need citation refresh.

## `sources/security/gnutls/doc/latex/gnutls.tex`
- **Purpose:** Main PDF/manual LaTeX book entrypoint.
- **Important symbols/config:**
  - `scrbook` + custom geometry/layout.
  - Extensive package set (`fancyhdr`, `quotchap`, `morefloats`, etc.).
  - Legacy font command compatibility (`\DeclareOldFontCommand` block).
  - Blue hyperlink config, `\input{macros}`, chapter/appendix include order, bibliography style `abbrv`.
- **Dependencies:** Generated chapters/APIs, `cover.tex`, `fdl.tex`, bibliography, logo/assets.
- **Integration role:** Canonical manual structure for printable/PDF distribution.
- **Risks:** Large include chain; missing generated files or package differences can break build. Legacy TeX compatibility code may mask modernization issues.
- **Study notes:** Compare chapter set with EPUB file to understand intentional omissions/additions (e.g., tokens/crypto/examples/upgrade).

## `sources/security/gnutls/doc/latex/macros-epub.tex`
- **Purpose:** EPUB-focused macro layer for formatting commands, function/enum snippet rendering, and environment behavior.
- **Important symbols/config:**
  - Core semantic macros (`\gnutls`, `\tls`, `\code`, `\command`, etc.).
  - `\showfunc*` helpers reading from generated `functions/` and `enums/`.
  - Commented-out framing around function/enum blocks (lighter EPUB output).
  - Selective suppression of sections via `\let ... =\comment` (arguments/examples/since).
- **Dependencies:** Requires generated `functions/*` and `enums/*`; used by `epub.tex`.
- **Integration role:** Controls how API documentation fragments are embedded in EPUB-friendly formatting.
- **Risks:** Macro indirection is complex; missing generated files or environment mismatches fail at compile time.
- **Study notes:** Compare with `macros.tex` to understand what formatting compromises were made for EPUB conversion.

## `sources/security/gnutls/doc/latex/macros.tex`
- **Purpose:** Primary macro/style definitions for PDF/manual build.
- **Important symbols/config:**
  - Same semantic command family as EPUB macros.
  - Framed presentation enabled for function/enum blocks.
  - Additional environments absent in EPUB variant: `functionDeprecated`, `functionWarning`, `functionLimitation`, `functionNote`.
  - `\showfunc*` helpers for grouped function signature rendering.
- **Dependencies:** Generated `functions/` and `enums/` content; loaded by `gnutls.tex`.
- **Integration role:** Defines manual’s API-doc visual presentation and reusable notation across chapters.
- **Risks:** Duplication with `macros-epub.tex` can cause drift (features/fixes added to one but not the other).
- **Study notes:** Candidate for refactoring shared base macros + format-specific overlays to reduce divergence.

