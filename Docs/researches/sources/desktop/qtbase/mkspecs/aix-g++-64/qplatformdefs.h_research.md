# Research: sources/desktop/qtbase/mkspecs/aix-g++-64/qplatformdefs.h

Source group: `group-013731-f9644b882d3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/aix-g++-64/qmake.conf`

**Purpose**
- Defines the Qt `qmake` mkspec for building on AIX with GNU toolchain in 64-bit mode.

**Important symbols/configuration**
- Platform/toolchain identity:
  - `MAKEFILE_GENERATOR = UNIX`
  - `QMAKE_PLATFORM = aix`
  - `QMAKE_COMPILER = gcc`
- Inheritance:
  - `include(../common/unix.conf)` pulls shared Unix defaults.
  - `load(qt_config)` imports Qt-wide config feature logic.
- 64-bit ABI enforcement:
  - Compile/link/archive flags consistently use 64-bit AIX mode:
    - `QMAKE_CFLAGS = -maix64`
    - `QMAKE_LFLAGS = -maix64`
    - `QMAKE_AR = ar -X64 cq`
    - `QMAKE_RANLIB = ranlib -X64`
- Language tool setup:
  - C/C++: `gcc` / `g++`
  - Lex/Yacc: `flex`, `yacc`, with `QMAKE_YACCFLAGS = -d`
- Build-mode and warnings:
  - Release: `-O2`, Debug: `-g`
  - Warnings on/off via `-Wall -W` and `-w`
- Shared library and plugin linkage:
  - `QMAKE_LFLAGS_SHLIB = -shared`
  - `QMAKE_LFLAGS_PLUGIN` follows shared-lib flags
  - `QMAKE_AIX_SHLIB = 1` (AIX-specific shared-lib behavior toggle)
- Threading and system libs:
  - Compile thread macro: `-D_THREAD_SAFE`
  - Thread link hints/libs: `-L/usr/lib/threads`, `-lpthreads`
  - X11/OpenGL include/lib dirs hardcoded to `/usr/X11R6/...`
  - Dynamic loader lib: `-ldl`

**Dependencies**
- Internal: `../common/unix.conf`, `qt_config` feature loader.
- External runtime/build deps: GNU tools (`gcc/g++`, `ar`, `ranlib`, `nm`, `objcopy`, `flex`, `yacc`) plus AIX/X11/OpenGL/thread libraries.

**Integration role**
- Acts as the canonical build-parameter source for this specific Qt host/target tuple (`aix-g++-64`), influencing generated Makefiles, compiler/linker invocations, and ABI compatibility.

**Risks**
- Hardcoded X11/OpenGL paths (`/usr/X11R6`) may be invalid on newer or custom AIX installations.
- Mixed threading linkage assumptions (`-lpthreads` + `-L/usr/lib/threads`) can fail if system layout/toolchain differs.
- Using GNU `-shared` semantics on AIX can be sensitive to linker/toolchain variations.
- Any mismatch in 64-bit flags across compile/link/archive stages would break binary compatibility (this file appears consistent, which mitigates that risk).

**Study notes**
- Compare with sibling mkspecs (e.g., non-64-bit AIX or non-GNU AIX specs) to identify what is ABI-specific vs common.
- Track how `QMAKE_AIX_SHLIB` is consumed in qmake feature files for AIX shared library behavior.

---

### `sources/desktop/qtbase/mkspecs/aix-g++-64/qplatformdefs.h`

**Purpose**
- Minimal platform-definitions shim for this mkspec; delegates to shared AIX platform definitions.

**Important symbols/configuration**
- Include guard: `QPLATFORMDEFS_H`
- Single dependency include:
  - `#include "../common/aix/qplatformdefs.h"`

**Dependencies**
- Directly depends on `mkspecs/common/aix/qplatformdefs.h` for actual platform macro/type/file-API definitions.

**Integration role**
- Keeps the `aix-g++-64` spec aligned with common AIX platform behavior without duplicating definitions.
- Serves as the per-mkspec entry point expected by Qt build logic while centralizing implementation elsewhere.

**Risks**
- Any behavioral difference needed for `g++` or 64-bit AIX cannot be expressed here unless this wrapper is extended.
- Relative include path correctness is critical to mkspec directory layout stability.

**Study notes**
- Real platform behavior is in the common AIX header; this file is mostly an indirection layer.

