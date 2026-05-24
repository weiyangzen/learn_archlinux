# Research: sources/desktop/plasma-workspace/po/cs/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012744-a298ef806997`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/po/cs/docs/kcontrol/screenlocker/index.docbook`

### Purpose
Czech DocBook user documentation for KDE Plasma’s **Screen Locking** System Settings module. It explains behavior and UI options for auto-lock timing, lock-on-wake, password delay, manual lock, shortcut setup, and lock-screen wallpaper/appearance.

### Important symbols and configuration
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook variant dependency.
- Entity toggles:
  - `% Czech "INCLUDE"`: enables Czech language content.
  - `% addindex "IGNORE"`: index behavior control in build pipeline.
- Root metadata:
  - `<article id="screenlocker" lang="&language;">`
  - `<date>2020-07-02</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
- Key UI strings documented:
  - `Automaticky uzamknout obrazovku`
  - `Po probuzení ze spánku zamknout`
  - `Prodleva před vyžádáním hesla`
  - `Klávesová zkratka`
  - Default shortcut `Ctrl+Alt+L`
  - `Nastavit vzhled` / wallpaper type options
- Maintainer note: `FIXME code in plasma/kscreenlocker - docbook in plasma/plasma-workspace`.

### Dependencies
- KDE DocBook toolchain and DTD (`kdedbx45.dtd`).
- Shared entity definitions for author macros (`&Mike.McBride;` etc.) and `&language;`.
- Plasma documentation/i18n build system that packages `po/cs` docs.

### Integration role
Acts as localized end-user help text for the Screen Locker KCM. It bridges UI controls to expected behavior in KDE Help/Settings documentation for Czech users.

### Risks
- **Doc/code drift risk**: explicit `FIXME` indicates code and docs live in different repos/paths.
- **Version staleness**: tagged to Plasma 5.20; behavior/options may differ in newer Plasma.
- **Security UX ambiguity**: “password delay” wording can be misunderstood if UI semantics changed.

### Study notes
- Compare with current English source doc to detect untranslated or outdated options.
- Verify each `guilabel` still matches current KCM labels in Czech UI.
- Track where `&language;` and author entities are defined in this tree to understand full doc assembly.

