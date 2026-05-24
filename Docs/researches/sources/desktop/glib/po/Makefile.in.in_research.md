# Research: sources/desktop/glib/po/Makefile.in.in

Source group: `group-009912-30dcd7ada8a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/LINGUAS`
- **Purpose:** Declares the set of enabled translation locales for GLib gettext builds.
- **Important symbols/config:** One locale per line; comment requires alphabetical ordering. Includes variants (`be@latin`, `sr@latin`, `en@shaw`) and region tags (`pt_BR`, `zh_CN`, etc.). There is a suspicious trailing space on `ug `.
- **Dependencies:** Consumed by gettext/autotools machinery (via generated `POFILES/CATALOGS` in configure/make flow).
- **Integration role:** Controls which `.po` files are built/installed/distributed for `po/`.
- **Risks:** Out-of-order entries or malformed locale tokens can cause missing catalogs or inconsistent packaging; stray whitespace can produce subtle locale-name mismatches.
- **Study notes:** Validate this file against actual `*.po` files and generated `@POFILES@` during configure.

## `sources/desktop/glib/po/Makefile.in.in`
- **Purpose:** Template makefile for GLib localization lifecycle: POT extraction, PO merge/update, MO/GMO compilation, install/uninstall, dist targets.
- **Important symbols/config:**
  - Core vars: `GETTEXT_PACKAGE`, `POFILES`, `GMOFILES`, `CATALOGS`, `CATOBJEXT`, `INSTOBJEXT`.
  - Toolchain: `XGETTEXT`, `MSGMERGE`, `MSGFMT`, `GMSGFMT`, `GENCAT`.
  - Key targets: `all-yes`, `install-data-yes`, `update-po`, `POTFILES`, `distdir`.
  - Extraction uses many GLib-specific keyword/format flags (e.g. `g_dngettext`, `g_printf`, `C_`, `NC_`).
- **Dependencies:** GNU make, gettext tools, `../config.status`, `POTFILES.in`, intl `po2msg.sed`; autotools substitutions (`@...@`).
- **Integration role:** Central i18n build orchestrator tying source string extraction (`POTFILES`) to translator artifacts and install layout (`$(localedir)` / `$(gnulocaledir)`).
- **Risks:** Legacy/customized template; wrong keyword flags can break format-string checks or miss translatable strings. Install path split (`.gmo` vs others) is easy to regress. `update-po` mutates source translations in place.
- **Study notes:** Track how `@CATALOGS@` and `@USE_NLS@` are produced by `configure.ac`; that defines effective runtime behavior.

## `sources/desktop/glib/po/POTFILES.in`
- **Purpose:** Source-of-truth list of files scanned for translatable strings.
- **Important symbols/config:** Broad coverage across `gio/`, `glib/`, `gobject/`, plus tools/tests; includes platform-specific files (`win32`, `unix`).
- **Dependencies:** Converted by `Makefile.in.in` target `POTFILES` (comment stripping + path prefixing), then fed to `xgettext`.
- **Integration role:** Defines extraction scope for `$(GETTEXT_PACKAGE).pot`; directly impacts translator workload and message completeness.
- **Risks:** Missing files silently drop strings from catalogs; stale entries can fail builds/extraction.
- **Study notes:** Compare with current source tree and with `POTFILES.skip` to detect extraction drift.

## `sources/desktop/glib/po/POTFILES.skip`
- **Purpose:** Explicit exceptions list for files intentionally excluded from extraction.
- **Important symbols/config:** `glib/tests/utils.c`, `tests/gio-ls.c`.
- **Dependencies:** Typically used by i18n maintenance tooling to suppress known non-user-facing/test-only sources.
- **Integration role:** Prevents test/internal strings from polluting translator catalogs.
- **Risks:** If user-facing strings move into skipped files, they will never be translated.
- **Study notes:** Revalidate skip rationale when tests/tools are promoted to installed binaries.

## `sources/desktop/glib/po/ab.po`
- **Purpose:** Abkhazian translation catalog for GLib/GIO messages.
- **Important symbols/config:**
  - Header: `Language: ab`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Template vintage: `POT-Creation-Date: 2022-09-24`.
  - Contains large coverage of GIO/GLib runtime and CLI diagnostics.
- **Dependencies:** Matched against POT extracted from `POTFILES.in`; built to MO/GMO via `msgfmt`.
- **Integration role:** Provides localized runtime errors/help text across APIs and tools (`gio`, `gdbus`, `gsettings`, parsers, sockets, filesystems).
- **Risks:** Many `msgstr ""` untranslated entries and numerous `#, fuzzy` markers in tail content indicate partial/uncertain localization quality. Very large file with historical debris increases merge-conflict and review difficulty.
- **Study notes:** Run `msgfmt --check` and `msgattrib --untranslated/--only-fuzzy` to quantify quality; consider cleanup pass for duplicated/fuzzy sections.

## `sources/desktop/glib/po/af.po`
- **Purpose:** Afrikaans translation catalog for GLib/GIO.
- **Important symbols/config:**
  - Header dates are old (`POT-Creation-Date: 2011-09-04`), indicating an outdated base relative to newer sources.
  - `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Mix of translated and untranslated strings; includes fuzzy entries and some obsolete (`#~`) entries.
- **Dependencies:** Same gettext merge/compile flow as other locales; correctness depends on periodic `msgmerge` against current POT.
- **Integration role:** Localizes a wide cross-section of GLib/GIO messages, especially core file/system/network diagnostics and CLI help.
- **Risks:** Age mismatch with current POT implies likely missing newer msgids and stale references (`../glib/...` style paths). Fuzzy/untranslated entries can degrade UX consistency.
- **Study notes:** Prioritize synchronization (`update-po`) then targeted review of fuzzy/obsolete blocks; verify date/time format translations (`GDateTime` contexts) after merge.

