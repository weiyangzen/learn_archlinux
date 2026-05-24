# Research: sources/desktop/plasma-desktop/po/pt/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012202-d45c1733de7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/pt/docs/kcontrol/solid-device-automounter/index.docbook`

**Purpose**
- Portuguese (`pt`) DocBook help page for the KDE Plasma “Removable Devices” settings module (`solid-device-automounter`).
- Explains user-facing automount behavior and how global settings interact with per-device overrides.

**Important symbols / configuration described**
- Document metadata:
  - `article id="solid-device-automounter"`, `lang="&language;"`
  - Date/version: `2016-08-24`, `&plasma; 5.8`
  - Translator credit included.
- DocBook/KDE entities and DTD:
  - `dtd/kdedbx45.dtd`
  - entity toggles: `%Portuguese "INCLUDE"`, `%addindex "IGNORE"`
- Key UI options documented:
  - Enable/disable removable-device automount globally.
  - Automount only previously mounted (“known”) devices.
  - Automount all removable media at session start.
  - Automount on device connection.
  - Per-device overrides list (`Substituições do Dispositivo`) for startup/connect behavior.
  - “Forget Device” action and its effect on “known device” memory.

**Dependencies**
- KDE documentation toolchain using KDE DocBook 4.5 variant and entity substitution.
- Alignment with Plasma System Settings module labels and automounter behavior.
- Uses KDE entity references (`&plasma;`, `&kde;`, `&eg;`) that must resolve in the build environment.

**Integration role**
- End-user localized documentation shipped with Plasma Desktop docs.
- Serves as behavioral contract text between UI labels and expected automount logic (global gates + per-device exceptions).

**Risks**
- **Version staleness:** text is tied to Plasma 5.8; behavior/UI may differ in later Plasma releases.
- **Translation/UI drift:** Portuguese labels must exactly match current UI strings; mismatches reduce usability.
- **Logic comprehension risk:** precedence rules (global disable overrides per-device settings) are critical; ambiguous wording can cause user misconfiguration.

**Study notes**
- Treat this file as a localization/documentation artifact, not implementation logic.
- When auditing behavior, verify these precedence rules against current automounter code and KCM UI labels.
- Cross-check terminology consistency for “known/remembered device,” startup automount, and plug-in automount across related locale docs.

