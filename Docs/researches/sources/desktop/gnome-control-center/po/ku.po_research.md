# Research: sources/desktop/gnome-control-center/po/ku.po

Source group: `group-010170-2e24cc40ff0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/po/ku.po`

### Purpose
Kurdish (`ku`) gettext catalog for GNOME Control Center UI strings. It localizes panel names, actions, status text, errors, and accessibility/help text used across many modules (background, display, network, power, sound, users, etc.).

### Important symbols/configuration
- PO header metadata defines locale behavior:
  - `Language: ku`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - charset UTF-8, revision timestamps, translator/team metadata.
- Translation units use:
  - `msgid` / `msgstr`
  - `msgctxt` for disambiguation (for example printer state, password strength).
  - `#, c-format` entries requiring placeholder-safe translations.
  - plural entries `msgid`/`msgid_plural` with indexed `msgstr[0/1]`.
  - `#, fuzzy` markers showing uncertain/outdated translations.
- Contains many obsolete entries prefixed `#~` (historical strings no longer active in current template snapshot).

### Dependencies
- GNU gettext toolchain (`msgfmt`, `xgettext`, intl runtime loading).
- GNOME Control Center source references (e.g., `../panels/...`) indicate where each string is consumed.
- Runtime locale selection and desktop language settings determine whether this catalog is loaded.

### Integration role
- Acts as the Kurdish language layer for GNOME Control Center’s UI/UX.
- Enables translated panel labels, buttons, warnings, accessibility text, and device/network/power states.
- Directly affects usability and clarity for Kurdish-speaking users in system settings workflows.

### Risks
- Many untranslated (`msgstr ""`) and `fuzzy` entries suggest incomplete localization coverage.
- Old base date (`POT-Creation-Date: 2011-10-18`) indicates possible drift from newer upstream strings.
- Placeholder/format risks in `c-format` strings if `%s/%d` or plural forms are mishandled.
- Accelerator underscore conventions (`_`) can conflict or be lost in translation, breaking keyboard mnemonics.
- Obsolete `#~` entries can add maintenance noise and hide what is truly active.

### Study notes
- Prioritize QA on:
  - `fuzzy` and empty translations.
  - all `c-format` and pluralized messages.
  - context-sensitive strings with `msgctxt`.
- Validate with `msgfmt --check` and panel-level smoke tests in a Kurdish locale session.
- If modernizing, re-sync with latest POT first, then reconcile fuzzy/obsolete content systematically.

