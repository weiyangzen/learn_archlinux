# Research: sources/gaming/wine/dlls/odbcbcp/odbcbcp.spec

Source group: `group-019277-adb573135078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/odbcbcp/Makefile.in`

### Purpose
Build definition for Wine’s `odbcbcp.dll` module in the `dlls/odbcbcp` subtree.

### Important symbols / configuration
- `MODULE = odbcbcp.dll`
  - Declares the output DLL name for Wine’s build system.
- `EXTRADLLFLAGS = -Wb,--prefer-native`
  - Instructs Wine loader/build metadata to prefer a native (Windows-provided) DLL over Wine’s builtin implementation when available.

### Dependencies
- Implicit dependency on Wine’s DLL build infrastructure (`Makefile.in` conventions and `-Wb` linker metadata handling).
- No explicit source/object lists shown in this snippet; likely minimal/builtin-stub module.

### Integration role
- Registers `odbcbcp.dll` as a loadable Wine module.
- `--prefer-native` strongly suggests this DLL is a compatibility placeholder intended to defer real behavior to native Microsoft components when users install them.

### Risks
- If no native DLL is present, behavior depends on builtin implementation quality (likely limited here).
- Preference for native can cause environment-dependent behavior differences across installations.

### Study notes
- This file is intentionally sparse; to understand runtime behavior, pair with `odbcbcp.spec` and Wine loader policy docs.
- Check whether this module is included in default build targets or only loaded on-demand.


## `sources/gaming/wine/dlls/odbcbcp/odbcbcp.spec`

### Purpose
Export specification for `odbcbcp.dll`; defines exported entry points and calling conventions/status.

### Important symbols / configuration
- All listed exports are marked `@ stub`, including:
  - BCP APIs: `bcp_*` (`bcp_initA/W`, `bcp_bind`, `bcp_exec`, etc.)
  - SQL enumeration/catalog helpers: `SQLInitEnumServers`, `SQLGetNextEnumeration`, `SQLCloseEnumServers`, `SQLLinked*`
  - Type/other functions: `dbprtypeA/W`, `LibMain`
- `A/W` pairs indicate ANSI/Unicode variants expected by Windows callers.

### Dependencies
- Tied to Wine’s `.spec` export mechanism (ordinal-based lines with `@`).
- Consumer-side dependency: apps linking against `odbcbcp.dll` symbols can resolve imports, but functionality is unimplemented in stubs.

### Integration role
- Provides binary interface surface so applications can load/resolve symbols without immediate link failure.
- Works with `--prefer-native` policy: builtin stubs serve as fallback while encouraging native DLL override for actual behavior.

### Risks
- Runtime failures are likely when applications call these stubs (typically `STATUS_NOT_IMPLEMENTED`-style outcomes).
- Presence of `LibMain` as stub may indicate very limited module lifecycle handling in builtin form.
- Apps relying on bulk copy program (BCP) flows may appear to start correctly but fail on first functional call, making diagnosis non-obvious.

### Study notes
- Key takeaway: this module is an API shell, not an implementation.
- Next investigative step: locate corresponding generated stub C output or runtime traces to see exact failure codes/messages.
- Useful for compatibility mapping: enumerate which app paths touch `bcp_*` to estimate impact of missing implementation.

