# Research: sources/desktop/kwin/src/plugins/squash/package/metadata.json

Source group: `group-011397-5e2c32e9572b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/squash/package/metadata.json`

**Purpose**
Defines the plugin manifest for KWin’s `squash` window effect (the minimize animation that “squashes” windows), including identity, localization, category, and load behavior.

**Important symbols / configuration**
- `KPackageStructure: "KWin/Effect"`: registers this package as a KWin effect.
- `X-Plasma-API: "javascript"`: effect implementation is expected via Plasma JS API.
- `KPlugin.Id: "squash"`: stable plugin identifier.
- `KPlugin.Name` / `Description` (+ many `[...]` locale variants): UI-facing labels and translated text.
- `EnabledByDefault: true`: effect is on by default unless user/system changes it.
- `Category: "Appearance"` and `Icon`: placement/presentation in settings UI.
- `X-KWin-Exclusive-Category: "minimize"`: this effect belongs to an exclusive minimize-effect slot.
- `X-KDE-Ordering: 60`: ordering/priority hint among effects.
- `License: "GPL"` and `Authors`: legal/authorship metadata.

**Dependencies**
- KDE/KPackage metadata loader.
- KWin effect plugin system.
- Plasma JS effect runtime.
- KDE i18n infrastructure for localized `Name[...]` / `Description[...]`.

**Integration role**
This file is the discovery/registration contract that makes the effect visible and selectable in KWin. It does not implement animation logic; it binds the effect into KWin’s plugin lifecycle and settings taxonomy.

**Risks / caveats**
- Exclusive category (`minimize`) can create selection conflicts with other minimize effects (only one active path expected).
- Large localization surface increases translation drift/inconsistency risk.
- `EnabledByDefault` means behavioral/performance impact applies to fresh installs by default.
- `License: "GPL"` is broad (no SPDX precision), which may matter for strict compliance tooling.

**Study notes**
- Next file to inspect is the JS effect entrypoint to understand actual animation logic and runtime cost.
- Verify how KWin resolves `X-KDE-Ordering` and exclusive-category conflicts in practice.

