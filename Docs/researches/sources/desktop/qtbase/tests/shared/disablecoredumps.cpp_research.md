# Research: sources/desktop/qtbase/tests/shared/disablecoredumps.cpp

Source group: `group-017406-36bcd02ebd8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/shared/androidutils.h`
- **Purpose**: Tiny helper returning Android ABI name string based on compile-time architecture macros.
- **Important symbols/config**: `androidAbi()`; checks `__aarch64__`, `__arm__`, `__i386__`, `__x86_64__`.
- **Dependencies**: `QString` only.
- **Integration role**: Shared test utility for ABI-aware test paths/artifacts on Android builds.
- **Risks**: No fallback/`#else` return path; unsupported arch could trigger undefined behavior or compile warnings depending on toolchain settings.
- **Study notes**: Verify all target Android ABIs used by this test suite are covered.

### `sources/desktop/qtbase/tests/shared/disablecoredumps.cpp`
- **Purpose**: Process-start side-effect to suppress crash/core-dump dialogs in test helpers, including non-Qt binaries.
- **Important symbols/config**: `disableCoreDumps()`, `DisableCoreDumps` static instance (`disableCoreDumpsConstructorFunction`) for auto-execution.
- **Dependencies**: Platform APIs (`windows.h`, `unistd.h`, optional `sys/resource.h`, MSVC `_CrtSetReportMode`).
- **Integration role**: Linked into helper executables to reduce interactive crash UI and stabilize CI behavior.
- **Risks**: Global constructor side effects may be surprising; Unix comment says “no dialogs” but implementation is core-limit change (dialog semantics platform-dependent).
- **Study notes**: Confirm which helpers include this object file and whether early init order matters.

### `sources/desktop/qtbase/tests/shared/fakedirmodel.h`
- **Purpose**: Builds deterministic in-memory fake directory tree for model/view tests.
- **Important symbols/config**: `StandardItemList`, `coloredIcon()`, `addFileEntry()`, `createDirEntry()`, `addDirEntry()`, `populateFakeDirModel()`.
- **Dependencies**: `QStandardItemModel`, `QStandardItem`, `QIcon/QPixmap/QImage`, `QStringList`.
- **Integration role**: Reusable fixture for tests of directory-like UI components (explicit note references `qcolumnview::moveCursor()` behavior).
- **Risks**: Heap allocations via `new QStandardItem` rely on model ownership; hardcoded labels/sizes can couple tests to exact strings.
- **Study notes**: The intentionally empty `lost+found` before `tmp` is behavioral test data, not arbitrary structure.

### `sources/desktop/qtbase/tests/shared/filesystem.h`
- **Purpose**: `QTemporaryDir`-backed filesystem fixture for creating dirs/files and (on Windows) links/junctions.
- **Important symbols/config**: `FileSystem` class, `tempFilePattern()`, `createDirectory/createFile/createFileWithContent`, Windows `Result`, `createSymbolicLink()`, `createNtfsJunction()`.
- **Dependencies**: Qt Core I/O classes; on Windows uses `qt_windows.h`, `winioctl.h`, Win32 APIs (`CreateSymbolicLink`, `DeviceIoControl`, etc.).
- **Integration role**: Shared test infra for path, symlink, and reparse-point scenarios.
- **Risks**: 
  - Windows-only code has privilege/version/filesystem constraints (NTFS required for junctions).
  - `openFileForWrite()` returns raw pointer (wrapped by callers in `QScopedPointer`, but ownership pattern is easy to misuse).
  - `createNtfsJunction()` uses fixed buffer sizing and low-level struct packing assumptions.
- **Study notes**: `tempFilePattern()` includes app name, helping isolate concurrent test runs.

