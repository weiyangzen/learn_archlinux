# Research: sources/gaming/wine/dlls/msvcirt/msvcirt.spec

Source group: `group-019131-5d4faffb6b01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msvcirt/Makefile.in`
- **Purpose:** Build recipe for Wine’s `msvcirt.dll` (legacy MSVC iostream runtime compatibility DLL).
- **Important configuration:**  
  - `MODULE = msvcirt.dll`  
  - `EXTRADEFS = -D_MSVCIRT` enables module-specific compile paths.  
  - `PARENTSRC = ../msvcp90` indicates shared/source-parent relationship with `msvcp90` tree.  
  - `IMPORTS = msvcrt` links against CRT services from `msvcrt.dll`.
  - `SOURCES = exception.c, msvcirt.c`.
- **Dependencies:** Build-time Wine make system + runtime dependency on `msvcrt`.
- **Integration role:** Wires this DLL into Wine’s C++ runtime compatibility layer for apps expecting old `msvcirt` ABI.
- **Risks:** Tight coupling to `msvcrt` and parent source layout; symbol/ABI drift can break binary compatibility.
- **Study notes:** Start here to confirm compilation unit boundaries (`exception.c` vs `msvcirt.c`) before tracing exports.

### `sources/gaming/wine/dlls/msvcirt/msvcirt.c`
- **Purpose:** Core implementation of old MSVC iostream/runtime ABI in Wine, including stream classes, RTTI/vtables, standard streams, and DLL lifecycle init/teardown.
- **Important symbols/configuration:**  
  - Global constants matching ABI symbols: `filebuf_sh_*`, `ios_*field`, `ios_maxbit`, `ios_statebuf`, etc.  
  - Class-like structs: `streambuf`, `filebuf`, `strstreambuf`, `stdiobuf`, `ios`, `ostream`, `istream`, `iostream`.  
  - Exported globals: `cin`, `cout`, `cerr`, `MSVCP_clog`.  
  - Vtables/RTTI blocks via Wine C++ ABI macros (`__ASM_VTABLE`, `DEFINE_RTTI_DATA`, `INIT_RTTI`).  
  - DLL entry path: `DllMain` -> `init_cxx_funcs` + `init_exception` + `init_io`; detach calls `free_io`.
- **Dependencies:**  
  - CRT/file APIs: `_sopen`, `_read`, `_write`, `_lseek`, `_setmode`, `fread/fwrite/fseek`, `strtol/strtoul/strtod`, `sprintf`.  
  - Wine/Win32 primitives: `CRITICAL_SECTION`, `GetProcAddress`, `GetModuleHandleA`, debug channel macros.  
  - `exception.c` integration through `init_exception`.
- **Integration role:** Provides symbol-accurate legacy iostream behavior expected by Windows binaries; `msvcirt.spec` maps mangled names to these implementations across architectures/calling conventions.
- **Risks:**  
  - `ios_statebuf` fixed size (`STATEBUF_SIZE=8`) with direct index access in `ios_iword/ios_pword`; no bounds checks.  
  - `streamoff/streampos` are `LONG`-based, implying 32-bit offset semantics and potential large-file limitations.  
  - Base `streambuf` `underflow/overflow` are intentionally unimplemented (return `EOF`), so correctness depends on derived overrides.  
  - Complex manual ownership (`delbuf`, `dynamic`, `freeze`) and lock-state counters (`do_lock`) are easy to misuse/regress.  
  - Formatting/parsing paths use fixed-size local buffers and legacy behavior quirks.
- **Study notes:**  
  - Read by layer: `streambuf` primitives -> `filebuf/stdiobuf/strstreambuf` backends -> `ios` state/flags -> `ostream`/`istream` operators -> `fstream`/`strstream` wrappers.  
  - Track “virtual base” offset helpers (`*_vbtable`, `*_get_ios`) to understand object layout compatibility.  
  - Validate behavior against Windows edge cases around text-mode sync/newline translation and numeric parsing.

### `sources/gaming/wine/dlls/msvcirt/msvcirt.h`
- **Purpose:** Shared internal header for msvcirt runtime types, flags, and cross-file declarations.
- **Important symbols/configuration:**  
  - Type aliases: `streamoff`, `streampos`, `filedesc`, allocator callback typedefs.  
  - Enums mirroring legacy ABI: `ios_io_state`, `ios_open_mode`, `ios_seek_dir`, `ios_flags`.  
  - Declares CRT allocation wrappers: `operator_new`, `operator_delete`.  
  - Declares `init_exception(void*)` hook from `exception.c`.
- **Dependencies:** `stdlib.h`, `windef.h`, Wine `cxx.h` helper macros/types.
- **Integration role:** Defines ABI contracts used by `msvcirt.c` and export mappings in `.spec`.
- **Risks:** ABI-sensitive constants/types must stay exact; changing bit values or sizes breaks binary expectations.
- **Study notes:** Keep this header open while reading `.spec` and `msvcirt.c`; enum bit masks explain most flag logic.

### `sources/gaming/wine/dlls/msvcirt/msvcirt.spec`
- **Purpose:** Wine export definition file exposing the decorated MSVC symbols and mapping them to C implementations.
- **Important symbols/configuration:**  
  - Extensive per-arch export entries (`arm`, `i386`, `win64`) with calling convention differences (`thiscall` on i386 vs `cdecl` wrappers elsewhere).  
  - Exports constructors/destructors/operators/manipulators for iostream class family and related globals/vtables/vbtables.  
  - Exposes global ABI data symbols (`cin/cout/cerr/clog`, `ios_*`, `filebuf_*`, vbtable/vtable symbols).  
  - Includes `_mtlock`, `_mtunlock`, and `__dummy_export`.
- **Dependencies:** Must stay aligned with function names/signatures in `msvcirt.c` and `exception.c`; also tied to Wine loader/export machinery.
- **Integration role:** This is the ABI surface consumed by Windows binaries; correctness here is as critical as implementation correctness.
- **Risks:**  
  - Any mismatch in mangled name, calling convention, or parameter signature causes hard runtime breakage.  
  - Very large manual map increases maintenance error probability, especially across architectures.
- **Study notes:** Use this as the authoritative “what is public” list; cross-check unresolved runtime issues by starting from failing mangled symbol here and tracing to implementation.

