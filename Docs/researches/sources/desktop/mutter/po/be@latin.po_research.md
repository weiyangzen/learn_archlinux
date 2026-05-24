# Research: sources/desktop/mutter/po/be@latin.po

Source group: `group-011582-b476cb53495b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/be@latin.po`

- **Purpose**: Belarusian (Latin script, `be@latin`) gettext catalog for older Metacity-era Mutter strings (window manager UI, errors, keybindings, theme parser diagnostics, schemas).
- **Important symbols/configuration**:
  - PO header shows legacy metadata (`Project-Id-Version: atk.HEAD`, 2009 timestamps) and plural rule: `nplurals=3`.
  - Heavy use of `#, c-format` entries with `%s/%d/%g/%lu` placeholders.
  - Contains translator comments, `#FIXME` notes, `#, fuzzy` entries, and many obsolete `#~` messages.
  - Includes accelerator-marked strings (`_Close`, `Mi_nimize`) and XML/schema help text.
- **Dependencies**:
  - GNU gettext PO workflow (`msgid`/`msgstr`, plural forms, fuzzy handling).
  - Source domains referenced in comments: `src/core/*`, `src/ui/*`, `data/*.xml`, `*.schemas`.
- **Integration role**:
  - Supplies localized runtime text for WM behavior, dialogs, keybindings, theme parsing errors, and settings descriptions.
  - Acts as a compatibility/legacy translation layer for strings historically inherited from Metacity.
- **Risks**:
  - **Staleness risk**: header dates and project id are old; likely drift vs modern Mutter string set.
  - **Quality risk**: fuzzy entries and FIXME notes indicate uncertain translations.
  - **Functional i18n risk**: any mismatch in format placeholders or mnemonics can break messages/UI shortcuts.
  - **Maintenance noise**: very large obsolete `#~` tail can hide current issues during review.
- **Study notes**:
  - Prioritize audit of `#, fuzzy` and format-bearing entries first.
  - Compare current live msgids against this catalog to quantify dead/obsolete coverage.
  - Validate mnemonic collisions and placeholder parity (`msgid` vs `msgstr`) with gettext checks.

## `sources/desktop/mutter/po/bg.po`

- **Purpose**: Current Bulgarian translation catalog for Mutter (`Project-Id-Version: mutter main`) covering keybindings, schemas, Wayland/Xwayland settings, core runtime messages, and MDK (Mutter Development Kit) UI.
- **Important symbols/configuration**:
  - Fresh metadata (`POT-Creation-Date: 2026-02-27`, `PO-Revision-Date: 2026-02-27`, `Plural-Forms: nplurals=2`).
  - Includes `msgctxt` usage for disambiguation and many `c-format` strings.
  - Translates security- and behavior-relevant schema docs (e.g., Xwayland grabs, byteswapped clients, scaling factor, experimental features).
- **Dependencies**:
  - Gettext toolchain plus generated schema/keybinding docs from:
    - `data/50-mutter-*.xml`
    - `data/org.gnome.mutter*.gschema.xml.in`
    - `src/*` and `mdk/*` runtime/UI sources.
- **Integration role**:
  - User-facing Bulgarian text for desktop controls, system shortcuts, accessibility/monitor behavior, and compositor/X11/Wayland diagnostics.
  - Also localizes MDK developer UI, so it impacts both end-user and developer-facing surfaces.
- **Risks**:
  - **Semantic risk** in long schema paragraphs: small translation drift can misstate security/behavior implications.
  - **Format/placeholder risk** on `%s/%d` entries.
  - **Terminology consistency risk** across “workspace/monitor/display/compositor” terms due to broad scope.
- **Study notes**:
  - Validate long policy-like schema messages against upstream English for precision (especially Xwayland security options).
  - Run placeholder and accelerator consistency checks as part of CI/localization QA.
  - Because this file is current and active, changes here are high-impact and should get stricter review than legacy PO files.

