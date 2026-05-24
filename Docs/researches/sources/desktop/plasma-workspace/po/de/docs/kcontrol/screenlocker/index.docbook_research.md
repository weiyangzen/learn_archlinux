# Research: sources/desktop/plasma-workspace/po/de/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012765-fe66d6b5f5ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/de/docs/kcontrol/screenlocker/index.docbook`

### Purpose
German DocBook user documentation for KDE Plasma’s **Screen Locker** settings module. It explains UI options for auto-lock behavior, post-standby locking, grace period without password, manual lock shortcuts, and lock-screen background appearance.

### Important symbols / configuration surfaced
- Document metadata:
  - `article id="screenlocker"`
  - `date` = `2020-07-02`
  - `releaseinfo` = `Plasma 5.20`
  - German translator credit (`Frank Schütte`)
- DTD / localization entities:
  - KDE DocBook 4.5-based variant DTD (`dtd/kdedbx45.dtd`)
  - `% German "INCLUDE"` language switch pattern
- User-facing settings described:
  - `Bildschirm automatisch sperren` (auto-lock enable)
  - Inactivity timeout in minutes
  - `Nach Standby` (lock after resume)
  - `Entsperren ohne Passwort erlauben für` (passwordless grace window)
  - Manual lock behavior (immediate password protection)
  - Keyboard shortcut, default `Ctrl+Alt+L`
  - `Erscheinungsbild` → `Einrichten ...` for lock-screen background type
  - Background modes: solid color, single image, slideshow, download new wallpapers

### Dependencies
- Depends on KDE documentation toolchain and DocBook entity resolution.
- Semantically depends on the Plasma screen-locker implementation and System Settings UI labels matching documented strings.
- Translation-specific dependency on German locale content under `po/de`.

### Integration role
- Part of localized end-user documentation in `plasma-workspace` docs tree.
- Bridges settings UI behavior to user guidance for German-speaking users.
- Contains an explicit maintenance hint:
  - `FIXME code in plasma/kscreenlocker - docbook in plasma/plasma-workspace`  
  indicating cross-repo/component ownership split between code and docs.

### Risks / maintenance concerns
- Potential **doc drift** against actual UI/behavior (especially since release tag is Plasma 5.20).
- Shortcut, wording, or feature-set may change in newer Plasma versions.
- Cross-component location split (noted by FIXME) can slow synchronized updates.
- Duplicate keyword entry (`Bildschirmsperre` appears twice) suggests minor metadata hygiene issue.

### Study notes
- Useful anchor file for mapping terminology between UI controls and user docs in German.
- For deeper research, compare this doc against current `kscreenlocker` settings implementation and current UI strings to identify stale instructions.

