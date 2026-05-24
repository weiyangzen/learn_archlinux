# Research: sources/desktop/qtbase/mkspecs/solaris-cc-64/qplatformdefs.h

Source group: `group-013841-ad7d33e09f3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/solaris-cc-64/qmake.conf`

**Purpose**
Defines the Qt `qmake` toolchain/make settings for building Qt and Qt apps on Solaris using Sun Studio/Forte in 64-bit mode.

**Important symbols / configuration**
- `MAKEFILE_GENERATOR = UNIX`, `QMAKE_PLATFORM = solaris`: selects Unix/Solaris generation path.
- `QMAKE_COMPILER = sun_cc`, compilers:
  - C: `QMAKE_CC = cc`
  - C++: `QMAKE_CXX = CC`
- 64-bit targeting:
  - `QMAKE_CFLAGS = -xarch=generic64`
  - `QMAKE_LFLAGS = -xarch=generic64`
- Shared library behavior:
  - `QMAKE_CFLAGS_SHLIB = -KPIC`
  - `QMAKE_LFLAGS_SHLIB = -G`
  - `QMAKE_LFLAGS_SONAME = -h...`
- Threading:
  - compile/link flags `-mt`
  - runtime libs `-lpthread -lrt`
- Symbol visibility and stricter linking:
  - `QMAKE_CFLAGS_HIDESYMS = -xldscope=hidden`
  - `QMAKE_LFLAGS_NOUNDEF = -z defs`
- Solaris/OpenWindows include/lib roots:
  - `/usr/sfw/include`, `/usr/sfw/lib/64`
  - `/usr/openwin/include`, `/usr/openwin/lib/64`
- Networking/X11/OpenGL libs explicitly listed (`-lxnet`, `-lsocket`, `-lnsl`, `-lX11`, `-lGL`, etc.).
- `load(qt_config)` pulls in broader Qt build feature config.

**Dependencies**
- `include(../common/unix.conf)` baseline Unix qmake behavior.
- Sun compiler toolchain (`cc`, `CC`) and Solaris system library layout.
- External tools: `flex`, `yacc`, `nm`, `objcopy`.

**Integration role**
Acts as the platform mkspec consumed by qmake when this target is selected; propagates compiler/linker flags and system paths into generated Makefiles across Qt modules.

**Risks**
- Hardcoded legacy paths (`/usr/openwin`, `/usr/sfw`) may not exist on newer Solaris/Illumos setups.
- Warning flags are effectively disabled (`QMAKE_CFLAGS_WARN_ON` empty), reducing compile-time signal.
- Tight coupling to Sun compiler flag semantics (`-xarch`, `-G`, `-mt`).

**Study notes**
- Header comments explain LP64 + X/Open rationale (XNS5, `_XOPEN_SOURCE=500`), which is implemented in the paired platform header rather than directly in `QMAKE_CFLAGS`.
- Useful file for tracing Solaris-specific ABI/link behavior when debugging build portability issues.

---

## `sources/desktop/qtbase/mkspecs/solaris-cc-64/qplatformdefs.h`

**Purpose**
Provides Solaris-specific low-level platform definitions/includes for Qt’s POSIX abstraction layer under the `solaris-cc-64` mkspec.

**Important symbols / configuration**
- API feature macros set before system headers:
  - `_XOPEN_SOURCE 500`
  - `__EXTENSIONS__`
- Includes Qt global config via `#include "qglobal.h"` then Solaris/POSIX headers.
- Enables large-file related POSIX behavior:
  - `#define QT_USE_XOPEN_LFS_EXTENSIONS`
  - then includes `../common/posix/qplatformdefs.h`.
- Socket connect wrapper:
  - `#undef QT_SOCKET_CONNECT`
  - `#define QT_SOCKET_CONNECT qt_socket_connect`
  - inline `qt_socket_connect(...) { return ::connect(...); }`
- `QT_SNPRINTF`/`QT_VSNPRINTF` mapped to global `::snprintf`/`::vsnprintf`.
- Final `#undef connect` cleanup if macroized.

**Dependencies**
- Relies on Solaris libc/header behavior under X/Open feature-test macros.
- Depends on common POSIX Qt platformdefs include for shared type/function macro base.

**Integration role**
This header is part of Qt’s platform abstraction boundary: it normalizes Solaris quirks (notably `connect` macro remapping under X/Open modes) so higher Qt code can use consistent Qt macros/interfaces.

**Risks**
- Feature-test macros are global and order-sensitive; incorrect include order elsewhere can cause API mismatch.
- Socket workaround assumes specific Solaris header macro behavior; brittle if libc/header behavior changes.
- Uses legacy `_XOPEN_SOURCE 500`, which may expose older API set expectations.

**Study notes**
- The custom `QT_SOCKET_CONNECT` path is the key Solaris compatibility hook here.
- Read together with this mkspec’s `qmake.conf`: one defines compile/link environment, this file defines C/C++ header-level API surface normalization.

