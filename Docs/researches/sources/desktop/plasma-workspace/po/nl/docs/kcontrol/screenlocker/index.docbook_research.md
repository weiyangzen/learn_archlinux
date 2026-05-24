# Research: sources/desktop/plasma-workspace/po/nl/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012928-38ec442f7fd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/nl/docs/kcontrol/screenlocker/index.docbook`

### Purpose
Dutch DocBook user documentation for KDE Plasma’s **Screen Locking** settings module (`kcontrol/screenlocker`). It explains user-facing behavior and configuration options rather than implementing logic.

### Important symbols / configuration surfaced
- Doc metadata:
  - `article id="screenlocker"`, Dutch language entity include, date `2020-07-02`, release `Plasma 5.20`.
- User options described:
  - `Scherm automatisch vergrendelen` (auto-lock enable + delay in minutes).
  - `Na ontwaken uit slaap` (lock after resume from sleep).
  - `Ontgrendelen zonder wachtwoord toestaan voor` (grace period before password is required again).
  - `Sneltoets` for lock action; default `Ctrl+Alt+L`.
  - `Uiterlijk` → `Configureren` for lockscreen background type:
    - solid color,
    - single image,
    - slideshow/folder,
    - online wallpaper retrieval.
- Security behavior explicitly documented:
  - Manual lock always enforces immediate password requirement.

### Dependencies
- DocBook KDE DTD variant: `dtd/kdedbx45.dtd`.
- Shared KDE doc entities (`&Mike.McBride;`, `&Ctrl;`, etc.) resolved via KDE documentation build system.
- Tied to Plasma screen locker UI/module naming and available controls.

### Integration role
- Part of localized KDE help content (`po/nl/docs`), likely packaged into help center/manuals.
- Serves as translation-layer documentation synchronized with upstream English docs and UI strings.
- The inline FIXME indicates cross-repo/component coupling: code in `plasma/kscreenlocker`, docs in `plasma/plasma-workspace`.

### Risks / maintenance concerns
- **Drift risk**: documented options/hotkeys may diverge from current UI or behavior after Plasma updates.
- **Localization quality risk**: duplicated keyword `schermvergrendeling` and possible terminology consistency issues.
- **Architecture split risk** (noted by FIXME): code/doc location mismatch can delay doc updates when features change.

### Study notes
- Treat this file as a **behavior contract from user perspective** for Plasma 5.20-era screen lock settings.
- For validation, compare against:
  1. current `kscreenlocker` settings UI,
  2. default shortcut definitions,
  3. actual grace-period/security handling on resume/manual lock.
- If doing repo-wide research, flag this as documentation-only evidence, not source-of-truth for runtime behavior.

