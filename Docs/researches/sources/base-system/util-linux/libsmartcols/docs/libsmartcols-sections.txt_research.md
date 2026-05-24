# Research: sources/base-system/util-linux/libsmartcols/docs/libsmartcols-sections.txt

Source group: `group-009267-b7a9f2cfbd06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/libsmartcols/docs/.gitignore`
- **Purpose:** Ignores generated gtk-doc/doc build artifacts so only source inputs stay versioned.
- **Important config:** Patterns target scanner/report outputs (`*-decl*.txt`, `*-unused.txt`, etc.), intermediate metadata (`*.types`, `*.signals`, `*.stamp`), generated trees (`html/*`, `xml/*`, `tmpl/*`), and generated `version.xml`.
- **Dependencies implied:** gtk-doc toolchain outputs and doc build steps from `Makefile.am`.
- **Integration role:** Keeps doc generation reproducible in build dirs without polluting git status.
- **Risks:** Broad ignores like `xml/*` and `html/*` can hide accidentally added hand-edited files if contributors place source docs there.
- **Study notes:** Compare ignored files with gtk-doc targets and cleanup rules (`DISTCLEANFILES`) to ensure ignore scope matches real generated outputs.

### `sources/base-system/util-linux/libsmartcols/docs/Makefile.am`
- **Purpose:** Automake/gtk-doc build definition for libsmartcols API documentation.
- **Important symbols/configuration:**  
  - `DOC_MODULE=libsmartcols`, `DOC_MAIN_SGML_FILE=$(DOC_MODULE)-docs.xml`  
  - Source scan roots: `DOC_SOURCE_DIR=../src`, `HFILE_GLOB=.../libsmartcols.h`, `CFILE_GLOB=.../*.c`  
  - DB mode: `MKDB_OPTIONS=--sgml-mode --output-format=xml --name-space scols`  
  - Excludes private header: `IGNORE_HFILES=smartcolsP.h`  
  - Includes shared rules: `include $(top_srcdir)/config/gtk-doc.make`  
  - Version templating flow: `EXTRA_DIST += version.xml.in`, `DISTCLEANFILES += version.xml`
- **Dependencies:** Automake (>=1.10), gtk-doc scripts/rules, top-level autotools substitution for `version.xml`.
- **Integration role:** Connects libsmartcols source/header comments to generated XML/HTML reference docs in the util-linux build system.
- **Risks:** Path/glob drift (especially generated header path in `top_builddir`) can silently reduce scan coverage; SGML-mode setup is legacy-sensitive.
- **Study notes:** Verify where `version.xml` is generated and whether new public headers need updates to `HFILE_GLOB`/ignore lists.

### `sources/base-system/util-linux/libsmartcols/docs/libsmartcols-docs.xml`
- **Purpose:** Master DocBook document defining manual structure and included generated API chapters.
- **Important symbols/configuration:**  
  - External entity `version` from `version.xml` used in `<releaseinfo>`  
  - `xi:include` pages for modules (`table`, `column`, `line`, `cell`, `filter`, etc.)  
  - Versioned API indices (`api-index-2.27.xml` ... `api-index-2.40.xml`)
- **Dependencies:** DocBook XML DTD, XInclude support, generated `xml/*.xml` from gtk-doc, generated `version.xml`.
- **Integration role:** Final assembly point for library overview + generated API docs into one reference manual.
- **Risks:** Missing/renamed include files break doc build; per-version index list requires manual maintenance each release.
- **Study notes:** Cross-check included chapter files against section definitions and generated xml outputs for completeness.

### `sources/base-system/util-linux/libsmartcols/docs/libsmartcols-sections.txt`
- **Purpose:** gtk-doc symbol section map controlling API grouping and what appears in generated reference pages.
- **Important symbols/configuration:** Structured `<SECTION>/<FILE>` blocks for major API areas (`cell`, `column`, `table`, `table_print`, `filter`, etc.) and version macro `LIBSMARTCOLS_VERSION`.
- **Dependencies:** Must stay aligned with exported public symbols and inline docs in source/header files.
- **Integration role:** Drives chapter symbol lists, API index composition, and coverage diagnostics in gtk-doc outputs.
- **Risks:** Stale entries cause undeclared/unused/undocumented report noise; missing newly added symbols leads to incomplete published API docs.
- **Study notes:** Use this file as the canonical checklist when auditing doc/API drift across releases.

### `sources/base-system/util-linux/libsmartcols/docs/version.xml.in`
- **Purpose:** Template for docs version string injection.
- **Important symbols/configuration:** Single token `@VERSION@` for autotools substitution.
- **Dependencies:** Configure/build substitution pipeline that emits `version.xml`.
- **Integration role:** Feeds `libsmartcols-docs.xml` entity expansion so manual release info matches package version.
- **Risks:** If substitution is misconfigured, release info becomes stale or unresolved.
- **Study notes:** Confirm `@VERSION@` source and regeneration trigger on version bumps.

