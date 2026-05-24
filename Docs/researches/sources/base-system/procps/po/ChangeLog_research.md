# Research: sources/base-system/procps/po/ChangeLog

Source group: `group-004373-b26fd554068c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/po/.gitignore`
- **Purpose:** Keeps gettext-generated and build-artifact files in `po/` out of version control.
- **Important symbols/config:** Patterns include compiled catalogs (`*.gmo`), generated makefiles (`Makefile*`, `Makevars.template`), gettext helper scripts (`boldquot.sed`, `quot.sed`, `remove-potcdate.*`), and stamp/intermediate files (`stamp-po`, `POTFILES*`).
- **Dependencies:** Tied to GNU gettext/autotools workflow that generates these files during `gettextize`, configure, and translation build steps.
- **Integration role:** Prevents noisy diffs and accidental commits of regenerated localization infrastructure.
- **Risks:** If upstream process changes generated filenames, stale ignore patterns may miss new artifacts or over-ignore useful files.
- **Study notes:** This file is a quick map of which `po/` files are source-of-truth vs generated.

## `sources/base-system/procps/po/ChangeLog`
- **Purpose:** Minimal historical note for gettext infrastructure updates.
- **Important symbols/config:** Single entry dated `2015-12-15` by `gettextize`, upgrading `Makefile.in.in` and `Rules-quot` to gettext `0.19.6`.
- **Dependencies:** Reflects GNU gettext tooling version alignment.
- **Integration role:** Documents provenance of translation build templates, useful when debugging generated makefile behavior.
- **Risks:** Very sparse; does not capture later tooling upgrades, so it is not a complete audit trail.
- **Study notes:** Treat this as a legacy breadcrumb, not an authoritative change history.

## `sources/base-system/procps/po/Makevars`
- **Purpose:** Defines gettext extraction/build variables for procps translations.
- **Important symbols/config:**
  - `DOMAIN = $(PACKAGE)` sets message domain to package name.
  - `subdir = po`, `top_builddir = ..` bind path layout.
  - `XGETTEXT_OPTIONS` includes `_`, `N_`, `P_:1,2`, `--no-wrap`, `--escape`, `--add-comments=Translation`.
  - `COPYRIGHT_HOLDER = Free Software Foundation, Inc.`
  - `MSGID_BUGS_ADDRESS = procps@freelists.org`
  - `EXTRA_LOCALE_CATEGORIES` left empty.
- **Dependencies:** GNU gettext toolchain (`xgettext`, msgmerge/msgfmt conventions), package build system variables (`PACKAGE`).
- **Integration role:** Central policy file controlling how translatable strings are extracted and who receives string-quality reports.
- **Risks:** Incorrect keyword config can silently miss strings; wrong bug address or domain can misroute translation maintenance.
- **Study notes:** `P_:1,2` indicates plural/context-aware extraction is expected in C sources.

## `sources/base-system/procps/po/de.po`
- **Purpose:** German localization catalog for procps-ng CLI tools and libraries.
- **Important symbols/config:**
  - Header metadata: `Project-Id-Version: procps-ng-4.0.6rc1`, `POT-Creation-Date: 2026-01-06`, `PO-Revision-Date: 2026-01-11`, `Language: de`, plural rule `nplurals=2; plural=(n != 1);`.
  - Source references span many modules: `free`, `pgrep/pkill`, `ps`, `top`, `vmstat`, `sysctl`, `watch`, `w`, etc.
  - Includes translator guidance-sensitive strings (especially `ps` help keywords/abbreviations) where translation affects runtime command parsing/help routing.
  - Contains formatting-critical entries: many `c-format`, width-limited headers, alignment hints, and escape-sequence-rich interactive `top` help text.
- **Dependencies:** Generated from POT and maintained with gettext tools; tightly coupled to C source msgids and option semantics in procps binaries.
- **Integration role:** User-facing UX layer for German locales across the entire procps toolset, including diagnostics, help text, and TUI strings.
- **Risks:**
  - Some entries are still untranslated (`msgstr ""`) or marked fuzzy, which can degrade UX consistency.
  - Option/help tokens in `ps` and `top` have behavioral impact; incorrect translation can break discoverability or command behavior.
  - Width/format constraints (`%s`, `%d`, fixed-length headers, no-wrap assumptions) risk truncation or runtime formatting issues if edited carelessly.
- **Study notes:**
  - Prioritize QA on high-impact command paths (`ps`, `top`, `pgrep`, `sysctl`) and on `c-format` correctness.
  - Watch for untranslated technical phrases in low-level error paths (library/stat failures), which may indicate incomplete sync after recent POT updates.
  - The file shows active maintenance through 2026, so drift is likely from recent upstream string churn rather than abandonment.

