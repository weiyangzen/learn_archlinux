# Research: sources/desktop/qtbase/src/harmonyos/templates/AppScope/resources/base/profile/configuration.json

Source group: `group-014419-8ddf1bdb2326`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/harmonyos/templates/AppScope/resources/base/profile/configuration.json`

### Purpose
Defines baseline HarmonyOS app-scope runtime configuration for generated/template projects. This file currently sets global font scaling behavior.

### Important symbols / configuration
- `configuration.fontSizeScale: "followSystem"`
  - Instructs the app to follow the system-wide font size setting rather than forcing an app-specific scale.

### Dependencies
- Consumed by HarmonyOS app packaging/runtime config loader (platform-level behavior).
- No direct code dependency visible in this snippet; behavior depends on HarmonyOS configuration schema support for `fontSizeScale`.

### Integration role
- Lives under `AppScope/resources/base/profile`, so it acts as default app-level profile config in the template pipeline.
- Helps align UI text sizing with OS accessibility/user preferences in downstream Qt/HarmonyOS app builds.

### Risks
- If schema keys change across HarmonyOS versions, this key may be ignored silently.
- Following system scale can expose UI layout overflow/truncation in apps not tested at large accessibility font sizes.
- Template users may assume this is enough for accessibility, but app UI still needs responsive text/layout handling.

### Study notes
- Verify HarmonyOS schema/version docs for accepted `configuration` keys and default values.
- Track where this template is copied into build artifacts to confirm override precedence (base vs product/profile variants).
- Pair review with UI/layout code to ensure large-font robustness.

