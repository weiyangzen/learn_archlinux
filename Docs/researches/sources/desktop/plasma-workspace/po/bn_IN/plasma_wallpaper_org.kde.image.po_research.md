# Research: sources/desktop/plasma-workspace/po/bn_IN/plasma_wallpaper_org.kde.image.po

Source group: `group-012719-ecc20e325ee2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/bn_IN/plasma_wallpaper_org.kde.image.po`

**Purpose**
- Bengali (India) localization catalog for Plasma’s image/slideshow wallpaper UI and related wallpaper-setting CLI/plugin surfaces.

**Important symbols / configuration**
- PO header metadata:
  - `Language: bn_IN`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Very old translator revision (`PO-Revision-Date: 2008-12-22`) vs modern template timestamp (`POT-Creation-Date: 2026-02-06`).
- Context-heavy entries use `msgctxt` (`@title:window`, `@action:button`, `@item:inlistbox`, etc.), which disambiguate similar English strings.
- Many `#, fuzzy` flags and many empty `msgstr ""` entries indicate incomplete/uncertain translations.
- Pluralized slideshow interval strings (`%1 hour/minute/second`, singular+plural forms) are present but untranslated.
- Obsolete historical strings retained as `#~` for reference.

**Dependencies**
- KDE/Qt i18n toolchain (Gettext PO + KI18n runtime behavior).
- Source call sites in QML/C++ modules referenced by comments (e.g., `imagepackage/...qml`, `plasma-apply-wallpaperimage.cpp`, `plugin/imagebackend.cpp`, `wallpaperfileitemaction.cpp`).

**Integration role**
- Supplies localized text for:
  - Wallpaper picker/config UI.
  - Slideshow controls and folder management.
  - File manager “Set as Wallpaper” actions.
  - `plasma-apply-wallpaperimage` command output/errors.
- Missing entries likely fall back to source language (English) at runtime.

**Risks**
- High localization drift: catalog is old while source strings are recent.
- Untranslated/fuzzy strings create mixed-language UX in bn_IN.
- Placeholder-sensitive strings (`%1`, HTML-like `<nl/>`, quoted literals) are error-prone if translated incorrectly.
- Terminology inconsistency likely due to partial legacy carryover (some old strings translated, newer feature strings not).

**Study notes**
- Prioritize review of active empty/fuzzy entries tied to current features: dynamic wallpapers, add/get/select actions, slideshow ordering/timing, error messages.
- Validate placeholder/markup integrity before accepting translations.
- Obsolete `#~` entries can be ignored for runtime behavior but help trace terminology history.

---

## FILE: `sources/desktop/plasma-workspace/po/bn_IN/soliduiserver.po`

**Purpose**
- Bengali (India) localization for `soliduiserver` user-facing prompt(s), currently focused on password-required device access messaging.

**Important symbols / configuration**
- Header shows old translator revision (`2008-12-29`) with newer template date (`2025-11-17`).
- Active entry:
  - `'%1' needs a password to be accessed. Please enter a password.`
  - Bengali translation is present.
- Obsolete `#~` entries show previously translated device-action UI strings no longer active in this catalog.

**Dependencies**
- KDE Solid UI server component (`soliduiserver.cpp`) and KI18n/Gettext runtime.
- Placeholder `%1` must remain intact for device label insertion.

**Integration role**
- Provides localized authentication prompt when accessing protected devices/volumes via Solid UI flows.

**Risks**
- Small catalog surface, but timestamp mismatch suggests potential maintenance lag.
- If source strings evolve, old translation may become fuzzy/missing quickly.
- Placeholder safety remains critical (`%1`).

**Study notes**
- Low-volume file: easy to keep fully translated; periodic sync with POT should prevent regressions.
- Keep obsolete strings only as historical reference; runtime impact is from active non-`#~` entries only.

