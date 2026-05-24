# Research: sources/desktop/plasma-desktop/po/sv/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012318-3c0c24f3de8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/sv/docs/kcontrol/solid-device-automounter/index.docbook`

**Purpose**
- Swedish DocBook user documentation for KDE Plasma’s *Removable Devices* (Solid automounter) settings module.
- Explains how global automount behavior and per-device overrides interact in System Settings.

**Important symbols / configuration surfaced**
- Document metadata:
  - `article id="solid-device-automounter"`
  - `lang="&language;"` with Swedish entity inclusion
  - `date`: `2021-04-08`
  - `releaseinfo`: `&plasma; 5.20`
- Key UI options described (as `<guilabel>` / `<guibutton>`):
  - Enable automount for removable media
  - Only automount previously manually mounted devices (remembered devices model)
  - Automount all removable media on login
  - Automount all removable media on attach
  - Per-device override table (`Automatisk montering`, `Vid inloggning`, `Vid anslutning`)
  - `Glöm enhet` (forget device), tied to remembered-device behavior

**Dependencies**
- DocBook KDE DTD: `dtd/kdedbx45.dtd`
- Entity-driven text/macros: `&plasma;`, `&USB;`, `&language;`
- KDE localization/doc toolchain (`po/sv/docs/...`) for translated help rendering.

**Integration role**
- Part of localized Plasma help content for the `kcontrol` removable-device module.
- Acts as user-facing behavioral spec for automount policy precedence (global toggle > per-device overrides).

**Risks / quality concerns**
- Translation or copy-edit issues reduce clarity (e.g., minor grammar/punctuation gaps like “känner till Om”).
- Quotation/presentation inconsistency in one label string (leading quote in label text) may appear awkward in rendered docs.
- Version pinning (`Plasma 5.20`, 2021 date) may drift from current UI behavior if code changed.

**Study notes**
- Explicit precedence rule is important: disabling global automount nullifies all overrides.
- “Remembered device” concept is central to policy behavior and device-forget workflow.
- Good candidate for cross-check against current upstream English source when validating behavioral accuracy in newer Plasma versions.

