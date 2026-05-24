# Research: sources/desktop/plasma-workspace/po/nl/docs/kcontrol/autostart/index.docbook

Source group: `group-012916-addac90e56f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/po/nl/docs/kcontrol/autostart/index.docbook`

**Purpose**
- Dutch DocBook help page for Plasma’s **Autostartbeheerder** (Autostart KCM).
- Explains what autostart items are, where they are stored, how users add/remove/edit them, and how to migrate old KDE4 setup.

**Important symbols and configuration**
- Doc type and entities: KDE DocBook 4.5 variant (`kdedbx45.dtd`), localized via `%Dutch` and `&language;`.
- Key paths described:
  - `$HOME/.config/autostart/` (apps + login scripts)
  - `$HOME/.config/plasma-workspace/env` (pre-start env scripts)
  - `$HOME/.config/plasma-workspace/shutdown` (logout scripts)
- Desktop-entry keys called out:
  - `X-KDE-AutostartScript=true` (marks login script desktop file)
  - `Name` and `Exec` (display + launch command)
  - `Hidden=true` (disable distro-provided autostart entry by override copy in user autostart dir)

**Dependencies**
- KDE documentation toolchain/entities (`&plasma;`, `&systemsettings;`, app entities like `&kalarm;`).
- Plasma autostart behavior and `.desktop` semantics.
- Cross-references to other KDE help modules (`kcmsmserver`, `kded`).

**Integration role**
- User-facing localized documentation under `po/nl/docs`, paired with Plasma System Settings module behavior.
- Acts as behavior contract/documentation for UI actions: add program/script, edit properties, remove entry, migration guidance.

**Risks / inconsistencies**
- Potential path inconsistency: later text says logout scripts go to `$HOME/.config/shutdown`, while earlier sections and migration section use `$HOME/.config/plasma-workspace/shutdown`.
- Version pin is old (`releaseinfo` Plasma 5.20, date 2021-04-05), so behavior may differ in newer Plasma.
- “Changes apply immediately” can surprise users; no rollback flow documented.

**Study notes**
- Good reference for precedence model: user-level autostart file with same name overrides packaged one.
- Distinguishes three execution phases clearly: pre-start (`env`), session start (autostart/login), and logout (`shutdown`).
- Useful for auditing localization correctness vs upstream English docs, especially directory paths and UI labels.

