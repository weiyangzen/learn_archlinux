# Research: sources/desktop/kwin/src/helpers/dialoghelper/org.kde.kwin.dialoghelper.desktop.in

Source group: `group-011254-794a2b360f9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/helpers/dialoghelper/CMakeLists.txt`

**Purpose**
Build/install a small helper executable (`kwin_dialog_helper`) and its desktop entry.

**Important symbols / configuration**
- `add_executable(kwin_dialog_helper dialoghelper.cpp)`: defines the helper binary.
- `target_link_libraries(...)`: links KDE Frameworks + Qt GUI/Widgets/private APIs needed by the helper.
- `install(TARGETS ... DESTINATION ${KDE_INSTALL_LIBEXECDIR})`: installs as internal helper (`libexec` style).
- `configure_file(...org.kde.kwin.dialoghelper.desktop...)`: substitutes template variables (notably `@KWIN_DIALOGHELPER_BIN@`) into desktop file.
- `install(FILES ... DESTINATION ${KDE_INSTALL_APPDIR})`: installs desktop entry metadata.

**Dependencies**
- KF6: `ConfigCore`, `GuiAddons`, `GlobalAccel`, `I18n`, `WidgetsAddons`, `WindowSystem`
- Qt: `Qt::Widgets`, `Qt::GuiPrivate` (private API usage)

**Integration role**
This is the build-system entrypoint wiring the runtime helper into KWin packaging and desktop integration.

**Risks**
- Reliance on `Qt::GuiPrivate` can break across Qt internal API changes.
- Correctness depends on CMake variable `KWIN_DIALOGHELPER_BIN` being set as expected.

**Study notes**
- Check top-level CMake for where `KWIN_DIALOGHELPER_BIN` is defined.
- Confirm whether private Qt/X11 dependencies are gated for non-X11 builds elsewhere.

---

### FILE: `sources/desktop/kwin/src/helpers/dialoghelper/dialoghelper.cpp`

**Purpose**
CLI-invoked GUI helper that shows safety/warning dialogs when users trigger risky window-state changes (`fullscreen`, `noborder`), with an optional “undo” action signal back to KWin.

**Important symbols / configuration**
- `shortcut(name)`: resolves KWin global shortcuts via `KGlobalAccel`.
- CLI options:
  - `--wid` window/resource ID
  - `--timestamp` user-action time (required on X11)
  - `--message` (`fullscreen` or `noborder`)
- Platform branch:
  - `isX11 = app.platformName() == "xcb"`
  - On X11: validates timestamp and calls `QX11Info::setAppUserTime(timestamp)`.
- Prompt composition:
  - Chooses message text based on available shortcuts (`Window Fullscreen`, `Window No Border`, `Window Operations Menu`).
- Dialog behavior:
  - `KMessageDialog::QuestionTwoActions` with primary OK and secondary revert action.
  - “Do not show again” persisted via `KConfig("kwin_dialogsrc")` + `KMessageBox::saveDontShowAgainTwoActions("altf3warning", ...)`.
- Exit contract:
  - Secondary action exits with code `2` (explicitly documented as “undo action” signal to KWin).
  - Otherwise exits `0`.

**Dependencies**
- KDE: `KConfig`, `KGlobalAccel`, `KLocalizedString`, `KMessageBox`, `KMessageDialog`, `KWindowSystem`.
- Qt: `QApplication`, `QCommandLineParser`, `QKeySequence`, private `qplatformwindow_p.h`.
- X11-specific: `qtx11extras_p.h`, `xcb/xcb.h`.

**Integration role**
Acts as a KWin-owned out-of-process UX component: KWin launches it with context (`wid`, timestamp, message), helper presents localized guidance, and returns status code KWin interprets for revert logic.

**Risks**
- Uses private Qt headers (`qpa/qplatformwindow_p.h`, `qtx11extras_p.h`) => ABI/API fragility.
- X11-only timestamp validation means launch contract differs across Wayland/X11; caller must supply correct args per backend.
- Hardcoded “dont show again” key `altf3warning` may couple unrelated warnings if reused elsewhere.
- Invalid or direct manual invocation exits with help/error path; external callers must conform strictly.

**Study notes**
- Trace where KWin spawns this helper and interprets exit code `2`.
- Verify how Wayland activation token path is handled by caller (comment indicates env-based activation).
- Audit whether `altf3warning` is intentionally shared across both `fullscreen` and `noborder`.

---

### FILE: `sources/desktop/kwin/src/helpers/dialoghelper/org.kde.kwin.dialoghelper.desktop.in`

**Purpose**
Desktop entry template for the helper executable; primarily metadata/registration rather than user-facing launcher.

**Important symbols / configuration**
- `Exec=@KWIN_DIALOGHELPER_BIN@`: substituted at configure time to concrete binary path.
- `NoDisplay=true`: hides from app menus.
- `Terminal=false`, `StartupNotify=false`, `Icon=dialog-information`.
- Localized `Name[...]` and `Comment[...]` entries for many locales.

**Dependencies**
- Depends on CMake `configure_file` substitution and install pipeline.
- Runtime depends on desktop entry consumers respecting hidden/internal app semantics.

**Integration role**
Provides desktop metadata so the helper can be launched in a desktop-compliant way while remaining non-discoverable to normal users.

**Risks**
- Translation drift/inconsistency (example visible: `Name[sk]=KWin Kill Helper` appears semantically inconsistent with dialog helper naming).
- If `@KWIN_DIALOGHELPER_BIN@` resolves incorrectly, launches fail even if binary exists.

**Study notes**
- Validate generated installed desktop file content in build artifacts.
- Consider QA pass for localization consistency, especially outlier strings.

