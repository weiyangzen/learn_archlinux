# Research: sources/desktop/plasma-workspace/kcms/kfontinst/kio/oxsc-mimetypes-fonts-package.svgz

Source group: `group-012574-0b964faae01c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/128-mimetypes-fonts-package.png`
- **Purpose:** 128x128 RGBA icon asset for the `fonts-package` mime/icon set used by the KIO fonts worker UI.
- **Important data:** PNG header shows Inkscape-generated metadata (`tEXt Software=www.inkscape.org`), 8-bit RGBA.
- **Dependencies/integration:** Installed via `ecm_install_icons(... THEME hicolor)` in this directory’s `CMakeLists.txt`.
- **Risks/study notes:** Binary-only in this view; visual semantics and licensing annotations are not reviewable here. Keep raster variants consistent with the source vector.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/16-mimetypes-fonts-package.png`
- **Purpose:** 16x16 small icon for list/tree/tooling contexts.
- **Important data:** Inkscape-exported PNG, RGBA.
- **Dependencies/integration:** Part of the same icon theme install batch.
- **Risks/study notes:** Pixel-level clarity is critical at this size; verify against vector source when changing artwork.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/22-mimetypes-fonts-package.png`
- **Purpose:** 22x22 icon variant for medium-density UI contexts.
- **Important data:** PNG RGBA, Inkscape metadata present.
- **Dependencies/integration:** Installed to `hicolor` icon theme with other sizes.
- **Risks/study notes:** Asset-only file; no code-level guarantees of stylistic alignment.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/32-mimetypes-fonts-package.png`
- **Purpose:** 32x32 icon variant.
- **Important data:** PNG RGBA, Inkscape-exported.
- **Dependencies/integration:** Registered by `ecm_install_icons`.
- **Risks/study notes:** Maintain visual consistency across size set; no direct runtime logic.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/48-mimetypes-fonts-package.png`
- **Purpose:** 48x48 icon variant.
- **Important data:** PNG RGBA with Inkscape generator tag.
- **Dependencies/integration:** Included in theme install list for this plugin.
- **Risks/study notes:** Binary diff noise is high; use source SVG for meaningful reviews.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/64-mimetypes-fonts-package.png`
- **Purpose:** 64x64 icon variant.
- **Important data:** PNG RGBA, Inkscape metadata.
- **Dependencies/integration:** Installed in the same icon set as 16/22/32/48/128.
- **Risks/study notes:** Ensure naming matches mime/icon lookup expectations (`mimetypes-fonts-package`).

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/CMakeLists.txt`
- **Purpose:** Builds and installs the `kio_fonts` worker plugin and related assets.
- **Important symbols/config:**  
  - `kio_fonts_PART_SRCS` includes `FontInstInterface.cpp`, `KioFonts.cpp`, DBus iface sources.  
  - `ecm_qt_declare_logging_category(... KCM_KFONTINST_KIO ...)` defines logging category.  
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/kio")` registers KIO plugin.
- **Dependencies:** Qt DBus/XML/GuiPrivate, KF6 Archive/KIOCore/KIOWidgets, `kfontinst`.
- **Integration/risk notes:** Installs `fonts.desktop` (Konqueror sidebar virtual folder service) plus hicolor icons. `qt_add_dbus_interface` line is commented, so DBus interface generation is expected from elsewhere.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/FontInstInterface.cpp`
- **Purpose:** Synchronous wrapper around the `org.kde.fontinst` DBus interface for install/remove/list/stat/reconfigure operations.
- **Important symbols/config:**  
  - `OrgKdeFontinstInterface` proxy, `QDBusServiceWatcher`, `m_eventLoop`.  
  - `waitForResponse()` blocks until `status/fontList/fontStat` signal or daemon death.  
  - Auto-starts daemon via `QProcess::startDetached(KFONTINST_LIB_EXEC_DIR "/fontinst")` when not registered.
- **Dependencies:** `FontInst` type registration and status constants, generated DBus iface (`FontinstIface.h`), KIO error codes.
- **Integration/risk/study notes:**  
  - PID-gated signal handling (`pid == getpid()`) prevents cross-process mixups.  
  - No timeout in `waitForResponse()` can hang if daemon never responds.  
  - `folderName()` does blocking `waitForFinished()` call; safe but synchronous.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/FontInstInterface.h`
