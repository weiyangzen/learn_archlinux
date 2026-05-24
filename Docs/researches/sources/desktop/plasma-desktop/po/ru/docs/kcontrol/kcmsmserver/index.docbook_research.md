# Research: sources/desktop/plasma-desktop/po/ru/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012241-c9d1d1bafb95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ru/docs/kcontrol/kcmsmserver/index.docbook`

### Purpose
Russian DocBook documentation page for KDE Plasma’s **Session Management** KCM (`kcmsmserver`) in System Settings. It explains user-facing behavior for logout, shutdown defaults, and session restore modes.

### Important symbols / configuration surfaced
- Document metadata:
  - `article id="kcmsmserver"`
  - `date`: 22 Mar 2022
  - `releaseinfo`: Plasma 5.25
- Runtime/product entities referenced:
  - `&plasma;` (desktop/session context)
  - `&SDDM;` (login manager constraint for default leave action support)
- User options documented:
  - Confirm logout (`Запрашивать подтверждение при выходе`)
  - Offer shutdown options (`Предлагать параметры выключения`)
  - Default leave action: end session / power off / reboot
  - On login behavior:
    - Restore previous session
    - Restore manually saved session
    - Start with empty session
  - Manual save entry appears under logout menu when relevant
  - Exclusion list input for apps not to restore, separated by `:` or `,` (examples: `xterm:konsole`, `xterm,konsole`)

### Dependencies and doc structure
- Depends on KDE DocBook DTD: `dtd/kdedbx45.dtd`
- Uses localized entity setup (`% Russian "INCLUDE"`), standard KDE doc entities/authors.
- Pure documentation/localization content; no executable logic in this file.

### Integration role
- Part of `po/ru/docs` localized documentation tree.
- Provides Russian help text for the Session Management KCM in Plasma desktop docs.
- Acts as UX guidance aligned to Plasma 5.25 session/logout capabilities and SDDM-related constraints.

### Risks / maintenance concerns
- **Version drift risk**: behavior/options may diverge from newer Plasma/SDDM releases while text remains pinned to 5.25-era semantics.
- **Terminology consistency**: mixed usage around session save/restore modes can become ambiguous if UI labels change upstream.
- **Localization QA**: menu paths and option labels must track actual translated UI strings to avoid user confusion.

### Study notes
- Useful anchor file for mapping session-management UX requirements in RU locale.
- Key area to cross-check during upgrades: “default leave option works only with SDDM” and manual session-save menu visibility condition.
- Parser hint comment (`does this need the full path here?`) indicates an unresolved editorial note worth reviewing in source-doc maintenance passes.

