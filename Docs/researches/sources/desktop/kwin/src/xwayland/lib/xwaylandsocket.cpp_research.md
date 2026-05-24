# Research: sources/desktop/kwin/src/xwayland/lib/xwaylandsocket.cpp

Source group: `group-011461-6c6821558fa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/xwayland/lib/CMakeLists.txt`
- **Purpose:** Builds a reusable static library `KWinXwaylandCommon` for Xwayland support code (`xwaylandsocket.cpp`, `xauthority.cpp`).
- **Important symbols/config:**
  - `ecm_qt_declare_logging_category(...)` defines logging category `kwin_xwl` with identifier `KWIN_XWL`, default severity `Warning`, header `xwayland_logging.h`.
  - `target_include_directories(... PUBLIC ...)` exposes this lib’s headers to dependents.
  - `target_link_libraries(... Qt::Core)` keeps this unit QtCore-only.
- **Dependencies:** CMake + KDE ECM macros, Qt Core.
- **Integration role:** Centralizes low-level Xwayland socket/auth helpers into one link target shared by higher-level Xwayland startup code.
- **Risks/study notes:** Logging category header must exist and stay consistent with call sites (`qCWarning(KWIN_XWL)`).

---

### `sources/desktop/kwin/src/xwayland/lib/xauthority.cpp`
- **Purpose:** Creates a temporary Xauthority file containing MIT-MAGIC-COOKIE-1 credentials for a chosen X display.
- **Important symbols/config:**
  - `writeXauthorityEntry(...)`: serializes one xauth entry in **big-endian** with 16-bit length-prefixed fields.
  - `generateXauthorityCookie()`: 16-byte (128-bit) cookie from `QRandomGenerator::system()`.
  - `generateXauthorityFile(int display, QTemporaryFile *authorityFile)`: writes two entries sharing one cookie:
    - `FamilyLocal` (`256`) with hostname address.
    - `FamilyWild` (`65535`) with empty address.
- **Dependencies:** Qt (`QDataStream`, `QTemporaryFile`, `QStandardPaths`, `QSysInfo`, RNG).
- **Integration role:** Produces the auth file Xwayland needs so clients can authenticate to the X server instance bound to the selected display.
- **Risks:**
  - No null-check for `authorityFile` (caller contract required).
  - No explicit validation of `display` range.
  - If runtime dir is unavailable/unwritable, creation fails.
- **Study notes:** Good reference for exact on-disk xauthority encoding and family usage strategy (local + wild fallback).

---

### `sources/desktop/kwin/src/xwayland/lib/xauthority.h`
- **Purpose:** Minimal public API for xauthority generation.
- **Important symbols/config:** `bool generateXauthorityFile(int display, QTemporaryFile *authorityFile);`
- **Dependencies:** Forward declaration of `QTemporaryFile` only (light header footprint).
- **Integration role:** Keeps callers decoupled from serialization details in `.cpp`.
- **Risks/study notes:** Pointer ownership/lifetime is external; function assumes valid writable object.

---

### `sources/desktop/kwin/src/xwayland/lib/xwaylandsocket.cpp`
- **Purpose:** Allocates an available X11 display socket pair (filesystem + Linux abstract socket), manages lock/socket lifecycle, and exposes FDs for Xwayland.
- **Important symbols/config:**
  - `UnixSocketAddress`: builds `sockaddr_un` for normal vs abstract UNIX sockets.
  - Paths:
    - lock: `/tmp/.X<display>-lock`
    - socket: `/tmp/.X11-unix/X<display>`
  - `tryLockFile(...)`: up to 3 attempts; creates lock with current PID, or removes stale lock if PID is dead (`kill(pid,0)` + `ESRCH`).
  - `listen_helper(...)`: `socket` + `bind` + `listen`; applies `SOCK_CLOEXEC` when mode is `CloseFdsOnExec`.
  - `checkSocketsDirectory()`: validates `/tmp/.X11-unix` existence/type/owner/sticky bit.
  - `XwaylandSocket` ctor scans displays `0..99`, acquires lock, binds sockets, records FDs/paths; dtor closes FDs and removes lock/socket files.
- **Dependencies:** Qt Core (`QFile`, `QCoreApplication`, `QScopeGuard`) + POSIX syscalls (`socket`, `bind`, `listen`, `lstat`, `kill`, `close`).
- **Integration role:** Core display/FD allocator used before launching Xwayland; provides `display()`, `name()` (`":<n>"`), and `fileDescriptors()` for process setup.
- **Risks:**
  - Display search capped at 100.
  - Malformed lock file PID (`0` parse) makes lock unusable until external cleanup.
  - Hardcoded `/tmp` conventions assume standard X11 filesystem layout.
  - Backlog is `1`; likely intentional for X server socket but worth confirming under load assumptions.
- **Study notes:** Strong RAII cleanup (`qScopeGuard` + destructor) reduces leaked FDs/stale files on partial failures.

---

### `sources/desktop/kwin/src/xwayland/lib/xwaylandsocket.h`
- **Purpose:** Public interface for socket allocation object.
- **Important symbols/config:**
  - `enum class OperationMode { CloseFdsOnExec, TransferFdsOnExec }`
  - API: constructor/destructor, `isValid()`, `display()`, `name()`, `fileDescriptors()`.
- **Dependencies:** Qt containers/types (`QList`, `QString`).
- **Integration role:** Encapsulates low-level socket setup state so launcher code can treat it as a validity-checked resource object.
- **Risks/study notes:** Move/copy semantics are not explicitly controlled in header; lifecycle correctness depends on how instances are passed/stored.

