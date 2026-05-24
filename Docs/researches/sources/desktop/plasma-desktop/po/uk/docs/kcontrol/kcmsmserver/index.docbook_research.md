# Research: sources/desktop/plasma-desktop/po/uk/docs/kcontrol/kcmsmserver/index.docbook

Source group: `group-012366-aec796fa28b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/plasma-desktop/po/uk/docs/kcontrol/kcmsmserver/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/po/uk/docs/kcontrol/kcmsmserver/index.docbook)

**Purpose**
- Ukrainian DocBook help page for Plasma’s Session Management KCM (`kcmsmserver`).
- Documents logout behavior, session restore modes, and firmware setup-on-reboot option for end users.
- Serves localized in-product/system-help content (not executable logic).

**Important symbols / configuration**
- `<!DOCTYPE ... "dtd/kdedbx45.dtd">`: KDE DocBook 4.5-based DTD dependency.
- Entity toggles: `% Ukrainian "INCLUDE"` controls language inclusion in this file set.
- Root metadata: `<article id="kcmsmserver" lang="&language;">`, `<date>30 січня 2023 року</date>`, `<releaseinfo>Плазма 5.27</releaseinfo>`.
- Key section IDs used for navigation/anchors:
  - `sessions`
  - `sessions-logoutscreen`
  - `sessions-restore`
  - `sessions-firmware`
- User-facing option text captured in `<guilabel>` values:
  - confirm on shutdown/restart/logout
  - restore last session / restore manually saved session / start empty session
  - firmware setup on next reboot
- Session exclusion input format is explicitly documented: colon/comma-separated app names (example `xterm:konsole`).

**Dependencies**
- KDE documentation toolchain resolving:
  - external entities (author macros like `&Jost.Schenck;`)
  - language entity (`&language;`)
  - KDE DocBook DTD.
- Conceptual dependency on actual Plasma KCM UI labels and behavior (must match runtime UI).

**Integration role**
- Localized companion to the Session Management module in System Settings.
- Provides UX guidance for settings that affect `ksmserver`/session restore behavior and reboot-to-firmware flow.
- Likely consumed by KDE Help Center/docs packaging during build.

**Risks**
- Translation/UI drift risk if Plasma UI text or behavior changed after 5.27.
- Documentation may age on Plasma 6+ (especially launcher/session-save wording and firmware option placement).
- Entity/DTD coupling means build failures if shared doc entities or DTD paths change.

**Study notes**
- Compare against upstream English source for semantic parity and stale options.
- Verify whether “Save session” launcher action still exists in current Plasma builds.
- Check whether firmware-entry wording maps to current backend implementation and permissions flow.

