# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/solid-actions/index.docbook

Source group: `group-012347-1077bd29bcbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/solid-actions/index.docbook`

### Purpose
Turkish DocBook documentation page for KDE Plasma’s **Device Actions** (Solid Actions) KCM module. It explains how users configure actions triggered when new devices are plugged in, including add/edit/remove flows and parameter matching logic.

### Important symbols / configuration
- DocBook root/meta:
  - `<article id="solid-actions" lang="&language;">`
  - DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - Entities: `% Turkish "INCLUDE"`, `% addindex "IGNORE"`
- Release metadata:
  - `<date>2018-12-10</date>`
  - `<releaseinfo>&plasma; 5.14</releaseinfo>`
- Main section IDs (anchor/integration points):
  - `kcm_solid_actions`, `icons-intro`, `add-action`, `edit-action`, `edit-parameter`
- UI terms documented:
  - Buttons: `Ekle`, `Düzenle`, `At / Silinemez / Kaldır`, `Parametreyi Sıfırla`, `Parametre Değişikliklerini Kaydet`
  - Parameter types: `Özellik Eşleşmesi`, `İçerik Bağlantısı`, `İçerik Ayrılığı`, `Aygıt Arayüzü Eşleşmesi`
- Screenshot assets referenced:
  - `main.png`, `add-action.png`, `edit-action.png`

### Dependencies
- KDE DocBook toolchain and KDE-specific DTD/entities (`kdedbx45.dtd`, `&plasma;`, `&Anne-Marie.Mahfouf;`, `&language;`).
- Local image files must exist at expected relative paths for docs rendering.
- Translation pipeline assumptions (`po/tr/...`) indicate this is locale-specific documentation, likely mapped from upstream English source.

### Integration role
- Part of Plasma Desktop localized documentation set under Turkish (`po/tr`).
- Provides user-facing help content for System Settings KCM “Solid Actions”; likely shown in KDE Help/Handbook and packaged with desktop docs.
- Section IDs are likely used for navigation, cross-references, or help-center deep links.

### Risks
- **Translation drift**: content may lag behind current UI/behavior (document is tagged Plasma 5.14).
- **Terminology consistency**: mixed technical terms (e.g., “Katı” for Solid) may conflict with other Turkish KDE docs.
- **Asset/link fragility**: missing/renamed PNG files or broken entity definitions will break rendering.
- **Semantic mismatch**: button labels and behavior descriptions may become inaccurate if UI strings changed.

### Study notes
- This file documents the **logical condition tree** model for device-action visibility (AND/OR/property/interface match), which is key to understanding Solid action triggering.
- Good candidate for comparative review against the English original to detect outdated UI labels and behavior text.
- If modernizing docs, first verify whether Plasma 6 changed the KCM flow, parameter taxonomy, or button naming.

