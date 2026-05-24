# Research: sources/desktop/glib/po/mk.po

Source group: `group-009960-f5c8e2c5bbae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/po/mk.po`

- **Purpose**
  - Macedonian (`mk`) gettext catalog for GLib/GIO and related CLI tools (`gsettings`, `gdbus`, schema compiler, file/stream/socket errors, markup/regex parsing, etc.).
  - Maps English `msgid` strings from GLib sources to localized `msgstr` messages shown at runtime.

- **Important symbols / configuration**
  - PO header metadata:
    - `Project-Id-Version: glib.HEAD.mk`
    - `POT-Creation-Date: 2011-09-04`
    - `PO-Revision-Date: 2008-02-04` (older than template date)
    - `Language: mk`
    - `Plural-Forms: nplurals=3; plural= n%10==1 && n%100!=11 ? 0 : 1`
  - Uses gettext constructs:
    - `msgctxt` for disambiguation (e.g., `GDateTime`, month/day contexts).
    - `#, c-format` for `%s/%d/...` format-checked strings.
    - `msgid_plural` with `msgstr[0..2]`.
    - `#, fuzzy` marks uncertain/outdated translations.
    - `#~` obsolete entries retained for history.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, `msgmerge`, PO parsing).
  - GLib i18n integration (`gettext` domain loading by locale).
  - Source string extraction from many GLib/GIO C files (paths in `#:` comments).

- **Integration role**
  - Provides localized diagnostics/help text across core desktop stack behavior: file I/O, streams, URI parsing, D-Bus, sockets, schema tooling, process spawning.
  - If missing/untranslated, UI/CLI falls back to English per gettext behavior.

- **Risks / quality concerns**
  - Large staleness gap (`PO-Revision-Date` predates many strings): many untranslated entries (`msgstr ""`), especially newer D-Bus/GIO text.
  - Multiple `fuzzy` entries can ship low-confidence wording.
  - Plural rule appears potentially inconsistent with 3 plural slots (expression visibly yields only 0/1), which can make `msgstr[2]` unreachable or misused.
  - Technical strings with placeholders are high-risk for format/quoting drift; some translations show punctuation/quote inconsistencies.
  - Mixed translation quality/terminology across very broad subsystem coverage.

- **Study notes**
  - Validate catalog with strict checks (`msgfmt --check --check-format`).
  - Quantify debt: list untranslated/fuzzy entries (`msgattrib`/Poedit filters) and prioritize high-frequency runtime errors + CLI help.
  - Reconcile plural-forms correctness before large translation updates.
  - Re-run merge against current POT and review only changed/fuzzy blocks to reduce regressions.

