# Research: sources/base-system/procps/po-man/Makefile.am

Source group: `group-004385-9a9e8792d15c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/po-man/Makefile.am`

- **Purpose:** Automake logic for generating, packaging, installing, and uninstalling translated procps man pages via `po4a`.
- **Important symbols/configuration:**
  - `src_MANS`: all upstream man sources (`$(top_srcdir)/man/*.[1-9]`) used to build `procps-man.pot`.
  - `inst_MANS`: curated install set, expanded by feature/platform conditionals (`CYGWIN`, `BUILD_*`, `WITH_NCURSES`).
  - `LINGUAS_DIST`: parsed from `po4a.cfg` `[po4a_langs]`; `LINGUAS ?= $(LINGUAS_DIST)` allows user override.
  - `PO4A_OPTS`: standard po4a metadata and source/dest dirs; `man.stamp` is a manual stamp workaround.
- **Dependencies:**
  - Build tools: `make`/Automake, `sed`, shell loops.
  - i18n tools: `po4a`, `po4a-gettextize`.
  - Parent dir targets: `install-man` / `uninstall-man` in `..`.
- **Integration role:**
  - `all-local-yes: man.stamp` ties translation generation into local build when `USE_PO4A` is enabled.
  - `install-data-local` installs per-language translated man pages under `$(mandir)/<lang>`.
  - `dist-hook` ensures translation artifacts (`*.po`, `*.add`, per-lang dirs, `man.stamp`) are shipped in tarballs.
- **Risks / maintenance concerns:**
  - `inst_MANS` and `po4a.cfg` are separate lists; drift can cause untranslated-but-installed pages or configured-but-never-installed pages.
  - Conditional install matrix (`CYGWIN`, `BUILD_*`) can hide translation gaps by platform/feature.
  - `man.stamp` workaround can go stale if not manually cleaned when sources/config change.
- **Study notes:**
  - Update translated output: `rm po-man/man.stamp && make -C po-man man.stamp`.
  - Update PO/POT: `make -C po-man update-po`.
  - Installation selects only files that actually exist in build or source tree for each language.

## `sources/base-system/procps/po-man/po4a.cfg`

- **Purpose:** Declarative po4a mapping from English man sources (`../man/*.?`) to per-language translated outputs and PO files.
- **Important symbols/configuration:**
  - `[po4a_langs]`: `de fr pl pt_BR ro sv uk zh_CN` (authoritative language set consumed by `Makefile.am`).
  - `[po4a_paths]`: shared template `procps-man.pot` + per-language `$lang.po`.
  - Repeated `[type: man]` entries map each source man page to `$lang/$lang/<page>`.
  - `add_$lang:?add_$lang/$lang.add`: optional per-language additive fragments.
  - `opt:"-k 80"` applied uniformly per page (po4a keep/threshold behavior).
- **Dependencies:**
  - Requires corresponding upstream man pages in `../man/`.
  - Requires po4a parser support for `man` format and optional addendum files.
- **Integration role:**
  - Serves as single source for language list and translation mappings used by `man.stamp`/`update-po`.
  - Drives generation of `procps-man.pot` + language PO/translated man outputs consumed by install/dist steps.
- **Risks / maintenance concerns:**
  - Static page list can diverge from conditional install list in `Makefile.am` (notably newly added/conditional man pages).
  - Missing `add_$lang` content is optional, so localization quality may vary silently by language.
  - If a mapped source man page is renamed/removed upstream, po4a runs fail or produce partial outputs.
- **Study notes:**
  - Treat `[po4a_langs]` as policy surface: changing it affects build, install, and distribution behavior.
  - When adding/removing man pages, update both `po4a.cfg` mappings and `Makefile.am` install logic together.

