# Research: sources/desktop/plasma-workspace/po/uk/docs/kcontrol/screenlocker/index.docbook

Source group: `group-013091-56f672e1f1fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/uk/docs/kcontrol/screenlocker/index.docbook`

**Purpose**
- Ukrainian DocBook help page for KDE Plasma Screen Locker settings (`id="screenlocker"`).
- Explains user-facing behavior for auto-lock timing, lock-on-wake, temporary passwordless unlock window, manual lock shortcut, and lock-screen appearance/background options.

**Important symbols / configuration**
- DocBook root and localization wiring:
  - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`
  - Entity toggles: `% Ukrainian "INCLUDE"` and `lang="&language;"`
- Metadata:
  - `<title>Блокування екрана</title>`
  - `<date>2 липня 2020 року</date>`
  - `<releaseinfo>Плазма 5.20</releaseinfo>`
- Maintainer/translator blocks (`&Mike.McBride;`, translator credit).
- UI labels documented in text (`<guilabel>...`) include:
  - `Автоматичне блокування екрана`
  - `Після пробудження зі сну`
  - `Дозволити розблокування без пароля протягом`
  - `Клавіатурне скорочення`
  - `Вигляд`
- Shortcut token: `Ctrl+Alt+L` via `<keycombo>`.

**Dependencies**
- KDE DocBook toolchain and KDE DTD variant (`kdedbx45.dtd`).
- Shared entity definitions for author/language placeholders.
- Corresponding KCM/UI implementation in Plasma screen locker modules (not in this file).

**Integration role**
- Acts as localized end-user documentation consumed by KDE Help/Settings docs for the Screen Locker KCM.
- Bridges UI controls to behavior expectations (especially security-sensitive timeout and passwordless grace period).

**Risks / maintenance concerns**
- Explicit drift warning in comment: code/docs split (`plasma/kscreenlocker` vs `plasma-workspace`), raising stale-doc risk.
- Version/date are old (Plasma 5.20, 2020), likely mismatched with newer Plasma behavior/UI labels.
- Security wording around passwordless unlock window could be misunderstood if implementation changed.
- Terminology/grammar quality risk in translation edits over time.

**Study notes**
- Cross-check each documented label against current KCM strings to detect localization or UI drift.
- Verify whether “download backgrounds from internet” is still available and through which plugin path.
- Confirm current semantics of lock-on-wake and grace-period logic in `kscreenlocker` code before reusing this text for modern docs.

