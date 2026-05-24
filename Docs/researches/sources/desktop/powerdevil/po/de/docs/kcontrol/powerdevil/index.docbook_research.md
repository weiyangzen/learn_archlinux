# Research: sources/desktop/powerdevil/po/de/docs/kcontrol/powerdevil/index.docbook

Source group: `group-013247-fb3bfa746dde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/de/docs/kcontrol/powerdevil/index.docbook`

**Purpose**
- German DocBook manual page for KDE Plasma PowerDevil KCM (`Energieverwaltung`), describing UI behavior and user-facing power-management features.
- Documents configuration areas: energy-saving profiles, per-activity overrides, advanced battery thresholds/notifications, and KRunner commands.

**Important Symbols / Configuration**
- DocBook metadata and localization:
  - `<!ENTITY % German "INCLUDE">`, `lang="&language;"`, translator credit, release marker `&plasma; 5.7`, date `2016-08-26`.
- Structural IDs used for internal linking and section targeting:
  - `kcm_powerdevilconfig`, `energy-saving-setting`, `activity-setting`, `advanced-settings`, `powerdevilrunner`, `runnerwords`.
- UI feature terms captured as authoritative docs strings:
  - Profiles: `Am Netzkabel`, `Im Akkubetrieb`, `Im Akkubetrieb bei niedrigem Ladestand`.
  - Actions/settings: screen brightness/dimming, display power-off timeout, suspend/hibernate/shutdown/lock, button/lid handling, script execution, wireless power saving.
  - Advanced battery thresholds: `Niedriger Ladestand`, `Kritischer Ladestand`, critical action policy.
- Embedded screenshots referenced as assets: `energy.png`, `activity.png`, `advanced.png`.

**Dependencies**
- Doc toolchain: KDE DocBook DTD (`dtd/kdedbx45.dtd`) and KDE entity set (`&plasma;`, `&krunner;`, `&eg;`, author entities).
- Runtime feature assumptions documented in text:
  - PowerDevil depends on Solid hardware abstraction.
  - Battery-related settings are conditional on detected battery hardware.
- Cross-reference dependency:
  - Internal link from activity section to `energy-saving-setting`.

**Integration Role**
- Serves as localized end-user documentation tied to KDE System Settings module behavior.
- Helps align translated UI/help text with actual PowerDevil/KRunner capabilities.
- Acts as part of KDE docs + i18n pipeline rather than executable logic.

**Risks / Mismatch Signals**
- Version staleness risk: content pegged to Plasma 5.7 (2016), likely diverges from current PowerDevil UI/behavior.
- Explicit `FIXME` notes possible keyword mismatch between documented German KRunner terms and runner source (`PowerDevilRunner.cpp` English command list shown in comment).
- Translation quality/accuracy risks from minor wording/typo artifacts (e.g., punctuation/grammar inconsistencies) that may reduce clarity.
- Screenshot drift risk if UI changed but image assets/docs not updated.

**Study Notes**
- Verify doc-to-code parity by comparing documented KRunner keywords with current runner i18n strings and matching locale catalogs.
- Check whether section IDs are referenced elsewhere (TOC, external links, translated docs) before edits.
- If updating, treat this as a localization + documentation synchronization task: source behavior first, then screenshots, then prose.
- Keep hardware-conditional behaviors explicit (battery-present gating, supported capabilities probing) since this is central to PowerDevil UX.

