# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/th.lproj/Localizable.strings

Source group: `group-022474-df755efdc156`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/xserver/hw/xquartz/bundle/Resources/th.lproj/Localizable.strings](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/hw/xquartz/bundle/Resources/th.lproj/Localizable.strings)

- **Purpose**: Thai (`th`) localization table for XQuartz/X11 user-facing UI text (dialogs, buttons, menu items).
- **Important symbols/config**:
  - Keys are English source strings; values are Thai translations.
  - Covers quit confirmation, RandR mode switch prompts, generic actions (`Allow`, `Cancel`, `Quit`, `Yes/No`), `Terminal`, update menu text, and a long startup `~/.xinitrc` warning dialog.
  - Includes escaped newlines (`\n\n`) and at least one opaque token-like fragment (`#%#...`) inside the RandR explanatory text that appears to be runtime-substituted or special-key text.
- **Dependencies**:
  - Loaded by Apple localization mechanisms from `th.lproj` (typically via `NSLocalizedString`-style lookup in Cocoa/AppKit code).
  - Depends on exact key matching with source-language strings.
  - File appears UTF-16 encoded in the excerpt (null-separated glyphs), so encoding correctness is critical.
- **Integration role**:
  - Provides Thai UI text when active locale is Thai; missing keys fall back to another localization (usually English).
  - Supports XQuartz windowing/display-flow UX paths (quit flow, RandR resolution flow, startup environment flow).
- **Risks**:
  - Encoding/display corruption risk (snippet shows garbled rendering if decoded incorrectly).
  - Placeholder/control token breakage risk if edited naively.
  - Long translated strings can overflow dialog layouts or reduce clarity.
  - Using full English sentences as keys makes key churn likely if upstream wording changes.
- **Study notes**:
  - Cross-check key completeness against the base/English `.strings`.
  - Validate encoding and escapes before committing localization edits.
  - Verify runtime rendering for long dialogs and special-token sections in Thai UI.

### [sources/graphics/xserver/hw/xquartz/bundle/Resources/th.lproj/locversion.plist](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/hw/xquartz/bundle/Resources/th.lproj/locversion.plist)

- **Purpose**: Version metadata for the Thai localization bundle.
- **Important symbols/config**:
  - `LprojCompatibleVersion`: `106.5`
  - `LprojLocale`: `th`
  - `LprojRevisionLevel`: `1`
  - `LprojVersion`: `106.5`
- **Dependencies**:
  - Standard Apple XML plist format (`PropertyList-1.0.dtd`).
  - Consumed by localization/version management logic in XQuartz packaging/runtime.
- **Integration role**:
  - Declares locale identity and compatibility/version alignment for this `th.lproj` resource set.
  - Helps tooling/runtime decide whether this localization matches the expected app/resource version.
- **Risks**:
  - Version mismatch can cause locale pack incompatibility or being ignored by update/selection logic.
  - Locale code mismatch with directory naming (`th.lproj`) can break detection.
- **Study notes**:
  - Keep values synchronized with corresponding version metadata in other locale folders and upstream release versioning.
  - Treat as release-coupled metadata; update alongside localization refreshes.

