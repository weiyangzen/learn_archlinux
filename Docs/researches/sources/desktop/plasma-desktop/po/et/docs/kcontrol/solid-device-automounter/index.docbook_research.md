# Research: sources/desktop/plasma-desktop/po/et/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012047-e6a46312ed62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/et/docs/kcontrol/solid-device-automounter/index.docbook`

**Purpose**
- Estonian DocBook help article for KDE System Settings module **“Eemaldatavad seadmed”** (Removable Devices), focused on Solid device automount behavior.
- Explains user-facing automount policy, especially global toggles vs per-device overrides.

**Important symbols / configuration surfaced**
- Doc metadata: `<article id="solid-device-automounter" ...>`, date `2012-12-05`, release `&kde; 4.12`.
- Localization/DocBook entities: `&language;`, `&kde;`, `&eg;`; DTD: `kdedbx45.dtd`.
- Core UI options documented (Estonian labels):
  - `Eemaldatavate andmekandjate automaatse ühendamise lubamine` (master enable; hard gate).
  - `Ainult ... varem ühendatud käsitsi` (automount only previously manually mounted/“remembered” devices).
  - `Kõigi ... ühendamine sisselogimisel` (mount all removable media at login).
  - `... automaatne ühendamine seadme ühendamisel` (mount on hotplug).
  - `Seadme primaarsätted` (per-device overrides for login/hotplug).
  - `Unusta seade` (forget remembered device state).

**Dependencies**
- KDE DocBook toolchain and KDE-specific DTD/entity set.
- Consistency dependency on actual Plasma/KCM option names and behavior.
- Translation dependency: this is in `po/et`, so it tracks source-language docs and UI string evolution.

**Integration role**
- Acts as localized end-user documentation for the Solid automounter KCM in Plasma Desktop.
- Encodes behavior precedence users rely on:
  - Global master automount switch disables all per-device rules.
  - Per-device flags can override unchecked global login/hotplug selections.

**Risks / maintenance concerns**
- Version drift risk: document targets KDE 4.12; behavior/labels may differ in newer Plasma releases.
- Terminology risk around “remembered” devices and what counts as “manual mount” could diverge from implementation.
- If UI labels changed, help text may no longer match clickable controls.

**Study notes**
- Useful as a policy-precedence reference: `master enable` -> `global mode` -> `device-specific override`.
- “Forget device” semantics are meaningful only when “automount only remembered devices” is enabled.
- Good candidate for cross-check against current KCM code/UI to detect stale docs and translation drift.

