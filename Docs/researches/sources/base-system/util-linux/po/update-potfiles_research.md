# Research: sources/base-system/util-linux/po/update-potfiles

Source group: `group-009287-d908e86c3c76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/po/.gitignore`
- **Purpose:** Ignore generated gettext/PO build artifacts and helper files in `po/` so translation tooling output is not committed.
- **Important symbols/configuration:** Pattern list includes compiled catalogs (`*.gmo`), generated makefiles (`Makefile*`, `Makevars.template`), gettext helper scripts (`*.sed`, `*.sin`, `Rules-quot`), and stamp/intermediate files (`stamp-po`, `POTFILES*`).
- **Dependencies:** Tied to GNU gettext/autotools-style workflows that generate these filenames.
- **Integration role:** Keeps VCS clean while allowing translation update/build pipelines to regenerate files deterministically.
- **Risks:** `POTFILES` and `POTFILES.in` are ignored; if project policy expects tracked `POTFILES.in`, this can hide drift unless managed intentionally.
- **Study notes:** Compare with repo policy for whether `POTFILES.in` is source-of-truth or fully generated.

## `sources/base-system/util-linux/po/LINGUAS`
- **Purpose:** Declares enabled translation locales for message catalog processing.
- **Important symbols/configuration:** One locale code per line; includes regional variants like `pt_BR`, `zh_CN`, `zh_TW`.
- **Dependencies:** Used by gettext tooling (`msgfmt`, `msgmerge`, install rules) to decide which `.po` files are active.
- **Integration role:** Controls translation coverage and which language catalogs are built/distributed.
- **Risks:** Stale entries can cause build warnings/failures if matching `.po` files are missing; missing entries can silently exclude existing translations.
- **Study notes:** Verify this list matches actual `.po` files and release expectations.

## `sources/base-system/util-linux/po/Makevars`
- **Purpose:** Defines gettext variables for the `po/` directory (primarily autotools/gettext infrastructure).
- **Important symbols/configuration:**
  - `DOMAIN = $(PACKAGE)` message domain naming.
  - `subdir = po`, `top_builddir = ..` path context.
  - `XGETTEXT_OPTIONS = --keyword=_ --keyword=N_ --keyword=P_:1,2` extraction keywords.
  - `MSGMERGE_OPTIONS = --no-wrap --previous` merge behavior.
  - `COPYRIGHT_HOLDER` and `MSGID_BUGS_ADDRESS` metadata for POT headers/reporting.
  - `EXTRA_LOCALE_CATEGORIES` left empty.
- **Dependencies:** GNU gettext toolchain (`xgettext`, `msgmerge`) and package build metadata (`PACKAGE`).
- **Integration role:** Central policy for string extraction/merge semantics and translator-facing metadata.
- **Risks:** Incorrect keyword options can miss translatable strings; metadata can become stale; `--no-wrap` can increase diff readability but may affect translator tooling preferences.
- **Study notes:** Confirm all in-code i18n macros align with listed xgettext keywords.

## `sources/base-system/util-linux/po/meson.build`
- **Purpose:** Meson-side i18n integration for gettext processing.
- **Important symbols/configuration:**
  - Guard: if `gettext` program missing and `nls` option requires it, `subdir_done()`.
  - `i18n.gettext(meson.project_name(), preset : 'glib', data_dirs : '.')`.
- **Dependencies:** Meson `i18n` module and external `gettext` binary; Meson option `nls`.
- **Integration role:** Enables/disables NLS processing in Meson builds and wires translation domain to project name.
- **Risks:** Domain mismatch between Meson project name and other build systems can split catalogs; optional skip path may silently omit translations when gettext unavailable and `nls` permits.
- **Study notes:** Check consistency between Meson and autotools domain/settings in mixed-build environments.

## `sources/base-system/util-linux/po/update-potfiles`
- **Purpose:** Regenerates `po/POTFILES.in` from source tree, preferring Git-tracked files and filtering to translatable C headers/sources.
- **Important symbols/configuration:**
  - Top-level sanity check: requires `po/Makevars`.
  - Source discovery fallback chain:
    1. `git ls-files .`
    2. existing `po/POTFILES.in`
    3. `find . -type f -printf "%P\n"`
  - Filters via `sed`: keep `*.c`/`*.h`; exclude `tests/`, `*/samples/`, `Documentation/`.
  - Existence cleanup: `xargs -r find` to drop deleted paths in dirty trees.
  - Final output sorted into `po/POTFILES.in`; warns if empty.
- **Dependencies:** `sh`, `git`, `sed`, `xargs`, `find`, `sort`; assumes Unix-like utilities and repo layout.
- **Integration role:** Maintains gettext input file list used for POT extraction, reducing manual maintenance.
- **Risks:** Extension-only filter ignores other translatable sources (if any exist later); path exclusions may omit legitimate strings; behavior depends on GNU/BSD utility compatibility (`find -printf` portability concern in fallback path).
- **Study notes:** Good resilience design (multiple fallbacks + dirty-repo cleanup). If repo adds non-C i18n sources, update filters accordingly.

