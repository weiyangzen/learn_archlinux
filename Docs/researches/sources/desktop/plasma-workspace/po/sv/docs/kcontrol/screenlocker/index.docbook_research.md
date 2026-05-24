# Research: sources/desktop/plasma-workspace/po/sv/docs/kcontrol/screenlocker/index.docbook

Source group: `group-013044-7955f3b36353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/sv/docs/kcontrol/screenlocker/index.docbook`

**Purpose**
- Swedish DocBook user documentation for the Plasma *Screen Locking* settings module.
- Explains user-facing behavior for automatic locking, wake-from-suspend locking, passwordless grace period, shortcut setup, and lock-screen appearance customization.

**Important symbols / configuration surfaced**
- DocBook metadata:
  - `<article id="screenlocker" ...>`
  - `<date>2020-07-02</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
  - Swedish translation credit (`Stefan Asserhäll`).
- Localization/entity setup:
  - `<!ENTITY % Swedish "INCLUDE">` and `lang="&language;"` indicate language-variant build pattern.
- User option labels described in text (localized strings):
  - `Lås skärm automatiskt` (auto-lock toggle + inactivity minutes)
  - `Vid uppvaknande ur viloläge` (lock on resume)
  - `Tillåt upplåsning utan lösenord för:` (passwordless unlock grace window)
  - `Snabbtangent` and default `Ctrl+Alt+L`
  - `Anpassa` / `Utseende` / wallpaper type options.

**Dependencies**
- Depends on KDE DocBook toolchain/DTD: `dtd/kdedbx45.dtd`.
- Depends on shared entity definitions for author/contact/language symbols (e.g., `&Mike.McBride;`, `&Ctrl;`).
- Functionally tied to Plasma screen locker implementation and System Settings module labels.

**Integration role**
- Lives under `po/sv/docs/...`, so it is part of localized documentation packaging, not runtime locker logic.
- Serves as user guidance aligned with the Screen Locker KCM UI in Plasma.
- The inline comment indicates cross-repo/module coupling concern:
  - `FIXME code in plasma/kscreenlocker - docbook in plasma/plasma-workspace`.

**Risks / maintenance concerns**
- **Doc drift risk**: release marked Plasma 5.20; UI/behavior may have changed in newer Plasma versions.
- **Cross-module ownership risk**: code/docs split (`kscreenlocker` vs `plasma-workspace`) can delay synchronized updates.
- **Localization accuracy risk**: translated option names must track exact current UI strings to avoid user confusion.

**Study notes**
- Treat this as translation-layer documentation; verify against current KCM UI and upstream English source before editing.
- When auditing behavior, prioritize checking:
  - grace-period semantics,
  - manual-lock immediate password requirement,
  - wake-from-suspend lock option wording,
  - default shortcut availability and configurability.

