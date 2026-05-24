# Research: sources/desktop/qtbase/mkspecs/common/wasm/qplatformdefs.h

Source group: `group-013746-5e738489d8c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/common/wasm/qplatformdefs.h`
- **Purpose**: Defines Qt’s platform abstraction macros for the WASM mkspec, mapping Qt-internal file/socket/process APIs onto POSIX-style C/libc symbols.
- **Important symbols/config**:
  - Large-file switch on `QT_LARGEFILE_SUPPORT` remaps to `*64` APIs/types (`stat64`, `open64`, `off64_t`, `mmap64`, etc.).
  - Core operation macros: `QT_OPEN`, `QT_READ`, `QT_WRITE`, `QT_CLOSE`, `QT_STAT*`, `QT_DIR`/`QT_READDIR`, `QT_SOCKET_*`.
  - Signal/socket typedef macros: `QT_SIGNAL_*`, `QT_SOCKLEN_T`.
  - Optional IPv6 interface include guarded by `QT_NO_IPV6IFNAME`.
- **Dependencies**: Heavy reliance on POSIX headers (`unistd.h`, `dirent.h`, `sys/socket.h`, `sys/stat.h`, etc.) plus Qt global config via `qglobal.h`.
- **Integration role**: This is a low-level compatibility layer used by Qt sources to compile against WASM toolchain libc without scattering platform `#ifdef`s across Qt modules.
- **Risks / sharp edges**:
  - `_GNU_SOURCE` is defined **after** many system includes; feature-test macro timing may be ineffective on some libc setups.
  - `QT_SOCKET_CONNECT` / `QT_SOCKET_BIND` are defined twice (harmless but noisy/maintenance smell).
  - `O_LARGEFILE` and `*64` APIs are assumed when large-file support is on; portability depends on Emscripten/musl behavior.
- **Study notes**:
  - Trace where Qt checks `QT_LARGEFILE_SUPPORT` and `QT_USE_XOPEN_LFS_EXTENSIONS` to understand when `dirent64/readdir64` path is active.
  - Compare with non-WASM `qplatformdefs.h` variants to spot WASM-specific concessions.

### `sources/desktop/qtbase/mkspecs/common/wasm/wasm.conf`
- **Purpose**: qmake spec for building Qt with Emscripten (WASM target), including compiler, linker, and feature toggles.
- **Important symbols/config**:
  - Platform identity: `QMAKE_PLATFORM = wasm unix`, generator `UNIX`.
  - Toolchain: `QMAKE_CC=emcc`, `QMAKE_CXX=em++`, archiver `emar cqs`.
  - Common linker flags enforce WASM + web/runtime features: `-s WASM=1`, `MAX_WEBGL_VERSION=2`, `ERROR_ON_UNDEFINED_SYMBOLS=1`, `--bind`, `FETCH=1`, `MODULARIZE=1`, `WASM_BIGINT=1`, `STACK_SIZE=5MB`.
  - Asyncify control via `QT_EMSCRIPTEN_ASYNCIFY`:
    - `1`: defines `QT_HAVE_EMSCRIPTEN_ASYNCIFY`, adds `-s ASYNCIFY`, forces `-Os` even in debug link flags.
    - `2`: defines same macro, uses `-s JSPI`.
    - Validation rejects values outside `0/1/2`.
  - Build mode flags: debug `-g2` + `--profiling-funcs`; release `-O2`.
- **Dependencies**:
  - Includes `../gcc-base.conf`, `../clang.conf`.
  - Loads qmake features/modules: `device_config`, `emcc_ver`, `qt_config`.
  - Host-OS conditional for Windows response-file handling in archiving.
- **Integration role**: Central WASM mkspec consumed during Qt configure/qmake generation; drives emitted makefiles and final Emscripten link behavior.
- **Risks / sharp edges**:
  - `ERROR_ON_UNDEFINED_SYMBOLS=1` is strict; useful for correctness but can break builds on subtle symbol/export mismatches.
  - Asyncify mode can affect code size/perf and debugging semantics; mixed expectations between `ASYNCIFY` and `JSPI` paths can cause runtime surprises.
  - Fixed `STACK_SIZE=5MB` may be insufficient/excessive depending on app profile.
- **Study notes**:
  - Inspect `emcc_ver` feature to see version-gated flag changes.
  - Verify how downstream Qt modules append/override `QMAKE_LFLAGS*` to avoid duplicated or conflicting Emscripten options.

