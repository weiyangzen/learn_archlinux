# Research: sources/desktop/plasma-desktop/po/ca/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-011975-32e1e3a717fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/plasma-desktop/po/ca/docs/kcontrol/solid-device-automounter/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/ca/docs/kcontrol/solid-device-automounter/index.docbook)

- **Purpose**
  - Catalan DocBook help article for KDE Plasma’s Solid Device Automounter settings UI.
  - Explains user-facing automount behavior, global toggles, per-device overrides, and “forget device” semantics.

- **Important symbols / configuration**
  - DocBook structure: `<article id="solid-device-automounter" ...>`, `<variablelist>` of option definitions.
  - Localization/tooling entities: `&language;`, `&plasma;`, `&pex;`, `&USB;`, translator macro `&traductor.Antoni.Bella;`.
  - Declares KDE DocBook DTD: `dtd/kdedbx45.dtd` and entity flags (`addindex`, `Catalan`).
  - Configuration concepts documented:
    - Global enable/disable for removable-media automount.
    - “Only automount previously mounted devices” memory behavior.
    - Automount on session start.
    - Automount on device connection.
    - Per-device override list (`Muntatge automàtic`) with per-event flags (`En iniciar la sessió`, `En connectar`).
    - Device memory reset via `Oblida el dispositiu`.

- **Dependencies**
  - KDE documentation build pipeline that resolves KDE-specific entities and DocBook variant.
  - Plasma System Settings KCM for Solid automounter (this file documents UI behavior; it does not implement it).

- **Integration role**
  - Part of `po/ca` localized docs, integrated into Plasma help for Catalan users.
  - Serves as behavioral contract/reference for automount UI options and precedence rules.

- **Risks / issues to verify**
  - Potential wording/logic inconsistency in the paragraph under `Muntatge automàtic` (“If global enable is checked, list has no devices to automount”): likely a translation or source-text ambiguity; precedence should be validated against upstream English and actual behavior.
  - Version marker is Plasma 5.20 (2021-04-08); may be stale relative to newer Plasma UI/semantics.
  - Terminology consistency risk (`suports extraïbles`, `dispositiu`, “recorda/oblida”) across related Catalan pages.

- **Study notes**
  - Cross-check this Catalan file against the canonical English DocBook source to detect translation drift.
  - Validate documented precedence matrix (global toggles vs per-device overrides) against current automounter code/KCM behavior before relying on this as authoritative UX logic.