### `sources/desktop/qtbase/tests/shared/localechange.h`
- **Purpose**: Scoped locale mutation helper that also refreshes Qt system-locale cache.
- **Important symbols/config**: `QTestLocaleChange::resetSystemLocale()`, `TransientLocale` RAII class, optional `TRANSIENT_ENV` logic on Unix non-macOS.
- **Dependencies**: `QLocale`, private `qlocale_p.h` (`QSystemLocale`), C `setlocale`, Qt env APIs (`qgetenv/qputenv/qunsetenv`).
- **Integration role**: Makes locale-sensitive tests deterministic and restorable.
- **Risks**: Uses private Qt header/API; process-global locale/env mutation is not thread-safe and may interfere with parallel tests.
- **Study notes**: Category-to-env mapping is explicit and guarded with `Q_UNREACHABLE`/`qFatal` for unsupported LC categories.

### `sources/desktop/qtbase/tests/shared/nativewindow.cmake`
- **Purpose**: Defines `nativewindow` INTERFACE target and conditionally enables platform-specific implementation.
- **Important symbols/config**: `HAVE_NATIVE_WINDOW` compile definition; condition gate `APPLE OR WIN32 OR QT_FEATURE_xcb OR ANDROID`.
- **Dependencies**: Always `Qt::Core`; adds `XCB::XCB` and `XCB::ICCCM` when `QT_FEATURE_xcb`; adds `.mm` source on Apple.
- **Integration role**: Build-system wiring so tests can consume a uniform native-window helper where available.
- **Risks**: INTERFACE target with sources/defs can be subtle across generators; unsupported platforms silently skip implementation (`return()`).
- **Study notes**: Header is always exposed; behavior guarded at compile-time via `HAVE_NATIVE_WINDOW`.

### `sources/desktop/qtbase/tests/shared/nativewindow.cpp`
- **Purpose**: NativeWindow implementation for Windows, XCB, and Android backends.
- **Important symbols/config**:
  - Windows: `ScopedDpiAwareness`, `CreateWindowEx`, style switch POPUP→OVERLAPPED on first show.
  - XCB: static global `Connection`, `xcb_create_window`, ICCCM normal hints, reparenting.
  - Android: JNI `View` construction and visibility/geometry wrappers.
- **Dependencies**: Platform APIs + Qt wrappers (`qscopeguard`, JNI types, xcb/icccm).
- **Integration role**: Provides cross-platform native handle object usable in tests for parenting/visibility/geometry interop.
- **Risks**:
  - XCB `geometry()` dereferences reply without null-check.
  - Windows behavior intentionally approximates Qt window behavior (“FIXME” note).
  - Android `setGeometry()` is no-op by design, so semantics differ by platform.
- **Study notes**: Parent APIs use top-level ancestor/superview notions that vary by backend; tests should not assume identical semantics.

### `sources/desktop/qtbase/tests/shared/nativewindow.h`
- **Purpose**: Cross-platform `NativeWindow` abstraction declaration, enabled only with `HAVE_NATIVE_WINDOW`.
- **Important symbols/config**: Backend-specific `Handle` typedefs, conversion `operator WId()`, parent/geometry/visibility methods.
- **Dependencies**: `qglobal`, `QRect`, `WId`; conditional platform headers/JNI declarations.
- **Integration role**: Single include point for tests needing backend-native window handles.
- **Risks**: Entire class absent without `HAVE_NATIVE_WINDOW`; callers must guard usage in build/test config.
- **Study notes**: API surface is intentionally minimal and backend-dependent details are hidden behind `Handle`.

### `sources/desktop/qtbase/tests/shared/nativewindow.mm`
- **Purpose**: Apple (macOS/UIKit) `NativeWindow` implementation using ObjC view subclass.
- **Important symbols/config**: `View` subclass with pink background layer, top-level window creation path on macOS in `setVisible()`.
- **Dependencies**: AppKit/UIKit plus Qt geometry helpers (`QRectF`↔`CGRect`) and `nativewindow.h`.
- **Integration role**: Completes cross-platform native window helper for Apple targets.
- **Risks**:
  - `CGColorCreateGenericRGB` result is assigned without visible release handling in this file.
  - macOS top-level mode does not support `setGeometry()/geometry()` (returns early/empty), diverging from other platforms.
- **Study notes**: Parenting is implemented via add/remove subview; top-level window lifecycle is managed when visibility toggles.

