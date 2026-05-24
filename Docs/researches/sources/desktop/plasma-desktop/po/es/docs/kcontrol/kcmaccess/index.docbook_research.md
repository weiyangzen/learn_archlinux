# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/kcmaccess/index.docbook

Source group: `group-012027-4315c41c81fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/kcmaccess/index.docbook`

**Purpose**
Spanish DocBook user documentation for KDE Plasma’s Accessibility KCM (`kcmaccess`), describing UI tabs and settings for keyboard, bell, mouse-key navigation, and screen reader setup (Plasma 5.20, dated 2021-04-08).

**Important symbols / configuration surfaces**
- Root metadata: `<article id="kcmaccess" ...>`, `<releaseinfo>Plasma 5.20</releaseinfo>`, localization entities (`% Spanish "INCLUDE"`).
- Section anchors used for navigation/linking:
  - `access-bell`
  - `access-modifier-keys`
  - `access-keyboard-filters`
  - `access-activation-gestures`
  - `mouse-navigation`
  - `access-screenreader`
- UI option names documented in Spanish map to KCM toggles/controls (e.g., sticky keys, slow keys, bounce keys, visible bell, mouse keys acceleration parameters).
- External command/example: `spd-say hola` for speech dispatcher verification.

**Dependencies**
- Doc toolchain: KDE DocBook DTD (`dtd/kdedbx45.dtd`) and KDE entity set/macros (`&kde;`, `&Shift;`, `&Alt;`, etc.).
- Runtime components referenced by docs:
  - Screen reader app (example: Orca)
  - `speech-dispatcher`
  - TTS engine (example: `espeak`)

**Integration role**
- Lives under `po/es/docs/...`: localized end-user docs for Spanish locale.
- Integrates with KDE help/documentation system via DocBook IDs/links and shared entities.
- Acts as translation-layer documentation of KCM behavior rather than implementation logic.

**Risks / quality concerns**
- Embedded translator comments indicate missing/incomplete explanations in this localization (e.g., sticky-key extra options, locking-key notification semantics); potential documentation drift vs current UI.
- Version pinning to Plasma 5.20 suggests possible mismatch with newer Plasma accessibility options/workflows.
- Minor terminology/consistency issues may affect clarity (e.g., repeated/variant phrasing for notification mechanisms).

**Study notes**
- This file is descriptive documentation, not executable config.
- Best follow-up for source research: compare these documented toggles/labels against the actual KCM UI strings and current behavior in the corresponding Plasma module to detect stale or untranslated areas.

