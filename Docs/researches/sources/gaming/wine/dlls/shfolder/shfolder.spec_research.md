# Research: sources/gaming/wine/dlls/shfolder/shfolder.spec

Source group: `group-019469-834702870adf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/shfolder/Makefile.in`

### Purpose
Build metadata for `shfolder.dll` in Wine, defining it as a thin DLL module with version/resource settings.

### Important symbols / configuration
- `MODULE = shfolder.dll`: output DLL name.
- `IMPORTLIB = shfolder`: import library name exposed to linkers.
- `IMPORTS = shell32`: hard dependency on `shell32` exports.
- Version/resource fields:
  - `VER_FILEDESCRIPTION_STR = "Wine Shell Folder Service"`
  - `VER_PRODUCTVERSION = 6,00,2800,1106`
  - `VER_OLESELFREGISTER = 1` (marks self-registration capability in version metadata/resources).

### Dependencies
- Direct runtime/export dependency: `shell32`.
- Implicit dependency on Wine’s DLL build system conventions for `Makefile.in`.

### Integration role
This file configures `shfolder.dll` as a compatibility shim module in Wine’s DLL tree, primarily forwarding shell-folder functionality via `shell32` rather than implementing independent logic.

### Risks
- Version/resource values may affect installer/app compatibility heuristics; mismatches can cause app-specific behavior differences.
- If `shell32` signatures/availability diverge, this module can fail at load/link time.

### Study notes
- Correlate these version values with native Windows `shfolder` expectations.
- Check how Wine uses `VER_OLESELFREGISTER` in resource generation and registration flows.

---

## FILE: `sources/gaming/wine/dlls/shfolder/shfolder.spec`

### Purpose
Defines exported `shfolder.dll` entry points and maps them directly to `shell32` implementations.

### Important symbols / configuration
- Export forwarders:
  - `SHGetFolderPathA(...) -> shell32.SHGetFolderPathA`
  - `SHGetFolderPathW(...) -> shell32.SHGetFolderPathW`
- `@ stdcall` indicates stdcall ABI and export ordinal assignment by spec order.

### Dependencies
- Strong ABI-level dependency on `shell32` providing compatible `SHGetFolderPathA/W` exports.

### Integration role
Acts as a pure forwarding layer so applications loading `shfolder.dll` resolve folder-path APIs through `shell32`, preserving legacy module expectations with minimal duplication.

### Risks
- ABI/signature drift between spec declarations and actual `shell32` exports would break calls.
- Forwarder-only design means behavior is entirely inherited from `shell32`; bugs/quirks there propagate here.

### Study notes
- Verify argument typing in spec matches Wine’s internal calling conventions for these APIs.
- Compare with other Wine forwarder DLL specs to confirm consistency in export style and ordinal handling.

