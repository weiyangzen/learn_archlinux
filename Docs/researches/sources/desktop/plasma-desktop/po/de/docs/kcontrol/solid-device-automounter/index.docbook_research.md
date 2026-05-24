# Research: sources/desktop/plasma-desktop/po/de/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012007-3b8ca81693bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/de/docs/kcontrol/solid-device-automounter/index.docbook`

### Purpose
German DocBook user documentation for KDE Plasma’s **Removable Devices / automount** settings module (`solid-device-automounter`). It explains global automount behavior, per-device overrides, and how “forget device” affects remembered automount history.

### Important symbols / configuration surfaced
- Document metadata:
  - `id="solid-device-automounter"`, German localization via entity include (`% German "INCLUDE"`), `lang="&language;"`
  - `<date>2021-04-08</date>`, `<releaseinfo>&plasma; 5.20</releaseinfo>`
- Key UI options described:
  - `Automatisches Einhängen von Wechselmedien aktivieren` (master gate)
  - `Nur ... die schon zuvor eingehängt waren` (history-based automount)
  - `Alle Wechselmedien beim Anmelden automatisch einhängen`
  - `Wechselmedien beim Anschluss automatisch einhängen`
  - Per-device list (`Automatisch einhängen`) with `Bei der Anmeldung` / `Beim Anschluss` overrides
  - `Gerät vergessen` (clear remembered-device state)

### Dependencies
- DocBook KDE DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`, `dtd/kdedbx45.dtd`
- KDE entity system (`&plasma;`, `&USB;`, `&eg;`, `&language;`)
- Translation/authorship metadata conventions in KDE docs (`po/de/...` path indicates localized source)

### Integration role
- Part of KDE Plasma desktop documentation tree for System Settings modules.
- Serves as localized end-user guidance that should match actual module UI strings and behavior hierarchy:
  - Global automount disable supersedes all per-device settings.
  - Per-device priorities can override global login/connect automount toggles when global master is enabled.

### Risks / maintenance concerns
- **Behavior drift risk**: text is tied to Plasma 5.20 semantics; newer UI or logic changes can make instructions stale.
- **Terminology consistency risk**: labels must stay aligned with translated UI strings.
- **Entity/DTD fragility**: invalid entity resolution or DTD mismatch can break docs build.

### Study notes
- Treat this file as behavior-spec narrative for precedence rules (master switch > per-device handling).
- Cross-check against current `kcm` UI and backend automount policy when auditing regressions.
- `Gerät vergessen` implies persisted device-memory state exists and is user-resettable; useful for testing remembered-media workflows.

