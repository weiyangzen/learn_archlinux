# Research: sources/graphics/xserver/hw/xquartz/bundle/Resources/Spanish.lproj/Localizable.strings

Source group: `group-022436-56a437202762`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/Spanish.lproj/Localizable.strings`

**Purpose**
- Spanish (`es`) localization table for XQuartz UI strings.
- Maps English source keys to Spanish user-facing text for dialogs, buttons, menu items, and prompts.

**Important symbols/configuration**
- Standard `.strings` key-value entries (`"English key" = "Spanish translation";`), with translator comments.
- High-impact keys include:
  - Quit confirmation flow (`Do you really want to quit X11?`, unsaved-changes warning).
  - RandR mode permission/explanation dialogs (`Enter RandR mode?`, long resolution-change notice).
  - Common actions (`Allow`, `Always Allow`, `Cancel`, `Quit`, `Yes`, `No`).
  - Startup `.xinitrc` migration warning text.
  - Menu labels like `Check for X11 Updates...`.
- Contains placeholder-like control sequence in text (`#%#...A`) that appears to be a runtime shortcut token and must remain structurally intact across locales.

**Dependencies**
- Consumed by Cocoa/Foundation localization lookup (`NSLocalizedString`-style resolution in bundle resources).
- Depends on matching source keys in XQuartz code/UI resources; key text must match exactly.
- Character encoding matters; snippet shows null-separated bytes and replacement glyphs, consistent with UTF-16 `.strings` files being viewed as wrong encoding.

**Integration role**
- Part of `Spanish.lproj` bundle resources loaded when locale resolves to Spanish.
- Supports runtime dialogs tied to X11 server lifecycle (quit, display mode changes, startup environment handling).

**Risks**
- Encoding corruption risk (accented characters already show mojibake in excerpt); can cause broken glyphs or parse issues.
- Using full English sentences as keys is brittle: any upstream source-string edit breaks lookup silently.
- Placeholder/control-token mistranslation or mutation can break runtime formatting/shortcut hints.
- Some translations may be semantically awkward; QA needed for clarity in safety-critical prompts (quit/data-loss, RandR permissions).

**Study notes**
- Verify file encoding via tooling (`plutil`/`iconv`/editor with UTF-16 support) before edits.
- Cross-check key parity with base `Localizable.strings` to detect missing/stale entries.
- Validate placeholder token preservation and accelerator marker handling (`&`) in UI rendering.

---

### `sources/graphics/xserver/hw/xquartz/bundle/Resources/Spanish.lproj/locversion.plist`

**Purpose**
- Metadata manifest describing version/compatibility for the Spanish localization package.

**Important symbols/configuration**
- `LprojLocale = es`: locale identifier.
- `LprojVersion = 106.3` and `LprojCompatibleVersion = 106.3`: localization build/compatibility target.
- `LprojRevisionLevel = 1`: revision increment within that version line.

**Dependencies**
- Parsed by Apple plist consumers in build/runtime tooling.
- Coupled with XQuartz localization/version management conventions; should align with base/localization release versions.

**Integration role**
- Provides localization version bookkeeping so bundle tools/runtime can validate or track lproj compatibility.

**Risks**
- Version mismatch with other locale resources can cause stale or out-of-sync translations to ship undetected.
- Manual edits without synchronized release process may break internal compatibility assumptions.

**Study notes**
- Keep this plist in lockstep with upstream XQuartz localization/version bumps.
- During updates, diff against other `*.lproj/locversion.plist` files to ensure consistent version policy.

