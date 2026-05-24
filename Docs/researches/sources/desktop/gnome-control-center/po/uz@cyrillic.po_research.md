# Research: sources/desktop/gnome-control-center/po/uz@cyrillic.po

Source group: `group-010178-9cafbd1bc6c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/po/sq.po`

- **Purpose**: Albanian (`sq`) gettext catalog for GNOME Control Center UI strings (GNOME 2 era), covering many capplets (`about-me`, `appearance`, `keyboard`, `mouse`, `network`, `sound`, `windows`, `typing-break`, `libslab`, etc.).
- **Important symbols/configuration**:
  - PO header metadata: `Language: sq`, `Content-Type: UTF-8`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Uses key i18n constructs: `msgid`/`msgstr`, `msgid_plural` with `msgstr[0/1]`, `msgctxt` (sound events), `#, c-format`.
  - Keeps UI mnemonic markers (`_`) and inline markup (`<b>...</b>`, `<span ...>`), which are functional in GTK dialogs.
  - Source references (`#:`) map each string back to specific C/Glade/schema files.
- **Dependencies**:
  - GNU gettext toolchain and GNOME build i18n flow.
  - Runtime consumers are capplets and libraries in `gnome-control-center` (GTK/Glade/GConf-era stack).
- **Integration role**:
  - Provides localized UI text and error messaging across nearly all settings modules.
  - Directly impacts accessibility/security flows (password dialogs), system config UX, and control-center navigation labels.
- **Risks**:
  - Legacy wording and mixed terminology may reduce consistency.
  - Mnemonic collisions or missing accelerators can break keyboard UX.
  - Format-string or markup mismatch risks runtime warnings or broken labels.
  - Translator comments show prior QA flags (“unchanged”, accelerator issues) that may indicate unresolved quality debt.
- **Study notes**:
  - This file is broad and mostly populated, useful as a high-coverage map of control-center feature surface.
  - Good candidate for automated PO QA (`msgfmt --check`, accelerator checks, plural validation).

## FILE: `sources/desktop/gnome-control-center/po/uz@cyrillic.po`

- **Purpose**: Uzbek Cyrillic (`uz@cyrillic`) gettext catalog for GNOME Control Center; includes core capplets plus additional domains like fingerprint login and font viewer strings.
- **Important symbols/configuration**:
  - Header: `Language: uz@cyrillic`, `Plural-Forms: nplurals=2; plural=0;`, `X-Generator: KBabel`.
  - `POT-Creation-Date` (2009-01-07) is newer than `PO-Revision-Date` (2007-11-12), indicating stale revision metadata.
  - Many entries are untranslated (`msgstr ""`), especially newer features (fingerprint, display DBus/XRANDR errors, font-viewer schemas, many accessibility strings).
  - Contains active strings plus large `#~` obsolete history block.
- **Dependencies**:
  - Same gettext/GNOME i18n pipeline.
  - Additional runtime tie-ins visible in references: fingerprint subsystem, display/XRANDR, font-viewer components.
- **Integration role**:
  - Supplies localized labels/messages for Uzbek Cyrillic users across settings UI and supporting tools.
  - Incomplete coverage means frequent fallback to English in newer code paths.
- **Risks**:
  - **High localization incompleteness**: mixed-language UI and weaker usability.
  - Plural rule `plural=0` may be linguistically incorrect for some messages and can mask plural distinctions.
  - Stale metadata and large obsolete block increase maintenance friction.
  - Untranslated security-critical prompts (fingerprint/password flows) can harm comprehension.
- **Study notes**:
  - Prioritize completion of empty `msgstr` entries in feature-critical modules (`about-me` fingerprint, display, keybindings, accessibility).
  - Re-validate plural logic with locale guidance and run strict PO checks for format/markup/mnemonics.


