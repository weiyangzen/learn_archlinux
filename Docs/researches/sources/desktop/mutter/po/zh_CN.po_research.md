# Research: sources/desktop/mutter/po/zh_CN.po

Source group: `group-011619-b4cb75bcc176`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/zh_CN.po`

- **Purpose**: Simplified Chinese (`zh_CN`) gettext catalog for Mutter UI/CLI strings, keyboard shortcut labels, schema descriptions, runtime errors, and MDK (Mutter Development Kit) UI text.
- **Important symbols/config**:
  - Header metadata indicates active maintenance: `POT-Creation-Date: 2026-02-27`, `PO-Revision-Date: 2026-02-28`.
  - Locale behavior: `Plural-Forms: nplurals=1; plural=0;`.
  - Contains modern keys/features: Wayland/Xwayland controls, experimental features (`kms-modifiers`, `autoclose-xwayland`), monitor/VRR-related text, input-capture/session strings.
  - Large `#~` obsolete block preserves historical Metacity-era strings.
- **Dependencies**:
  - Built from source references in `data/*.xml`, `data/*.gschema.xml.in`, and `src/*`.
  - Consumed by gettext tooling (`msgfmt`/GNOME l10n pipeline) at build/install time.
- **Integration role**:
  - User-facing localization for GNOME Shell/Mutter settings and diagnostics in Simplified Chinese.
  - Helps keep new compositor and Wayland behaviors understandable to end users/admins.
- **Risks**:
  - Very large obsolete tail increases review noise and can hide meaningful diffs.
  - Terminology consistency risk across “monitor/display/output/workspace” and security-sensitive Xwayland grab texts.
  - Translator comments suggest unresolved wording debates (e.g., monitor term choice).
- **Study notes**:
  - Treat this as the most current Chinese baseline in this group.
  - Good candidate to diff against `zh_TW`/`zh_HK` for key coverage gaps and terminology harmonization.

---

## `sources/desktop/mutter/po/zh_HK.po`

- **Purpose**: Traditional Chinese (Hong Kong) catalog for Mutter, historically inherited from Metacity translation set.
- **Important symbols/config**:
  - Clearly stale metadata: `POT-Creation-Date: 2014-08-19`, `PO-Revision-Date: 2014-08-21`.
  - Old source reference style (`../data/...xml.in.h`, `../src/...`) and legacy message set.
  - Includes now-legacy concepts/strings (theme parser internals, old CLI/session wording).
- **Dependencies**:
  - Same gettext consumption model, but tied to an older POT snapshot and older path conventions.
- **Integration role**:
  - Provides zh_HK localization fallback, but likely incomplete for modern Mutter features.
- **Risks**:
  - High drift risk versus current Mutter code: missing newer msgids and feature descriptions.
  - Potentially outdated terminology and inconsistent UX with modern GNOME.
  - Legacy-only entries can create maintenance burden and false confidence in locale completeness.
- **Study notes**:
  - Prioritize freshness audit (`msgmerge`/coverage check) before relying on this locale.
  - Compare against `zh_TW`/`zh_CN` to identify missing modern Wayland/Xwayland and schema strings quickly.

---

## `sources/desktop/mutter/po/zh_TW.po`

- **Purpose**: Traditional Chinese (Taiwan) catalog for Mutter covering modern navigation/system/window actions, schema descriptions, Wayland/Xwayland settings, and runtime diagnostics.
- **Important symbols/config**:
  - More current than zh_HK: `POT-Creation-Date: 2024-05-15`, `PO-Revision-Date: 2024-07-27`.
  - `Plural-Forms: nplurals=1; plural=0;`.
  - Includes newer experimental feature text (e.g., `scale-monitor-framebuffer`, `variable-refresh-rate`) and current `meta-context-main` option strings.
  - Contains obsolete/fuzzy historical entries in `#~` block.
- **Dependencies**:
  - Generated from current-style references (`data/...`, `src/...`) and integrated via gettext in build/runtime.
- **Integration role**:
  - Main Traditional Chinese localization likely used for up-to-date GNOME/Mutter deployments where `zh_HK` is stale.
- **Risks**:
  - Some translation quality/consistency issues in long technical descriptions (terminology density, punctuation/wording drift).
  - Obsolete block still large; can obscure active translation maintenance.
  - Feature-list strings can go stale quickly as experimental keywords change.
- **Study notes**:
  - Best Traditional Chinese base in this group for modernization work.
  - Useful reference locale for updating `zh_HK` while preserving region-specific phrasing.

