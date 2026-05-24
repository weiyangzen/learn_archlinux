# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012175-d55cd1d301a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/plasma-desktop/po/nl/docs/kcontrol/solid-device-automounter/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/nl/docs/kcontrol/solid-device-automounter/index.docbook)

**Purpose**
- Dutch DocBook help page for KDE Plasma System Settings module `solid-device-automounter`.
- Explains how automatic mounting of removable devices works globally and per remembered device.

**Important symbols/configuration**
- Doc metadata: `id="solid-device-automounter"`, `<date>2021-04-08</date>`, `<releaseinfo>&plasma; 5.20</releaseinfo>`.
- Localization scaffolding: Dutch entity include (`<!ENTITY % Dutch "INCLUDE">`), translated author credit (`&Freek.de.Kruijf;`).
- User-facing options documented via `<guilabel>`/`<guibutton>`:
  - Enable automount for removable media.
  - Only automount devices previously mounted manually (“remembered devices” behavior).
  - Automount at login.
  - Automount on plug-in.
  - Per-device overrides in priority/known-device list.
  - `Apparaat vergeten` button to clear remembered state.

**Dependencies**
- KDE DocBook DTD: `dtd/kdedbx45.dtd`.
- KDE/Plasma XML entities/macros (for example `&plasma;`, `&USB;`, `&eg;`, `&language;`).
- Semantically tied to Plasma’s Solid automounter UI and remembered-device state.

**Integration role**
- Serves as localized end-user documentation backing the KControl module help.
- Captures behavior precedence: global toggles vs per-device settings.
- Documents onboarding path for “known devices only” policy and forgetting devices.

**Risks / quality flags**
- Possible wording inconsistency: under “Automatisch aankoppelen ... inschakelen”, text says when checked, no device will automount; this appears logically inverted relative to label.
- Minor terminology inconsistency between “Apparaten met voorrang” and later “Automatisch aankoppelen” list naming may confuse mapping to UI labels.
- Behavior descriptions are policy-heavy; translation precision is critical to avoid user misconfiguration.

**Study notes**
- This file is descriptive, not executable; key research value is policy semantics and precedence rules.
- If cross-checking behavior, compare with source (likely English) for inversion/label consistency before using this as authoritative UX truth.

