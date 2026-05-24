# Research: sources/desktop/powerdevil/po/fr/docs/kcontrol/powerdevil/index.docbook

Source group: `group-013259-935acecb48a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/powerdevil/po/fr/docs/kcontrol/powerdevil/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/fr/docs/kcontrol/powerdevil/index.docbook)

**Purpose**
- French DocBook user documentation for KDE Plasma PowerDevil settings and KRunner power commands.
- Explains UI behavior for energy profiles, advanced battery thresholds, notifications, and runner keywords.

**Important symbols / configuration**
- Doc root and metadata: `<article id="powerdevil" lang="&language;">`, `<date>26-08-2016</date>`, `<releaseinfo>&plasma; 5.7</releaseinfo>`.
- Localization/entity wiring: DTD `kdedbx45.dtd`, entities `% French "INCLUDE"`, `% addindex "IGNORE"`, plus macro entities like `&plasma;`, `&krunner;`, `&pex;`.
- Major section IDs used for navigation/anchors: `kcm_powerdevilconfig`, `energy-saving-setting`, `advanced-settings`, `powerdevilrunner`, `runnerwords`.
- Media references: `energy.png`, `advanced.png`.

**Dependencies**
- KDE DocBook toolchain and entity catalogs for shared substitutions (`&Dario.Freddi;`, translator entities, KDE product entities).
- Matching screenshots/assets packaged with docs.
- Functional alignment with PowerDevil/KRunner runtime behavior (keywords, available actions).

**Integration role**
- Serves as localized help content for Plasma system settings (Power Management KCM) and KRunner usage.
- Bridges UI options to user-understandable behavior, including profile-specific actions and battery policy semantics.

**Risks / gaps**
- Version staleness risk: content targets Plasma 5.7 (2016), potentially diverging from current UI and capabilities.
- Embedded `FIXME` notes show potential keyword mismatch with source (`PowerDevilRunner.cpp` keywords in English); translation may not map exactly to runtime trigger phrases.
- Some phrasing mixes French and English examples (e.g., “Screen Brightness 50”), which can confuse localized users.
- Typographic/wording inconsistencies suggest maintenance drift (`Powerdevil` vs `PowerDevil`, minor grammar issues).

**Study notes**
- When validating docs, compare runner keyword strings against actual i18n command list in `plasma-workspace/runners/powerdevil/PowerDevilRunner.cpp` (referenced in comment).
- Confirm that section IDs are stable if cross-linked elsewhere.
- Verify screenshot filenames and packaging presence to avoid broken help rendering.

