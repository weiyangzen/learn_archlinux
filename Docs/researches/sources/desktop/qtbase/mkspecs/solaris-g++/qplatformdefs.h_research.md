# Research: sources/desktop/qtbase/mkspecs/solaris-g++/qplatformdefs.h

Source group: `group-013844-472b90ccd4a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/solaris-g++/qmake.conf`

**Purpose**
- Defines the Qt `qmake` mkspec for building Qt/Qt apps on Solaris with GNU C++ (`g++`), setting platform linker behavior and pulling shared GCC/Solaris defaults.

**Important symbols/configuration**
- `MAKEFILE_GENERATOR = UNIX`: emits Unix-style Makefiles.
- `CONFIG += incremental` and `QMAKE_INCREMENTAL_STYLE = sublib`: enables incremental/sub-library oriented build behavior.
- `include(../common/solaris.conf)`, `include(../common/gcc-base.conf)`, `include(../common/g++-base.conf)`: layered inheritance model; this file mostly overrides Solaris/GCC defaults.
- `QMAKE_LIBDIR_X11` and `QMAKE_LIBDIR_OPENGL` set to `/usr/X11/lib`: hardcoded X11/OpenGL library search path.
- Linker flags:
- `QMAKE_LFLAGS_SHLIB = -shared`
- `QMAKE_LFLAGS_PLUGIN = $$QMAKE_LFLAGS_SHLIB`
- `QMAKE_LFLAGS_SONAME = -h$$LITERAL_WHITESPACE` (Solaris soname style)
- `QMAKE_LFLAGS_NOUNDEF = -z defs` (fail on unresolved symbols)
- `QMAKE_LFLAGS_RPATH = -Wl,-R,` (Solaris runtime search path format)
- `QMAKE_LFLAGS_DEBUG = -g`, release flags intentionally empty.
- `load(qt_config)`: loads resolved Qt feature/config map at end.

**Dependencies**
- Depends directly on shared mkspec fragments under `../common/`.
- Assumes Solaris linker semantics (`-h`, `-z defs`, `-R`) and GNU toolchain compatibility.
- Assumes X11/OpenGL libs exist under `/usr/X11/lib`.

**Integration role**
- Acts as the platform toolchain profile consumed by `qmake` during Makefile generation for Solaris GNU builds.
- Supplies Solaris-specific linker/runtime behavior while delegating most compiler defaults to common GCC fragments.

**Risks**
- Hardcoded `/usr/X11/lib` may break on nonstandard Solaris layouts or 64-bit-only lib locations.
- Empty `QMAKE_LFLAGS_RELEASE` may miss optimization/hardening if not supplied upstream.
- `-z defs` can surface third-party plugin unresolved-symbol issues earlier (good for correctness, can break legacy builds).

**Study notes**
- To understand effective flags, read included files first, then treat this file as final override layer.
- Verify how `qt_config` post-processing mutates/extends variables for specific Qt modules.

## `sources/desktop/qtbase/mkspecs/solaris-g++/qplatformdefs.h`

**Purpose**
- Solaris-specific low-level platform definitions for Qt’s POSIX abstraction layer, especially socket API type/function normalization across Solaris/XOPEN variants.

**Important symbols/configuration**
- Defines `_POSIX_PTHREAD_SEMANTICS` before system headers to expose desired POSIX interfaces.
- Includes broad Unix/Solaris headers (`unistd.h`, `pthread.h`, sockets, IPC, shm, etc.) then `../common/posix/qplatformdefs.h`.
- Enables `QT_USE_XOPEN_LFS_EXTENSIONS`.
- Undefines and rebinds:
- `QT_SOCKET_CONNECT -> qt_socket_connect`
- `QT_SOCKET_BIND -> qt_socket_bind`
- Computes `QT_SOCKLEN_T` via feature macros:
- modern XOPEN: `socklen_t`
- older XOPEN UNIX: `size_t`
- fallback: `int`
- Provides inline wrappers for `connect`/`bind` to avoid Solaris macro remapping (`__xnet_*`) conflicts.
- Legacy Solaris compatibility:
- if no `_XOPEN_UNIX`, declares `usleep` and `gethostname` manually and defines `useconds_t`.
- For `_XOPEN_UNIX`, maps `QT_SNPRINTF` and `QT_VSNPRINTF` to `::snprintf`/`::vsnprintf`.

**Dependencies**
- Requires Qt global config via `qglobal.h`.
- Relies on Solaris libc/socket behavior and feature-test-macro-driven header exposure.
- Inherits baseline POSIX Qt definitions from `../common/posix/qplatformdefs.h`.

**Integration role**
- Central compatibility shim used by Qt Core and other modules for consistent syscall/API signatures on Solaris.
- Prevents build/runtime mismatches caused by Solaris-specific namespace/macro remapping in networking APIs.

**Risks**
- Feature-test macro ordering is fragile; moving `_POSIX_PTHREAD_SEMANTICS` or includes can silently change ABI-visible declarations.
- `QT_SOCKLEN_T` fallback to `int` is a compatibility path that could mask type-width issues on unusual configurations.
- Manual legacy declarations (`usleep`, `gethostname`) risk signature drift if headers/toolchains change.

**Study notes**
- Treat this file as ABI hygiene code: small edits can have broad effects.
- When debugging Solaris socket build errors, inspect preprocessor output for `connect/bind` macro state and resolved `QT_SOCKLEN_T`.
- Cross-check with `common/posix/qplatformdefs.h` to separate generic POSIX behavior from Solaris overrides.

