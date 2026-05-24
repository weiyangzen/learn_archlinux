# Research: sources/desktop/plasma-workspace/kcms/kfontinst/dbus/org.kde.fontinst.system-service.cmake

Source group: `group-012571-ce24e6266470`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/CMakeLists.txt`
- **Purpose:** Builds the DBus service binary (`fontinst`) and privileged helper (`fontinst_helper`) for kfontinst.
- **Important symbols/config:** `fontinst_bin_SRCS`, `fontinst_helper_SRCS`, `qt_add_dbus_adaptor(...)`, `kauth_install_helper_files(...)`, `kauth_install_actions(...)`.
- **Dependencies:** `Qt::DBus`, `Qt::Xml`, `KF6::AuthCore`, `KF6::KIOCore`, `kfontinst`.
- **Integration role:** Installs DBus service file and helper binaries into KAuth helper dir; wires policy/action metadata.
- **Risks/study notes:** Shared source lists mean behavior coupling between service and helper; install paths/macros must match runtime expectations.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/FcConfig.cpp`
- **Purpose:** Finds the fontconfig file to edit and injects a `<dir>` entry for font folders.
- **Important symbols/config:** `getConfigFile(bool system)`, `addDir(const QString&, bool)`, `FC_VERSION >= 20300` path preference for `conf.d/00kde.conf`.
- **Dependencies:** Fontconfig APIs (`FcConfigGetConfigFiles`, `FcAtomic*`), Qt DOM APIs, local `Misc` path helpers.
- **Integration role:** Called from `Folder::init()` so user/system font dirs are known to fontconfig.
- **Risks/study notes:** Silent failure paths (lock/write/replace failures not surfaced), regex-based conf.d detection is brittle, signal-safe atomic write is good but no explicit logging.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/FcConfig.h`
- **Purpose:** Public declaration of fontconfig directory-registration helper.
- **Important symbols/config:** `KFI::FcConfig::addDir(const QString&, bool)`.
- **Dependencies:** Forward-declared `QString`.
- **Integration role:** Consumed by `Folder` during initialization.
- **Risks/study notes:** Minimal header surface; logic entirely in `.cpp`.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/Folder.cpp`
- **Purpose:** Maintains per-scope font folder state, disabled-font XML state, and reconfiguration triggers.
- **Important symbols/config:** `CfgFile::modified/updateTimeStamp`, `init`, `loadDisabled`, `saveDisabled`, `configure`, `flatten`, `Flat::build`.
- **Dependencies:** `Misc`, `Family/Style/File` containers, Qt XML/IO, fontconfig, `fc-cache`, `fontinst_x11`.
- **Integration role:** Core storage/model layer used by both DBus service and helper for user/system font inventories and disabled status persistence.
- **Risks/study notes:** `saveDisabled()` exits app on write failure (`qApp->exit(0)`), heavy reliance on external commands, XML parsing tolerates malformed entries by marking dirty and rewriting.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/Folder.h`
- **Purpose:** Declares `Folder` API and data structures for font sets and flattened diff views.
- **Important symbols/config:** `FlatFont` (inherits `Misc::TFont`), `Flat` (`QSet<FlatFont>`), mutation tracking via `m_modifiedDirs`.
- **Dependencies:** `Family`, `Style`, `File`, `Misc`, Qt containers.
- **Integration role:** Shared abstraction for service/helper font bookkeeping and change detection.
- **Risks/study notes:** `qHash(FlatFont)` hashes only `File`, so equality semantics are file-path-centric by design.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/FontInst.cpp`
- **Purpose:** Implements the `org.kde.fontinst` DBus daemon: list/stat/install/remove/move/toggle/reconfigure fonts.
- **Important symbols/config:** Global `theFolders[]`, `isSystem`, timers (`constConnectionsTimeout`, `constFontListTimeout`), `updateFontList`, `performAction`.
- **Dependencies:** Qt DBus/timers, KAuth execute jobs, KIO error codes, fontconfig, POSIX signals/process APIs.
- **Integration role:** Session DBus endpoint; delegates privileged system operations to `fontinst_helper` via KAuth and emits update signals to clients.
- **Risks/study notes:** Uses synchronous `KAuth::ExecuteJob::exec()` in service path (can block loop); signal handlers call complex Qt code (not async-signal-safe); global mutable state increases coupling.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/FontInst.h`
- **Purpose:** Declares DBus-facing daemon class, status/folder enums, slots/signals, and lookup/action helpers.
- **Important symbols/config:** `EStatus`, `EFolder`, `SYS_MASK/USR_MASK`, DBus `Q_CLASSINFO("org.kde.fontinst")`, `registerTypes()`.
- **Dependencies:** Qt DBus/meta-type registration, `Family/Folder` model types.
- **Integration role:** Contract for DBus adaptor generation and internal service orchestration.
- **Risks/study notes:** `registerTypes()` registers `Style` twice; `emergencySave` declared but not shown used/defined in provided chunk.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/FontinstIface.cpp`
- **Purpose:** Generated implementation of DBus proxy wrapper constructor/destructor.
- **Important symbols/config:** `OrgKdeFontinstInterface` ctor binds service/path/interface.
- **Dependencies:** Qt DBus base interface.
- **Integration role:** Client-side access object for calling `org.kde.fontinst`.
- **Risks/study notes:** Auto-generated file; manual edits risk being overwritten.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/FontinstIface.h`
- **Purpose:** Generated DBus proxy API for all methods/signals of `org.kde.fontinst`.
- **Important symbols/config:** No-reply wrappers (`list/install/...`), async replies (`folderName`, `saveDisabled`), overloaded `uninstall(...)`.
- **Dependencies:** Qt DBus, custom `Family/Families` meta-types.
- **Integration role:** Strongly-typed IPC boundary used by UI/clients.
- **Risks/study notes:** Must stay in sync with XML introspection; overloaded DBus methods can be awkward for some bindings.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/Helper.cpp`
- **Purpose:** Privileged KAuth helper implementing filesystem-changing system-font actions.
- **Important symbols/config:** `KAUTH_HELPER_MAIN`, `manage()` method dispatch via `args["method"]`, handlers `install/uninstall/move/toggle/removeFile/reconfigure/saveDisabled`.
- **Dependencies:** KAuth helper runtime, `Folder`, `Utils`, `FontInst` status codes, Qt DOM, POSIX ownership APIs.
- **Integration role:** Executes system-level writes on behalf of unprivileged DBus daemon requests.
- **Risks/study notes:** Same async-signal-safety concern in signal handler; rollback is best-effort; action error reporting packs non-KAuth codes into `ActionReply` error field semantics.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/Helper.h`
- **Purpose:** Declares KAuth helper class and internal action handlers.
- **Important symbols/config:** `ActionReply manage(const QVariantMap&)` plus per-method private helpers.
- **Dependencies:** KAuth, Qt object model.
- **Integration role:** Header contract for KAuth helper executable.
- **Risks/study notes:** Single `manage` entrypoint centralizes control but enforces string-based sub-dispatch.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/Main.cpp`
- **Purpose:** Entrypoint for DBus service process.
- **Important symbols/config:** `QCoreApplication::setQuitLockEnabled(false)` to prevent premature quit after KJob usage.
- **Dependencies:** `FontInst`, Qt core event loop.
- **Integration role:** Boots daemon and runs event loop.
- **Risks/study notes:** Lightweight startup; manual heap allocation of app is simple but unnecessary style-wise.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/Utils.cpp`
- **Purpose:** Font-file type detection and AFM generation utilities used during install/move workflows.
- **Important symbols/config:** `isAAfm`, `isAPfm`, `isAType1`, `createAfm`, `check`.
- **Dependencies:** Fontconfig (`FcFreeTypeQuery`), local `FC` helpers, `WritingSystems`, `Misc::doCmd("pf2afm")`.
- **Integration role:** Validates incoming files and produces metadata (`Family/Style/File`) for insertion into model.
- **Risks/study notes:** PFM parsing is low-level and assumption-heavy; uses extension heuristics; depends on external `pf2afm` availability.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/Utils.h`
- **Purpose:** Public utility interface and file-type enum.
- **Important symbols/config:** `EFileType` values (`FILE_INVALID`, `FILE_BITMAP`, `FILE_SCALABLE`, `FILE_AFM`, `FILE_PFM`).
- **Dependencies:** `Family` model type, Qt `QString`.
- **Integration role:** Shared contract between service/helper and utility implementation.
- **Risks/study notes:** API is small and procedural; caller must enforce policy decisions from returned type.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/fontinst.actions`
- **Purpose:** KAuth action definition and localization metadata for privileged font management.
- **Important symbols/config:** Action `org.kde.fontinst.manage`, `Policy=auth_admin`, `Persistence=session`.
- **Dependencies:** KAuth/polkit integration at runtime.
- **Integration role:** Authorization gate for helper actions triggered by daemon.
- **Risks/study notes:** Single broad action covers many operations; coarse-grained permission model.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/fontinst_x11`
- **Purpose:** Shell helper to regenerate X11 font indexes and filter hidden fonts.
- **Important symbols/config:** Runs `mkfontscale`, `mkfontdir`, rewrites `fonts.scale/fonts.dir`, ends with `xset fp rehash`.
- **Dependencies:** X11 toolchain (`mkfontscale`, `mkfontdir`, `xset`) and POSIX text tools (`egrep`, `awk`, `wc`).
- **Integration role:** Triggered by `Folder::configure()` when modified dirs contain X11 font metadata.
- **Risks/study notes:** Assumes X11 environment and commands exist; limited error handling; filtering logic is line-pattern-based and fragile.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/org.kde.fontinst.service.cmake`
- **Purpose:** Session DBus service template for autostarting `fontinst`.
- **Important symbols/config:** `Name=org.kde.fontinst`, `Exec=@KAUTH_HELPER_INSTALL_ABSOLUTE_DIR@/fontinst`.
- **Dependencies:** CMake configure substitution and DBus service installation path.
- **Integration role:** Makes daemon discoverable/auto-launchable on session bus.
- **Risks/study notes:** Incorrect install macro expansion breaks service activation.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/org.kde.fontinst.system-service.cmake`
- **Purpose:** System DBus service template variant.
- **Important symbols/config:** Same name/exec as session service plus `User=root`.
- **Dependencies:** System bus service install path and root execution policy.
- **Integration role:** Enables root-context activation when system service mode is used.
- **Risks/study notes:** Same service name in multiple contexts requires correct packaging separation to avoid ambiguity.

### FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/dbus/org.kde.fontinst.xml`
- **Purpose:** Canonical DBus introspection contract for `org.kde.fontinst`.
- **Important symbols/config:** Signals `fontList/status/fontStat/fontsAdded/fontsRemoved`; methods for CRUD/toggle/reconfigure plus `folderName` and `saveDisabled`; custom Qt type annotations.
- **Dependencies:** Qt DBus codegen (`qdbusxml2cpp`, adaptor generation) and custom marshaled types (`Families`, `Family`).
- **Integration role:** Source-of-truth for both server adaptor wiring and client proxy generation.
- **Risks/study notes:** Complex tuple signatures increase compatibility risk; dual `uninstall` overload and synchronous `saveDisabled` semantics require careful client handling.

