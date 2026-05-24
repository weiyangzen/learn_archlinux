# Research: sources/desktop/powerdevil/po/pt/docs/kcontrol/powerdevil/index.docbook

Source group: `group-013301-8ac622eb8539`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/pt/docs/kcontrol/powerdevil/index.docbook`

**Purpose**
- Portuguese (`pt`) DocBook manual page for KDE Plasma PowerDevil System Settings module (“Gestão de Energia”).
- Documents user-facing configuration flows: power profiles, per-activity overrides, advanced battery thresholds, notifications, and KRunner commands.

**Important symbols/configuration**
- DocBook scaffolding: `<!DOCTYPE ... kdedbx45.dtd>`, `<article id="powerdevil" lang="&language;">`.
- Localization/entities: `% Portuguese "INCLUDE"`, entity-based product names like `&plasma;`, `&systemsettings;`, `&krunner;`.
- Metadata anchors maintenance context: `<date>2016-08-26</date>`, `<releaseinfo>&plasma; 5.7</releaseinfo>`.
- Internal link target: `linkend="energy-saving-setting"`.
- Referenced screenshots/assets: `energy.png`, `activity.png`, `advanced.png`.
- Embedded maintenance comment maps KRunner keywords to source code location:
  `plasma-workspace/runners/powerdevil/PowerDevilRunner.cpp` (lines with `i18nc(... "power profile" ...)`, etc.).

**Dependencies**
- KDE DocBook toolchain and KDE entity definitions (`kdedbx45.dtd`, language/entity expansion).
- PowerDevil/KCM feature set as implemented in Plasma 5.7-era UI.
- KRunner PowerDevil runner keyword set from `plasma-workspace`.

**Integration role**
- Acts as localized end-user documentation under `po/pt/docs`, tied to PowerDevil control module behavior.
- Bridges UI labels/actions with operational concepts (AC/battery/low battery profiles, suspend/hibernate, wireless power saving, activity-specific policies).
- Provides discoverability for runtime control via KRunner keywords.

**Risks**
- High staleness risk: explicitly versioned to Plasma 5.7 (2016), likely diverged from current UI/options.
- Known drift already flagged in-file (`FIXME`) for KRunner keyword localization vs runner source.
- Terminology/UI-string mismatch risk if translators or UI labels changed after this snapshot.
- Asset coupling risk if screenshot filenames or visuals no longer match actual dialogs.

**Study notes**
- Validate against canonical/current English doc and current PowerDevil KCM UI to identify drift.
- Cross-check runner keywords with current `PowerDevilRunner.cpp` i18n keys and Portuguese translations.
- Audit whether “activity” behavior and advanced battery threshold semantics still match runtime behavior.
- If used for migration/research outputs, mark this file as “historical/localization doc; not authoritative for current feature parity.”

