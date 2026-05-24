# Research: sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012223-9ea4e1d814ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/pt_BR/docs/kcontrol/solid-device-automounter/index.docbook`

**Purpose**
- Brazilian Portuguese (`pt_BR`) DocBook help page for KDE Plasma’s “Solid Device Automounter” System Settings module.
- Explains global automount behavior and per-device override behavior for removable storage.

**Important symbols / configuration described**
- XML/DocBook structure: `<article id="solid-device-automounter">`, `<variablelist>`, `<varlistentry>`.
- DTD/entity usage: KDE DocBook 4.5 variant (`dtd/kdedbx45.dtd`), language/entity expansion (`&language;`, `&plasma;`, `&USB;`, `&eg;`).
- Key UI options documented:
  - Enable automount for removable media (master gate).
  - Only automount previously manually mounted devices (“remembered” devices).
  - Automount at session start.
  - Automount on device connect.
  - Per-device override table (`No início da sessão`, `Ao conectar`).
  - “Forget device” action and its interaction with remembered-device mode.

**Dependencies**
- KDE documentation toolchain supporting KDE DocBook DTD and entities.
- Plasma automounter UI strings/concepts must stay aligned with actual module behavior and labels.
- Localization pipeline under `po/pt_BR/docs/...`.

**Integration role**
- User-facing help content tied to `kcontrol/solid-device-automounter`.
- Acts as behavioral contract/explanation layer for automount policy precedence: global toggles vs per-device overrides.

**Risks / quality concerns**
- Translation drift risk if upstream UI labels or logic change (option names and precedence semantics are detailed here).
- Potential user confusion if wording around “remembered” devices or override precedence diverges from runtime behavior.
- Date/release metadata (`08/04/2021`, Plasma 5.20) may become stale for current versions.

**Study notes**
- Core logic documented: global “enable automount” disables all overrides when off.
- Per-device overrides can force automount at startup/connect even when corresponding global startup/connect toggles are off (but not when global master enable is off).
- “Forget device” is only practically relevant when “only remembered devices” mode is enabled.

