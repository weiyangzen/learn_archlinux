# Research: sources/desktop/plasma-workspace/po/tr/docs/kcontrol/fontinst/index.docbook

Source group: `group-013064-39b628b0f903`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/tr/docs/kcontrol/fontinst/index.docbook`

### Purpose
Turkish DocBook help article for KDE Plasma’s **Font Management** KCM (`fontinst`), explaining end-user workflows: grouping, enabling/disabling, installing/removing, filtering, duplicate detection, preview, and “Get New Fonts”.

### Important symbols / configuration
- Doc type: KDE DocBook XML 4.5 variant (`dtd/kdedbx45.dtd`).
- Language setup via entities:
  - `% Turkish "INCLUDE"` (locale switch point),
  - `article lang="&language;"`.
- Document identity and metadata:
  - `article id="fontinst"`,
  - `date` = `2021-04-09`,
  - `releaseinfo` = `Plasma 5.20`.
- KDE entity usage includes: `&Craig.Drummond;`, `&RMB;`, `&kfontview;`.
- UI/asset references:
  - image: `edit-delete.png`,
  - help link: `help:/kfontviewer/index.html`.

### Dependencies
- KDE documentation toolchain resolving DocBook + KDE entity sets.
- Plasma Workspace localization structure under `po/tr/docs/...`.
- Runtime help ecosystem for `help:/` links and related apps (`kfontviewer`).

### Integration role
- Provides localized in-app/user-manual guidance for the Font Installer KCM.
- Encodes expected UI behavior (group semantics, privilege boundaries between personal/system fonts, duplicate-font workflow), which supports user onboarding and troubleshooting.

### Risks
- **Version drift**: text is tied to Plasma 5.20; UI/actions may differ in newer Plasma.
- **Localization drift**: Turkish translation may lag behind upstream source updates.
- **Reference fragility**: unresolved entities, missing image assets, or stale `help:/` targets can break rendering.
- **Operational ambiguity**: admin privilege steps and drag/drop behaviors must stay consistent with actual KCM behavior to avoid user confusion.

### Study notes
- Key conceptual model: four special groups (`All`, `Personal`, `System`, `Unclassified`) plus drag/drop group assignment.
- Distinguishes **disable/hide** vs **remove/uninstall**, an important behavioral nuance.
- Explicitly documents FontConfig duplicate-file edge case; useful for understanding why removed fonts can “reappear”.
- Good candidate for diffing against upstream English doc when auditing translation freshness.

