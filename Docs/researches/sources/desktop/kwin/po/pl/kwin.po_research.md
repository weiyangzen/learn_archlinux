# Research: sources/desktop/kwin/po/pl/kwin.po

Source group: `group-011107-51b1617b16b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pl/kwin.po`

### Purpose
Polish localization catalog for KWin (KDE window manager/compositor). It maps source `msgid` strings from C++/QML/UI/KConfig code to Polish `msgstr` translations used at runtime.

### Important symbols and configuration
- Header metadata:
  - `Project-Id-Version: kwin`
  - `POT-Creation-Date: 2026-05-22`
  - `PO-Revision-Date: 2026-05-09`
  - `Language: pl`
  - `Plural-Forms: nplurals=3; ...` (critical for Polish plural handling)
- Localization structure:
  - `msgctxt` disambiguates same source text in different UI meanings.
  - `#, kde-format` indicates KDE formatting/argument handling rules.
  - Source references (`#:`) tie entries to exact KWin files/lines.
- Scope is broad: Wayland/X11 backend status, debug console event labels, dialogs, command-line option descriptions, effect/plugin settings UIs, window actions/shortcuts, rules KConfig labels, screencast/screenshot errors, virtual desktop/screen switching text.

### Dependencies
- GNU gettext PO toolchain.
- KDE i18n stack (`ki18n`, `kde-format`, `KLocalizedString`) consuming these entries.
- Upstream KWin source extraction (`xgettext`/ECM i18n flow) from `.cpp`, `.qml`, `.ui`, `.kcfg`.

### Integration role
This file is the Polish language layer for user-visible text across core KWin and many plugins/effects. It is loaded by locale selection (`pl`) and directly affects:
- Runtime notifications/errors.
- Debug and diagnostics UIs.
- Settings modules and effect configuration dialogs.
- Window management action labels and keyboard-action names.

### Risks
- Several `#, fuzzy` entries indicate uncertain/needs-review translations.
- Some `msgstr` are empty for new strings (notably EIS remote-control prompts and a few display-label strings), causing fallback to English.
- At least one translation appears partially untranslated/incorrect in `helpers/killer/killdialog.cpp:41` (`"... is not responding. Do you want to terminate this application?"` left in English inside Polish block).
- Placeholder safety risk: many `%1/%2/%3` strings; translation edits must preserve placeholders and ordering.
- Terminology consistency risk across repeated technical terms (e.g., input capture, compositing, desktop/window actions).

### Study notes
- Prioritize QA on `fuzzy` and empty `msgstr` entries first; they are highest user-visible localization debt.
- Verify all `%`/Qt placeholders and pluralized forms with `msgfmt --check`.
- Compare repeated action labels (`Toggle ...`, `Switch to ...`, `Move Window ...`) for consistency across modules.
- Obsolete entries (`#~`) show historical terminology; useful for migration history but should not influence current UI text.

