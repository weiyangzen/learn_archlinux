# Research: sources/desktop/qtbase/mkspecs/unsupported/linux-host-g++/qplatformdefs.h

Source group: `group-013846-cfb62ef9311e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/unsupported/linux-host-g++/qmake.conf`

- **Purpose**
  - Defines an unsupported Qt mkspec for building host-side Qt tools inside Scratchbox using `host-*` GNU toolchain binaries, so tools run natively on host architecture instead of emulator.
  - Explicitly duplicates parts of `common/gcc.conf` and `common/linux.conf` due to a noted `configure`/`setBootstrapVariable` reassignment bug.

- **Important symbols/configuration**
  - Core spec: `MAKEFILE_GENERATOR=UNIX`, `QMAKE_PLATFORM=linux`, `CONFIG+=incremental`, `QMAKE_INCREMENTAL_STYLE=sublib`.
  - Compiler/tool overrides: `QMAKE_CC=host-gcc`, `QMAKE_CXX=host-g++`, linkers and binutils set to `host-*` (`host-ar`, `host-nm`, `host-strip`, etc.).
  - Flags:
    - Compile: warnings (`-Wall -W`), release/debug (`-O2`/`-g`), PIC (`-fPIC`), hidden visibility (`-fvisibility=hidden` + C++ inline hidden).
    - Link: shared objects (`-shared`), soname/rpath support, `--no-undefined`, `-Bsymbolic-functions`, version script/dynamic list options.
    - Threading: `_REENTRANT` and `-lpthread`.
    - PCH setup via `.gch` and `QMAKE_*_PRECOMPILE` / `USE_PRECOMPILE`.
  - Linux/X11/GL libs are declared with standard names (`-lX11`, `-lGL`, `-lEGL`, etc.) but include/lib dirs left empty for external resolution.
  - Ends with `load(qt_config)` for Qt feature/config integration.

- **Dependencies**
  - Includes `../common/unix.conf`.
  - Assumes availability of Scratchbox host-prefixed GNU tools in `PATH`.
  - Relies on Qt qmake feature loading (`qt_config`) and Linux linker semantics.

- **Integration role**
  - Used during Qt bootstrap/build to ensure host tools (like `qmake`) are built for host execution, improving cross-build throughput.
  - Serves as a platform mkspec under `unsupported`, signaling non-mainline/legacy workflow usage.

- **Risks**
  - `unsupported` status implies limited maintenance/validation.
  - Hardcoded `host-*` tool names can fail if environment naming differs.
  - Duplicated config (instead of shared includes) risks drift from canonical `common/gcc.conf` and `common/linux.conf`.
  - Empty include/lib dir vars may cause environment-sensitive resolution issues.

- **Study notes**
  - Compare against current `mkspecs/common/gcc.conf` and `common/linux.conf` to identify divergence.
  - Validate whether the referenced `setBootstrapVariable` bug still exists in the targeted Qt/configure version.
  - Check where this mkspec is selected in build scripts to confirm actual bootstrap path impact.

---

### `sources/desktop/qtbase/mkspecs/unsupported/linux-host-g++/qplatformdefs.h`

- **Purpose**
  - Minimal platform definitions shim for this mkspec, reusing Linux GNU++ platform defs directly.

- **Important symbols/configuration**
  - Single include: `../../linux-g++/qplatformdefs.h`.
  - No local macro/function/type overrides.

- **Dependencies**
  - Depends entirely on `mkspecs/linux-g++/qplatformdefs.h` for platform-level C/C++/POSIX definitions.

- **Integration role**
  - Ensures `linux-host-g++` shares the same low-level platform ABI/headers behavior as standard `linux-g++`, while toolchain behavior is customized in `qmake.conf`.

- **Risks**
  - Any incompatibility specific to Scratchbox host toolchain cannot be addressed here unless this file is extended.
  - Behavior silently tracks upstream `linux-g++` changes, which can introduce indirect regressions.

- **Study notes**
  - If platform issues arise, inspect the referenced `linux-g++/qplatformdefs.h` first; this file itself is only a pass-through.

