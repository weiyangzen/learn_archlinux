# Research: sources/desktop/plasma-workspace/po/ru/docs/kcontrol/screenlocker/index.docbook

Source group: `group-012989-abc8cb9126e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/po/ru/docs/kcontrol/screenlocker/index.docbook`

- **Purpose**
  - Russian DocBook help article for KDE Plasma’s **Screen Locker** settings module (`kcontrol/screenlocker`), explaining user-facing options and expected behavior.

- **Important symbols / configuration**
  - XML/DocBook framing:
    - `<!DOCTYPE article ... "dtd/kdedbx45.dtd">` (KDE DocBook variant).
    - Entity toggles: `%addindex "IGNORE"`, `%Russian "INCLUDE"`.
    - `<article id="screenlocker" lang="&language;">`.
  - Metadata:
    - Date: `2 июля 2020 г.`
    - Release target: `Plasma 5.20`
    - Translator/reviewer credits included.
  - Documented settings/behaviors:
    - Auto-lock timeout (`Блокировать экран автоматически после`, minutes).
    - Lock after suspend/wake (`После выхода из ждущего режима`).
    - Password-free grace period (`Разблокировать без пароля в течение`).
    - Manual lock requires password immediately.
    - Shortcut configuration (`Комбинация клавиш`), default `Ctrl+Alt+L`.
    - Lock-screen appearance via `Настроить…` and wallpaper type selection (solid color, single image, slideshow, online download).

- **Dependencies**
  - KDE documentation toolchain for DocBook + localization entities.
  - Plasma screen locker feature implementation and UI strings.
  - Implied coupling to code noted by inline comment:
    - `FIXME code in plasma/kscreenlocker - docbook in plasma/plasma-workspace`.

- **Integration role**
  - Acts as localized end-user documentation consumed by KDE help/system settings docs for the screen locker KCM.
  - Bridges UI controls to user mental model, especially security-related lock/unlock timing behavior.

- **Risks**
  - **Version drift**: text targets Plasma 5.20 (2020), potentially stale against newer Plasma behavior/UI.
  - **Cross-repo drift**: explicit FIXME indicates docs/code live in different components.
  - **Security clarity risk**: grace-period wording must stay aligned with real behavior to avoid unsafe user assumptions.
  - Minor quality issue: duplicate keyword `блокировка экрана` in metadata.

- **Study notes**
  - Verify each described control still exists and matches current labels/semantics.
  - Confirm default shortcut and suspend-lock behavior in current implementation.
  - Track ownership path for updates (screenlocker code vs plasma-workspace docs) before editing to avoid partial fixes.

