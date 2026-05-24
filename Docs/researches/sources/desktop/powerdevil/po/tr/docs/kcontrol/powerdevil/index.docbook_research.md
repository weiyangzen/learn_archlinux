# Research: sources/desktop/powerdevil/po/tr/docs/kcontrol/powerdevil/index.docbook

Source group: `group-013325-ddaf5fba926b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/tr/docs/kcontrol/powerdevil/index.docbook`

**Purpose**
- Turkish DocBook user documentation for KDE Plasma Power Management (`powerdevil`) settings module.
- Explains UI behavior and options for AC/battery/low-battery states, suspend/display policies, advanced battery settings, and KRunner control keywords.
- Serves as end-user help content (not runtime power logic).

**Important symbols/configuration**
- DocBook/article metadata:
- `article id="powerdevil"`, Turkish localization via entity includes (`<!ENTITY % Turkish "INCLUDE">`), `lang="&language;"`.
- Release/date markers: `<releaseinfo>&plasma; 6.0</releaseinfo>`, `<date>2024‒02‒09</date>`.
- Main section anchors used for navigation/cross-reference:
- `kcm_powerdevilconfig`, `suspend-session-section`, `display-and-brightness-section`, `other-settings`, `advanced-power-settings`, `powerdevilrunner`, `runnerwords`.
- Screenshot assets referenced:
- `energy.png`, `advanced.png`.
- Keyword taxonomy for discoverability:
- `Plasma`, `sistem ayarları`, `powerdevil`, `güç yönetimi`, `enerji tasarrufu`, `dizüstü güç`.

**Dependencies**
- KDE DocBook toolchain/DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN` and `dtd/kdedbx45.dtd`.
- KDE entity sets (`&plasma;`, author entities, `&krunner;`, key symbols like `&Alt;`).
- Localized UI string alignment with actual PowerDevil/KCM/KRunner implementations.
- Bundled image files (`energy.png`, `advanced.png`) for rendered docs.

**Integration role**
- Part of Turkish `po/tr/docs` documentation tree; integrates with KDE docs/help packaging and translation workflow.
- Mirrors functional areas of PowerDevil KCM and runner so users can map UI actions to system behavior.
- Includes implementation-facing translator note (`FIXME in 5.7`) indicating coupling to `plasma-workspace/runners/powerdevil/PowerDevilRunner.cpp` keywords.

**Risks**
- Keyword drift risk: documented KRunner trigger words can diverge from code-localized commands (explicitly signaled by trailing `FIXME` block).
- Hardware/firmware-dependent behavior is described textually (sleep modes, charge thresholds); if backend support changes, docs may become inaccurate.
- Image/file dependency risk: missing or outdated screenshots can break or mislead rendered help.
- Potential wording inconsistency: one paragraph in “Şu güç profiline geç” references brightness persistence, which may be a carry-over from brightness text and could confuse readers.

**Study notes**
- This file is documentation-focused and high-value for:
- Mapping user-visible power states/actions to conceptual backend capabilities.
- Identifying localization touchpoints likely to regress when runner keywords/UI labels change.
- Reviewing advanced battery guidance text for policy/legal/accuracy updates over time (charge-limit recommendations are stated as generalized guidance).

