# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/kded/index.docbook

Source group: `group-012342-02a9e0fff134`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/kded/index.docbook`

**Purpose**
- Turkish-localized DocBook article for KDE/Plasma “Background Services” (`kded`) help page in System Settings.
- Explains what the Service Manager shows and how users can start/stop startup services.

**Important symbols / configuration**
- DocBook root: `<article id="kded" lang="&language;">`.
- DTD + entity setup:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - `<!ENTITY % Turkish "INCLUDE">` indicates Turkish language variant inclusion.
- Metadata:
  - Title: `Arka Plan Hizmetleri`
  - Date: `2015-04-08`
  - Release: `Plasma 5.3`
  - Translator credit included.
- UI terms documented via semantic tags:
  - `Hizmet Yöneticisi`, `İsteğe Bağlı Yüklenen Hizmetler`, `Başlangıç Hizmetleri`
  - Buttons/state labels: `Başlat`, `Durdur`, `Çalışıyor`, `Çalışmıyor`, `Durum`, `Kullanım`.

**Dependencies**
- Depends on KDE DocBook toolchain and `kdedbx45.dtd`.
- Uses KDE XML entities (e.g., `&kde;`, `&language;`) resolved by build/localization infrastructure.
- Part of `po/tr` translation tree, so tied to localization packaging workflows.

**Integration role**
- End-user documentation component for the KControl/KDED module in Plasma desktop docs.
- Provides localized operational guidance for service visibility and runtime/startup control behavior.

**Risks / quality concerns**
- Content age mismatch risk: metadata targets Plasma 5.3 (2015); current UI/labels/behavior may have changed.
- Translation consistency risk if source English docs evolved but this localized file was not synchronized.
- Minor wording duplication appears (“KDE Ardalan Süreçleri’nin ... başka bir adıyla ...”), potentially a translation artifact.

**Study notes**
- Treat this as documentation-only (no executable logic), but semantically important for UX correctness.
- For modernization research, compare against current upstream `kded` docs/UI strings to detect drift.
- Verify whether “optional loaded services” are still non-manipulable in current Plasma behavior.

