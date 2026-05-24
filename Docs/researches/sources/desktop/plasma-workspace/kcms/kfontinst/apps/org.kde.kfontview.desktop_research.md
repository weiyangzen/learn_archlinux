# Research: sources/desktop/plasma-workspace/kcms/kfontinst/apps/org.kde.kfontview.desktop

Source group: `group-012570-a5688d2828c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/16-apps-kfontview.png`
- **Purpose:** 16x16 raster app icon for `kfontview`.
- **Key data:** PNG RGBA (`IHDR 16x16`, 8-bit, color type 6); `tEXt Software=www.inkscape.org`.
- **Dependencies:** Installed via `ecm_install_icons(...)` in `CMakeLists.txt`.
- **Integration role:** Small-size icon in `hicolor` theme lookup path.
- **Risks / study notes:** Binary asset (hard to diff/review); must stay visually consistent with larger icon variants.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/22-apps-kfontview.png`
- **Purpose:** 22x22 raster icon variant.
- **Key data:** PNG RGBA; Inkscape-authored metadata present.
- **Dependencies:** CMake icon install list.
- **Integration role:** Medium-small icon size for menus/toolbars.
- **Risks / study notes:** Multi-size manual assets can drift in style/detail from source SVG.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/32-apps-kfontview.png`
- **Purpose:** 32x32 raster icon variant.
- **Key data:** PNG RGBA; Inkscape metadata.
- **Dependencies:** `ecm_install_icons`.
- **Integration role:** Standard launcher/list view size.
- **Risks / study notes:** If regenerated, all size variants should be updated together.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/48-apps-kfontview.png`
- **Purpose:** 48x48 raster icon variant.
- **Key data:** PNG RGBA; Inkscape metadata.
- **Dependencies:** CMake install list.
- **Integration role:** Larger app icon contexts.
- **Risks / study notes:** Binary size/noise in commits; verify theme cache refresh behavior after icon changes.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/64-apps-kfontview.png`
- **Purpose:** 64x64 raster icon variant.
- **Key data:** PNG RGBA; Inkscape metadata.
- **Dependencies:** CMake icon installation.
- **Integration role:** High-DPI-ish fallback raster size.
- **Risks / study notes:** No explicit SVG install here for scalable rendering in this CMake file.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/CMakeLists.txt`
- **Purpose:** Builds and installs app binaries/resources for font installer/printer/viewer.
- **Key symbols/config:** `kfontinst_bin`, `kfontprint_bin`, `kfontview_bin`; `OUTPUT_NAME` remaps to `kfontinst`, `kfontprint`, `kfontview`; logging category `org.kde.plasma.kfontview`.
- **Dependencies:** KF6 (Archive/IconThemes/KIO/XmlGui/Parts/DBusAddons/WindowSystem), Qt (PrintSupport/GuiPrivate), X11, internal `kfontinst`/`kfontinstui`.
- **Integration role:** Wiring point for executable composition, desktop files, service menu, icons.
- **Risks / study notes:** `Qt::GuiPrivate` and X11 tie-ins increase fragility/portability risk (esp. Wayland); verify installed assets match runtime expectations.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/CreateParent.h`
- **Purpose:** X11-only helper to create a tiny hidden transient parent window for foreign XID embedding.
- **Key symbols/config:** `static QWidget *createParent(int xid)`; `QX11Info::isPlatformX11()` gate; `XSetTransientForHint`, `XTranslateCoordinates`.
- **Dependencies:** Xlib, Qt private header `qtx11extras_p.h`.
- **Integration role:** Used by printer app `--embed` mode to improve transient dialog behavior for X apps.
- **Risks / study notes:** Marked “Very hacky”; private Qt API and raw X11 geometry logic (`-16` offset) are brittle; returns heap widget ownership to caller.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/Installer.cpp`
- **Purpose:** CLI/GUI entrypoint for font installation workflow.
- **Key symbols/config:** `KFI::CInstaller::install`; personal vs system install dialog; package extraction via `FontsPackage::extract`; install execution via `CJobRunner::exec(CMD_INSTALL, ...)`; `--embed` option and positional URLs.
- **Dependencies:** KIO URL localization, KMessageDialog/KWindowSystem, `JobRunner`, `Misc`, Qt command line.
- **Integration role:** Accepts font URLs (or packages), resolves associated files, dispatches DBus-backed install jobs.
- **Risks / study notes:** Mostly `-1` error returns (low diagnostics); synchronous job/dialog flow can block UI; system-install choice logic depends on root state and dialog path.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/Installer.h`
- **Purpose:** Declares installer orchestration class.
- **Key symbols/config:** `CInstaller(QString parentWindow)`, `install(const QSet<QUrl>&)`, `QTemporaryDir *m_tempDir`.
- **Dependencies:** Qt containers/URL; `QTemporaryDir` forward declaration.
- **Integration role:** State holder between CLI parsing and install execution.
- **Risks / study notes:** Raw pointer lifetime management (`m_tempDir`) handled manually in destructor.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/Printer.cpp`
- **Purpose:** Font sample printing tool with progress UI and background render thread.
- **Key symbols/config:** `CPrintThread::run`, `CPrinter::print`; options `--embed`, `--size`, `--pfont`, `--listfile`, `--deletefile`; page layout constants and `sufficientSpace(...)`.
- **Dependencies:** Qt PrintSupport/Painter/Thread/UI, KDE about/i18n, `CFcEngine`, `FC`, `Misc`, optional `locale.h`, X11 helper (`CreateParent.h`).
- **Integration role:** Converts selected font descriptors into printable preview pages; supports list-file and direct CLI font specs.
- **Risks / study notes:** Helper text-shaping funcs are stubs (`usableStr/hasStr/previewString` always permissive); cancellation is cooperative only; locale mutation and direct `unlink` deserve portability/error-path review.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/Printer.h`
- **Purpose:** Declares printing dialog and worker thread interfaces.
- **Key symbols/config:** `CPrintThread` (`progress`, `cancel`, `m_cancelled`), `CPrinter` (`cancelled`, `progress`, `slotCancelClicked`, `closeEvent` override).
- **Dependencies:** Qt `QDialog`, `QThread`, font list type `Misc::TFont`.
- **Integration role:** Separation of render workload from modal progress UI.
- **Risks / study notes:** Shared `QPrinter*` pointer across thread boundary should be kept under strict lifetime ordering (implemented in cpp, worth regression checks).

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/Viewer.cpp`
- **Purpose:** Standalone font viewer shell around KParts plugin.
- **Key symbols/config:** `CViewer`, `ViewerApplication`, plugin ID `kf6/parts/kfontviewpart`, actions (open/print/shortcuts), DBus activation via `KDBusService::Unique`.
- **Dependencies:** KParts, KXmlGui action system, KConfig, DBus service, QFileDialog, Qt command line.
- **Integration role:** UI host that opens fonts (file dialog or CLI URL), forwards print capability to part, supports single-instance activation with additional URLs.
- **Risks / study notes:** Hard `exit(1)` if plugin load fails; behavior for multiple positional URLs opens multiple windows (intentional but UX-sensitive).

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/Viewer.h`
- **Purpose:** Declares `KParts::MainWindow`-based viewer class.
- **Key symbols/config:** slots `fileOpen`, `configureKeys`, `enableAction`; members `m_preview`, `m_printAct`, `m_openAct`.
- **Dependencies:** KParts main window/read-only part, Qt action/url types.
- **Integration role:** Public contract for viewer control flow and action wiring.
- **Risks / study notes:** Minimal API surface; correctness depends heavily on plugin behavior.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/hisc-apps-kfontview.svgz`
- **Purpose:** Compressed SVG icon asset (likely scalable source/master).
- **Key data:** GZip-compressed SVG (`.svgz`), binary in this snapshot.
- **Dependencies:** Potentially used by icon/theme packaging pipelines, though not listed in shown `ecm_install_icons` set.
- **Integration role:** Candidate high-resolution/scalable icon source.
- **Risks / study notes:** Possible unused/legacy asset (`hisc` naming and not explicitly installed here); verify actual install/use path.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/installfont.desktop`
- **Purpose:** File-manager context-menu service for installing font files/packages.
- **Key symbols/config:** `X-KDE-ServiceTypes=KonqPopupMenu/Plugin,...`; `Actions=installFont`; action `Exec=kfontinst %U`; translated `Name[...]`.
- **Dependencies:** KDE service menu infrastructure and MIME association.
- **Integration role:** Right-click entry point from Dolphin/Konqueror-like environments into `kfontinst`.
- **Risks / study notes:** MIME list maintenance risk (new font MIME types may be missed).

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/kfontviewui.rc`
- **Purpose:** XMLGUI resource file for kfontview window.
- **Key symbols/config:** Empty `<kpartgui name="kfontviewui" version="1">`.
- **Dependencies:** KDE XMLGUI framework expects this resource.
- **Integration role:** Placeholder/root UI definition when actions are largely defined in code/part.
- **Risks / study notes:** Minimal file; future menu/toolbar customization must be added here.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/org.kde.kfontinst.desktop`
- **Purpose:** Desktop entry for Font Installer application.
- **Key symbols/config:** `Exec=kfontinst %U`, `Icon=preferences-desktop-font-installer`, `MimeType=...`, `NoDisplay=true`, extensive localized `Name`/`GenericName`.
- **Dependencies:** Desktop environment app launcher and MIME dispatch.
- **Integration role:** Registers installer as handler/option for supported font MIME types.
- **Risks / study notes:** Hidden launcher (`NoDisplay=true`) implies invocation mainly via MIME/context actions; keep MIME list aligned with service menu and viewer.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/apps/org.kde.kfontview.desktop`
- **Purpose:** Desktop entry for Font Viewer application.
- **Key symbols/config:** `Exec=kfontview %U`, `Icon=kfontview`, MIME handler list, `X-DBUS-StartupType=Unique`, `X-DBUS-ServiceName=org.kde.kfontview`, `X-KDE-HasTempFileOption=true`, `NoDisplay=true`.
- **Dependencies:** Desktop launcher + DBus single-instance startup semantics.
- **Integration role:** MIME-open path into viewer with DBus activation behavior.
- **Risks / study notes:** Unique DBus startup must stay consistent with `Viewer.cpp` service behavior; hidden launcher can complicate discoverability but is intentional for MIME-driven usage.

