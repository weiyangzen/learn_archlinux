# Research: sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/profile/main_pages.json

Source group: `group-014432-1ddcf80232a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/harmonyos/templates/entry/src/main/resources/base/profile/main_pages.json`

### Purpose
Defines the page/module entry list for a HarmonyOS template app profile. It declares which page components are part of the app’s `src` set.

### Important symbols / configuration
- Top-level key: `src` (array of page identifiers).
- Declared pages:
  - `pages/MainWindowNativeNode`
  - `pages/FloatWindowNativeNode`
  - `pages/SubWindowNativeNode`
  - `pages/UiExtensionNativeNode`

### Dependencies
- Depends on matching page resources/modules existing under `pages/` with these exact names.
- Consumed by HarmonyOS app packaging/runtime profile loading (template-side integration point).

### Integration role
- Acts as a registry of available UI/native-node pages for this template entry.
- Likely coordinates multi-window and UI-extension examples (`MainWindow`, `FloatWindow`, `SubWindow`, `UiExtension`) in the Qt HarmonyOS integration template.

### Risks
- Name/path mismatch will break page discovery/loading.
- Reordering/removing entries may affect default navigation/launch behavior depending on framework conventions.
- Template drift risk: this file can go stale if page files are renamed without updating `src`.

### Study notes
- Verify corresponding files exist and naming/casing matches exactly.
- Cross-check with app launch/routing config to identify which listed page is initial entry.
- Compare with other HarmonyOS profile JSONs in repo to confirm whether `src` ordering has semantic meaning.

