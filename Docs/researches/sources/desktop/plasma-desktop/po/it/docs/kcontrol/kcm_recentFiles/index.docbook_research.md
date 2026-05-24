# Research: sources/desktop/plasma-desktop/po/it/docs/kcontrol/kcm_recentFiles/index.docbook

Source group: `group-012114-051ea30de994`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/it/docs/kcontrol/kcm_recentFiles/index.docbook`

### Purpose
Italian DocBook documentation page for the KDE Plasma System Settings module **Recent Files** (`kcm_recentFiles`). It explains user-facing privacy/history controls: retention period, targeted history clearing windows, and per-application tracking behavior.

### Important symbols / configuration
- Document metadata:
  - `<title>`: `File recenti`
  - `<date>`: `30/11/2023`
  - `<releaseinfo>`: `Plasma 6.0`
- Localization and DocBook wiring:
  - `<!ENTITY % Italian "INCLUDE">` toggles Italian language inclusion.
  - `lang="&language;"` uses shared entity-driven language value.
  - KDE DocBook DTD: `kdedbx45.dtd` (KDE variant of DocBook 4.5).
- KDE UI semantic tags used heavily:
  - `<guilabel>`, `<guibutton>`, `<guimenuitem>` for consistent UI terminology.
- Key referenced UI options in content:
  - `Mantieni la cronologia`
  - `Cancella la cronologia` with time-bucket actions (last hour, last two hours, one day, all).
  - Per-app modes: `Per tutte le applicazioni`, `Non ricordare`, `Solo per certe applicazioni`.
  - Blacklist behavior toggle: apps not in list can be blocked from tracking.

### Dependencies
- Depends on KDE documentation toolchain for DocBook processing and entity resolution.
- Depends on shared KDE entities/macros (e.g., `&plasma;`, `&language;`).
- Belongs to Plasma desktop localization tree (`po/it/docs/...`), so it is tied to translation workflows rather than runtime application logic.

### Integration role
- Serves as localized help content for the `kcm_recentFiles` control module in System Settings.
- Aligns user help text with privacy/history UX in Plasma 6.0.
- Contributes to consistency of Italian documentation across KDE modules.

### Risks
- **Translation drift**: wording may become stale if module UI labels/options change.
- **Entity/toolchain fragility**: unresolved entities (`&plasma;`, `&language;`) or DTD mismatch can break doc builds.
- **Terminology consistency risk**: mixed updates across locales can cause UI/help mismatch for Italian users.

### Study notes
- This file is documentation-only; no executable behavior is defined here.
- Useful anchor for understanding expected UX and policy semantics of recent-file tracking in Plasma.
- If auditing feature parity, cross-check this page against current `kcm_recentFiles` UI strings and retention/blacklist behavior in code.

