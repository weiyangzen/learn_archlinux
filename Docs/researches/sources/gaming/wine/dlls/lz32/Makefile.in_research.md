# Research: sources/gaming/wine/dlls/lz32/Makefile.in

Source group: `group-018986-45fa53c153aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/lz32/Makefile.in`

- **Purpose**: Build definition for Wine’s `lz32.dll` module, declaring it as a thin DLL wrapper with a corresponding import library (`lz32`).
- **Important symbols/configuration**:
  - `MODULE = lz32.dll`: target DLL name.
  - `IMPORTLIB = lz32`: generates import library for link-time symbol resolution.
  - `EXTRADLLFLAGS = -Wb,--data-only`: marks this DLL as data-only in Wine build tooling, consistent with a forwarder-style DLL.
  - `VER_PRODUCTVERSION = 5,1,2600,2180`: Windows-version metadata embedded into the module.
  - `SOURCES = lz32.spec`: only source input is the spec file (no C implementation here).
- **Dependencies**:
  - Wine build system handling `Makefile.in` variables and `.spec` processing.
  - No direct code dependencies listed beyond generated forwarders from `lz32.spec`.
- **Integration role**:
  - Supplies a compatibility DLL artifact expected by applications importing legacy LZ APIs, while implementation is delegated elsewhere (via spec forwarding).
- **Risks / caveats**:
  - Version/resource metadata may affect installer/app compatibility checks.
  - `--data-only`/forwarder assumptions could break if future exports require custom code.
- **Study notes**:
  - If behavior issues appear, inspect generated export table and forwarding behavior rather than searching for local C logic (none is declared here).

### FILE: `sources/gaming/wine/dlls/lz32/lz32.spec`

- **Purpose**: Export definition for `lz32.dll`; all listed APIs are forwarded to `kernel32` equivalents.
- **Important symbols/configuration**:
  - Exports include `CopyLZFile`, `GetExpandedNameA/W`, `LZClose`, `LZCopy`, `LZDone`, `LZInit`, `LZOpenFileA/W`, `LZRead`, `LZSeek`, `LZStart`.
  - Calling convention is `stdcall`.
  - ANSI/Unicode split is explicit (`A`/`W` variants).
  - Argument signatures are declared in Wine spec syntax (`str`, `wstr`, `ptr`, `long`).
- **Dependencies**:
  - Hard dependency on `kernel32` providing each forwarded symbol.
  - ABI compatibility depends on correct spec signatures matching consumer expectations.
- **Integration role**:
  - Acts as an ABI shim so programs linking to `lz32.dll` are transparently serviced by `kernel32` implementations.
- **Risks / caveats**:
  - Signature mismatches in spec can cause stack/call corruption in `stdcall` paths.
  - Forwarding ties behavior to `kernel32`; any divergence from native Windows edge semantics lives there, not in `lz32`.
- **Study notes**:
  - Debugging LZ API runtime behavior should focus on `kernel32` implementations and loader/export forwarding resolution.
  - Verify ordinal/name export expectations if dealing with legacy binaries sensitive to exact export layout.

