# Research: sources/gaming/wine/dlls/dplay/Makefile.in

Source group: `group-018772-0b764332c15b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dplay/Makefile.in`

### Purpose
Build definition for `dplay.dll` in Wine’s DirectPlay area, with metadata/version fields used for the produced module.

### Important symbols / configuration
- `MODULE = dplay.dll`: names the output DLL.
- `IMPORTS = dplayx`: links/imports from `dplayx` rather than implementing logic locally.
- `VER_FILEDESCRIPTION_STR = "Wine DirectPlay"`: file description resource string.
- `VER_PRODUCTVERSION = 5,3,0,900`: embedded product version tuple.
- `VER_OLESELFREGISTER = 1`: marks module as self-registering for OLE/COM-style registration behavior.

### Dependencies
- Hard dependency on `dplayx` for runtime entrypoints/implementation forwarding.

### Integration role
- Acts as a compatibility/packaging shim DLL in the build system so legacy `dplay.dll` exists and can defer behavior to `dplayx`.

### Risks
- Version/resource metadata drift from actual implementation in `dplayx`.
- If `dplayx` exports or calling conventions change, this thin module can break compatibility.

### Study notes
- Verify how `VER_OLESELFREGISTER` is consumed in Wine’s build/install tooling.
- Cross-check `dplayx` export coverage against `dplay.spec` forwards.

---

## `sources/gaming/wine/dlls/dplay/dplay.spec`

### Purpose
Defines exported API surface for `dplay.dll`, explicitly forwarding to `dplayx.dll` (legacy first DirectPlay DLL replaced by `dplayx`).

### Important symbols / configuration
- Comment: `# First DirectPlay dll. Replaced by dplayx.dll.`
- Export forwards:
  - `DirectPlayCreate(ptr ptr ptr)` -> `dplayx.DirectPlayCreate`
  - `DirectPlayEnumerate(ptr ptr)` -> `dplayx.DirectPlayEnumerate`
- `@ stdcall ...` indicates stdcall ABI and ordinal-managed spec export style in Wine.

### Dependencies
- Direct runtime dependency on `dplayx` exports with matching names and signatures.

### Integration role
- Compatibility forwarding layer preserving old `dplay` entrypoints while centralizing implementation in `dplayx`.

### Risks
- ABI/signature mismatch risk if `dplayx` definitions diverge.
- Limited export set may be intentional, but missing expected legacy exports could affect old titles.

### Study notes
- Compare this spec with native Windows `dplay.dll` export expectations for completeness.
- Inspect `dplayx` implementation paths for both forwarded functions to understand real behavior.

