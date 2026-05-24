# Research: sources/desktop/plasma-desktop/po/tr/docs/kcontrol/solid-device-automounter/index.docbook

Source group: `group-012348-18d8dba17433`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/tr/docs/kcontrol/solid-device-automounter/index.docbook`

### Purpose
Turkish DocBook documentation page for KDE Plasma’s **Solid Device Automounter** settings module (“Aygıtı Kendiliğinden Bağla”). It explains how users configure automatic mounting of removable storage and how global rules interact with per-device overrides.

### Important symbols / configuration surfaced
- Doc metadata:
  - `article id="solid-device-automounter"`
  - `lang="&language;"` with Turkish entity include (`<!ENTITY % Turkish "INCLUDE">`)
  - `date` = `2021‒04‒08`, `releaseinfo` = `&plasma; 5.20`
- Core UI options documented:
  - `Çıkarılabilir ortamların otomatik bağlanmasını etkinleştir` (master enable; disables all automount behavior if off)
  - `Yalnızca daha önce elle bağlanmış...` (only previously manually mounted/remembered devices)
  - `Oturum açılışında tüm çıkarılabilir ortamları...`
  - `Takıldığında çıkarılabilir ortamı...`
  - Per-device override list (`Otomatik bağla`) with `Oturum Açıldığında` and `Takıldığında`
  - `Aygıtı Unut` button behavior tied to remembered-device mode

### Dependencies
- KDE DocBook DTD: `dtd/kdedbx45.dtd`
- KDE XML entities/macros used in text: `&plasma;`, `&USB;`, `&eg;`, `&language;`
- Translation/localization pipeline for Plasma docs (`po/tr/docs/...` path indicates Turkish locale documentation asset)

### Integration role
Acts as end-user help content for the System Settings KCM (kcontrol module) for automounting. This file does not implement logic; it documents behavior and precedence rules users see in UI, supporting consistency between product behavior and localized help.

### Risks / maintenance concerns
- Behavior drift risk: documented precedence (global enable vs per-device overrides) can become stale if automounter logic/UI changes.
- Terminology consistency risk in Turkish localization (especially nuanced “remembered device” semantics and “forget device” action).
- Version pinning (`Plasma 5.20`) may mislead if shown in newer releases without updates.

### Study notes
- Key rule hierarchy captured clearly: global automount enable is authoritative; per-device overrides only apply when global automount is enabled.
- “Remembered” definition depends on actual file access, not merely USB connection/power.
- Useful reference when validating UX copy and help-text parity for automount settings in localized Plasma builds.

