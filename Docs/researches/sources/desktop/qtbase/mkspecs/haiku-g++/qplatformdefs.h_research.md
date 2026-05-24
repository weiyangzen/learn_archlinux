# Research: sources/desktop/qtbase/mkspecs/haiku-g++/qplatformdefs.h

Source group: `group-013803-350f64ee0cb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/haiku-g++/qmake.conf`

**Purpose**
- Defines the qmake mkspec for building Qt on Haiku with GCC/G++.
- Provides platform/toolchain defaults and links in common Unix/GCC rules.

**Important symbols / configuration**
- `MAKEFILE_GENERATOR = UNIX`: use Unix-style makefile backend.
- `QMAKE_PLATFORM = haiku`: tags target platform for conditional qmake logic.
- `QMAKE_LIBS_NETWORK = -lnetwork`: explicit Haiku network stack linkage.
- `QMAKE_LIBS_OPENGL` and `QMAKE_LIBS_OPENGL_QT = -lGL`: OpenGL linkage defaults.
- Tool bindings:
  - `QMAKE_AR = ar cqs`
  - `QMAKE_OBJCOPY = objcopy`
  - `QMAKE_NM = nm -P`
  - `QMAKE_RANLIB =` (empty; likely unnecessary with `ar cqs` index behavior)
- Includes:
  - `../common/unix.conf`
  - `../common/gcc-base-unix.conf`
  - `../common/g++-unix.conf`
- `load(qt_config)`: imports Qt feature/config decisions into mkspec evaluation.

**Dependencies**
- Relies on qmake’s common Unix/GCC include fragments for most compiler/linker flags.
- Assumes Haiku system libraries `network` and `GL` are available.

**Integration role**
- Central build-spec entry for Haiku GCC targets; consumed by qmake when selecting this mkspec.
- Bridges generic Qt Unix build logic with Haiku-specific linker/tool details.

**Risks**
- Empty `QMAKE_RANLIB` may be toolchain-sensitive if archive indexing expectations differ.
- Hardcoded `-lGL`/`-lnetwork` assume library naming/packaging stability on Haiku.
- If common included specs change behavior, Haiku spec inherits those changes transitively.

**Study notes**
- Compare with other BSD/Unix mkspecs to isolate true Haiku deltas.
- Trace where `QMAKE_LIBS_OPENGL_QT` is consumed to verify no duplicate/missing GL linkage.
- Confirm whether modern Haiku toolchains still expect `nm -P` output format in Qt probes.

---

### FILE: `sources/desktop/qtbase/mkspecs/haiku-g++/qplatformdefs.h`

**Purpose**
- Establishes platform-level POSIX/type/function mappings for Qt on Haiku.
- Adapts Qt’s internal platform abstraction macros to Haiku/POSIX headers and behavior.

**Important symbols / configuration**
- Includes `qglobal.h` first to align with Qt-wide compile settings.
- Pulls core POSIX/system headers (`unistd.h`, `pthread.h`, sockets, stat, wait, etc.).
- Includes shared POSIX base: `../common/posix/qplatformdefs.h`.
- Macro overrides:
  - `QT_SOCKLEN_T = socklen_t`
  - `QT_SNPRINTF = ::snprintf`
  - `QT_VSNPRINTF = ::vsnprintf`
  - `QT_OPEN_LARGEFILE` undefined then set to `0` (large-file open flag disabled/not needed)

**Dependencies**
- Depends on system libc/POSIX header contracts on Haiku.
- Depends on shared Qt POSIX platform defs for baseline macro set.

**Integration role**
- Used during QtCore/QtNetwork and other modules compilation to normalize platform APIs.
- Provides compile-time contracts for file, socket, and process-related Qt internals.

**Risks**
- Forcing `QT_OPEN_LARGEFILE = 0` may affect behavior if large-file handling expectations change.
- Namespace-qualified `::snprintf`/`::vsnprintf` assumes standard declarations are present and compatible.
- Header ordering can impact feature-test macro exposure; subtle ABI/API availability issues possible.

**Study notes**
- Validate how `QT_OPEN_LARGEFILE` interacts with Qt file engine codepaths on Haiku.
- Check whether Haiku’s current headers require additional feature macros before inclusion.
- Review call sites using `QT_SOCKLEN_T` for any signedness/size assumptions.