- **Purpose:** Interface declaration for DBus-backed font operations used by the KIO worker.
- **Important symbols/config:** API methods `install/uninstall/reconfigure/list/statFont/folderName`; slots for DBus callbacks.
- **Dependencies:** `Family.h` data model (`Family`, `Families`), Qt `QObject` + `QEventLoop`.
- **Integration/risk notes:** Encapsulates all daemon communication for `CKioFonts`; stateful members (`m_active`, `m_status`, `m_families`) mean calls are effectively serialized.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/KioFonts.cpp`
- **Purpose:** Main implementation of the `fonts:/` KIO worker (list, stat, get, put, delete, special/reconfigure).
- **Important symbols/config:**  
  - Entry point `kdemain`, plugin metadata class (`fonts.json`).  
  - Helpers: `getFolder`, `removeKnownExtension`, `isScalable`, `writeAll`, `getSize`.  
  - Core flow: `put()` writes upload to temp file then DBus `install`; `get()` resolves font and streams file/zip/thumbnail metadata; `del()` calls DBus `uninstall`; `listDir()/stat()` build UDS entries.
- **Dependencies:** KIO Worker API, Qt MIME/temp APIs, `KZip`, POSIX file/sys calls, internal KFI libs (`Family/Style/File/Fc/Misc/FontInstInterface`).
- **Integration role:** Bridges GUI/file-manager actions on `fonts:/` to backend fontinst daemon and local filesystem metadata.
- **Risks/study notes:**  
  - `writeAll()` handles `EINTR` incorrectly (negative `written` can still adjust pointers/length).  
  - `if (-2 == QT_STAT(...))` check is suspicious (typical `stat` error is `-1`), likely unreachable branch.  
  - In `get()` multi-file zip path, successful return occurs before cleanup; temp zip may leak.  
  - `special()` triggers `reconfigure()` without checking result.  
  - Good study path: trace `put -> handleResp`, `get(thumbnail vs normal)`, and UDS field construction in `createUDSEntry`.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/KioFonts.h`
- **Purpose:** Public class contract for the `CKioFonts` worker.
- **Important symbols/config:** `EFolder` enum, KIO override surface (`listDir`, `put`, `get`, `del`, `copy`, `rename`, `stat`, `special`), response handler `handleResp`.
- **Dependencies:** `KIO::WorkerBase`, POSIX uid/gid types, forward-declared KFI models.
- **Integration/risk notes:** Caches uid/gid lookup results; owns `FontInstInterface` and temp dir lifecycle used during install staging.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/fonts.desktop`
- **Purpose:** Declares a `fonts:/` link entry for KDE sidebar/tree modules.
- **Important symbols/config:** `Type=Link`, `URL=fonts:/`, `Icon=preferences-desktop-font`, `Open=false`, `X-KDE-TreeModule=Directory`, `X-KDE-KonqSidebarModule=konqsidebar_tree`.
- **Dependencies:** KDE desktop entry and i18n naming system (many localized `Name[...]` keys).
- **Integration/risk notes:** Enables discoverability of the virtual font filesystem in legacy sidebar flows; translation maintenance burden is the main risk.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/fonts.json`
- **Purpose:** KIO protocol metadata for registering the `fonts` worker behavior.
- **Important symbols/config:**  
  - Protocol `fonts`, executable `kio_fonts`, `Class: :local`, `output: filesystem`.  
  - Capabilities: `reading/writing/deleting=true`, `copyFromFile=false`, `copyToFile=false`, `linking=false`, `makedir=false`, `maxInstances=1`.
- **Dependencies:** Consumed by KIO plugin framework and matched to `Q_PLUGIN_METADATA(... FILE "fonts.json")`.
- **Integration/risk notes:** `moving=true` appears inconsistent with runtime `rename()` implementation that returns “Cannot move fonts”; likely UX/capability mismatch.

### `sources/desktop/plasma-workspace/kcms/kfontinst/kio/oxsc-mimetypes-fonts-package.svgz`
- **Purpose:** Compressed SVG (`.svgz`) source-like icon asset for `mimetypes-fonts-package`.
- **Important data:** Binary gzipped XML (not human-readable in current form); likely upstream editable master artwork.
- **Dependencies/integration:** Not referenced in this `CMakeLists.txt` install step (PNG sizes are installed instead).
- **Risks/study notes:** Possible orphan/source-only asset. If icon updates are needed, decompress and inspect this first to regenerate PNG sizes consistently.

