# Research: sources/desktop/powerdevil/po/nl/docs/kcontrol/powerdevil/index.docbook

Source group: `group-013294-45ca81052523`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/nl/docs/kcontrol/powerdevil/index.docbook`

### Purpose
Dutch (`nl`) DocBook manual page for KDE Plasma PowerDevil KCM (Power Management settings) and PowerDevil KRunner commands. It documents user-facing behavior, option semantics, and advanced battery settings for Plasma 6.0.

### Important symbols / configuration
- Root metadata:
  - `<article id="powerdevil" lang="&language;">`
  - `<date>2024-02-09</date>`
  - `<releaseinfo>&plasma; 6.0</releaseinfo>`
- DocBook/locale setup:
  - `<!DOCTYPE ... "dtd/kdedbx45.dtd">`
  - Entities: `% Dutch "INCLUDE"`, `% addindex "IGNORE"`
- Main section IDs (anchors used by KDE docs tooling/UI linking):
  - `kcm_powerdevilconfig`
  - `suspend-session-section`
  - `display-and-brightness-section`
  - `other-settings`
  - `advanced-power-settings`
  - `powerdevilrunner`, `runnerwords`
- Media references:
  - `energy.png`
  - `advanced.png`
- Action vocabulary documented for users:
  - Session actions (`Niets doen`, `Slapen`, `Slaapstand naar schijf`, `Afsluiten`, etc.)
  - Energy states (`Op wisselstroom`, `Op batterij`, `Op lage batterij`)
  - KRunner keywords (`energieprofiel`, `schermhelderheid`, `onderbreken`, etc.)

### Dependencies
- KDE DocBook toolchain and KDE-specific DTD variant (`kdedbx45.dtd`).
- Shared KDE entity sets for author macros and UI/product tokens (`&plasma;`, `&krunner;`, `&eg;`, author entities).
- Runtime docs packaging must include referenced images (`energy.png`, `advanced.png`).

### Integration role
- Serves as localized help content for Plasma System Settings Power Management module.
- Bridges UI controls to explanatory guidance (especially sleep modes, battery thresholds, charge limits, scripts).
- Documents KRunner PowerDevil integration keywords for command-style control.

### Risks / maintenance concerns
- Terminology drift risk: documented KRunner keywords can desync from actual code-localized trigger words.
- The trailing `FIXME in 5.7` comment references old source paths/strings; may be stale relative to Plasma 6 and could mislead maintainers.
- Multiple Dutch grammar/wording issues suggest translation quality debt; confusing phrasing may reduce usability.
- Hardware-dependent behavior is correctly caveated, but UI availability text must stay aligned with actual feature gating logic in PowerDevil/KCM.

### Study notes
- This file is documentation-only, not executable logic; correctness is semantic alignment with UI and backend behavior.
- For cross-checks, compare:
  - KCM option labels in current Plasma UI
  - PowerDevil/KRunner command keyword definitions in source
  - Battery threshold/charge-limit support notes vs backend capabilities
- Section IDs are useful entry points when mapping help links from UI components.

