# Research: sources/desktop/glib/po/ast.po

Source group: `group-009916-78641c75fc42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/glib/po/ast.po`

- **Purpose:** Asturian localization catalog for GLib/GIO user-facing strings (errors, CLI help, diagnostics, date/time names/formats).
- **Important symbols/configuration:** Standard gettext PO header with `Language: ast`, `Plural-Forms: nplurals=2; plural=n != 1;`, `POT-Creation-Date: 2011-09-04`; extensive use of `#, c-format`, `msgctxt` (notably `GDateTime`), and plural entries via `msgid_plural`.
- **Dependencies:** Consumed by gettext/msgfmt tooling during GLib i18n build; keys map directly to source paths like `glib/gfileutils.c`, `gio/gdbus*.c`, `gio/gsettings-tool.c`.
- **Integration role:** Provides runtime/localized text for core GLib subsystems (file I/O, regex, UTF conversion, spawn/process, sockets, D-Bus, settings tools) across desktop stack components that link GLib/GIO.
- **Risks:** Mixed quality state (`fuzzy` markers, many empty `msgstr`, some untranslated modern D-Bus/tooling strings); potential placeholder safety issues if `%s/%d/%lu` diverge; stale base (`2011` POT) may miss newer upstream strings; terminology inconsistency across old/new entries.
- **Study notes:** Prioritize validation with `msgfmt --check --check-format`; review all `fuzzy` and empty entries first; verify `msgctxt`-specific strings separately from plain `msgid`; spot-check pluralized byte/unit strings and date/time locale conventions.

## FILE: `sources/desktop/glib/po/az.po`

- **Purpose:** Azerbaijani localization catalog for the same GLib/GIO message domain, covering core errors/help output and locale strings.
- **Important symbols/configuration:** Header shows `Language: az`, older revision (`PO-Revision-Date: 2004-02-02`) against `POT-Creation-Date: 2011-09-04`; frequent `#, fuzzy`; many `msgstr ""` untranslated; uses `c-format`, `msgctxt`, and plural forms entries but no explicit `Plural-Forms` header in shown content.
- **Dependencies:** Same gettext pipeline and GLib source symbol mapping as `ast.po`; depends on strict format-token compatibility with upstream C format strings.
- **Integration role:** Supplies Azerbaijani UI/runtime text for GLib-based apps; currently appears partially localized with large untranslated surface, especially newer GIO/D-Bus/schema/tool strings.
- **Risks:** High incompleteness risk (numerous empty translations), stale and mixed-era terminology, fuzzy carry-over from older catalog, possible plural-rule ambiguity due to missing explicit `Plural-Forms`, and format-string mismatch risk in edited/fuzzy lines.
- **Study notes:** Treat as maintenance/backfill candidate: add/verify `Plural-Forms`, run `msgfmt` format checks, resolve fuzzy entries systematically, and reconcile older phrasing with current GLib terminology before production packaging.

