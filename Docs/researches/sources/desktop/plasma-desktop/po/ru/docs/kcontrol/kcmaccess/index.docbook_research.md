# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/kcmaccess/index.docbook

Source group: `group-012239-8db4440e886b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/kcmaccess/index.docbook`

### Purpose
- Russian DocBook documentation page for KDE Plasma System Settings module `kcmaccess` (“Специальные возможности” / Accessibility).
- Explains end-user behavior and configuration of accessibility features: bell/visual alerts, modifier-key aids, keyboard filters, activation gestures, mouse keys, and screen reader setup.
- Serves as localized help content tied to Plasma 5.20 (`<releaseinfo>Plasma 5.20</releaseinfo>`, date `08 апреля 2021 г.`).

### Important symbols and configuration
- Root metadata and identity:
- `<article id="kcmaccess" lang="&language;">`
- DocBook DTD: `dtd/kdedbx45.dtd`
- Language switch entity block includes `% Russian "INCLUDE"`.
- Internal anchors and navigation contract via IDs/link targets:
- `accessibility`, `accessibility-intro`, `access-bell`, `access-modifier-keys`, `access-keyboard-filters`, `access-activation-gestures`, `mouse-navigation`, `access-screenreader`.
- Key UI labels are encoded as `<guilabel>...` and key combos with `<keycombo>`, `<keycap>`, implying strict alignment with actual KCM strings.
- Contains translator/reviewer credits and keyword metadata used by KDE docs indexing/search.

### Dependencies
- KDE DocBook toolchain and KDE-specific entities (`&systemsettings;`, `&plasma;`, `&Shift;`, `&Alt;`, etc.).
- Runtime feature dependencies described in text (for screen reader flow):
- `Orca`
- `speech-dispatcher`
- text-to-speech engine (example: `espeak`)
- validation command `spd-say hello`
- External URL dependency: Orca Wikipedia link.

### Integration role
- Part of `po/ru/docs/...`: localized documentation integrated into Plasma help system for Russian users.
- Acts as a UX contract document for KCM Access tabs/options; translations must track real UI option names and behavior.
- Internal `linkend` references indicate this page is self-linked and structured for contextual help navigation.

### Risks
- Version drift risk: text is explicitly for Plasma 5.20; UI labels/workflows may differ in newer Plasma versions.
- Translation completeness risk: file includes commented “missing/explain” blocks for some options (sticky/locking key notifications), signaling known documentation gaps.
- Behavioral staleness risk: assumptions like traditional app menu on `Alt+F1` may not hold across layouts/distributions.
- External dependency fragility: package names and setup steps for screen readers vary by distro; instructions may be partially outdated.
- Terminology mismatch risk if source UI strings changed and Russian help text was not updated.

### Study notes
- Compare against the current upstream English `kcmaccess` DocBook to identify untranslated/removed options and stale instructions.
- Verify all `<guilabel>` strings against current KCM UI to catch label drift (important for accessibility docs).
- Audit commented TODO/missing sections as likely backlog for RU docs parity.
- If building docs, prioritize checking entity resolution and internal `linkend` integrity for this file.

