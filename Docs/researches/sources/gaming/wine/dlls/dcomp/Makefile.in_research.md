# Research: sources/gaming/wine/dlls/dcomp/Makefile.in

Source group: `group-018720-cedab6e8dab0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dcomp/Makefile.in`

**Purpose**
- Defines how Wine builds `dcomp.dll` in this directory.

**Important symbols / configuration**
- `MODULE = dcomp.dll`: target DLL name.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: hints loader behavior to prefer native implementation when available.
- `VER_PRODUCTVERSION = 10,0,14393,0`: exported product version metadata (Windows 10-era build number).
- `SOURCES = device.c`: only one compiled source file right now.

**Dependencies**
- Wine build system conventions (`Makefile.in` variables interpreted by Wine’s make infrastructure).

**Integration role**
- Build glue for the `dcomp` DLL; currently packages a minimal skeleton implementation from `device.c`.

**Risks**
- Single-source minimal build indicates very incomplete functionality.
- `--prefer-native` can shift behavior depending on host/native DLL availability, potentially masking builtin gaps during testing.

**Study notes**
- Confirm how `prefer-native` is resolved in your Wine prefix/module load order when reproducing issues.
- Version metadata may matter for apps checking DLL/product versions.

---

## `sources/gaming/wine/dlls/dcomp/dcomp.spec`

**Purpose**
- Declares exported entry points and calling conventions for `dcomp.dll`.

**Important symbols / configuration**
- Ordinal stubs: `1017`, `1019`, `1028`, `1031`, `1033`, `1038`, `1039`, `1040`, `1041`, `1042`.
- Named stubs include effect serialization/deserialization helpers, mouse/DWM helpers, COM activation/class factory exports.
- Implemented (non-stub) stdcall exports:
  - `DCompositionCreateDevice(ptr ptr ptr)`
  - `DCompositionCreateDevice2(ptr ptr ptr)`
  - `DCompositionCreateDevice3(ptr ptr ptr)`
- Private export:
  - `DllCanUnloadNow()` marked `-private` (not public API surface).

**Dependencies**
- Wine spec-file export mechanism.
- COM-style signatures (`IUnknown`, `REFIID`, out-interface pointers) reflected in function prototypes.

**Integration role**
- Establishes ABI compatibility surface expected by Windows apps even when functionality is not implemented.
- Connects loader-visible exports to implementations in `device.c` (for the three create-device functions).

**Risks**
- Heavy reliance on `stub` means many calls will fail at runtime.
- Presence of exports without implementation can allow startup to proceed but fail later in rendering/composition paths.
- Ordinal exports being stubs may break software using ordinal-based linking.

**Study notes**
- Map which app/game codepaths touch each stub to prioritize implementation work.
- Verify whether fallback behavior exists when `DCompositionCreateDevice*` returns failure.

---

## `sources/gaming/wine/dlls/dcomp/device.c`

**Purpose**
- Provides current implementations of the three device creation entry points for DirectComposition; currently placeholder-only.

**Important symbols / configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(dcomp)`: enables categorized debug logging under `dcomp`.
- Exported functions:
  - `HRESULT WINAPI DCompositionCreateDevice(IDXGIDevice *dxgi_device, REFIID iid, void **device)`
  - `HRESULT WINAPI DCompositionCreateDevice2(IUnknown *rendering_device, REFIID iid, void **device)`
  - `HRESULT WINAPI DCompositionCreateDevice3(IUnknown *rendering_device, REFIID iid, void **device)`
- Each function logs via `FIXME(...)` and returns `E_NOTIMPL`.

**Dependencies**
- Windows/Wine headers: `windef.h`, `winbase.h`, `objidl.h`, `dxgi.h`.
- Wine debug helpers: `wine/debug.h`, `debugstr_guid`.
- COM and DXGI type system (`IUnknown`, `IDXGIDevice`, `REFIID`, `HRESULT`).

**Integration role**
- Runtime endpoint for three key exports declared in `dcomp.spec`.
- Currently acts as a diagnostic stub layer, not a functional composition device provider.

**Risks**
- Guaranteed functional failure for any caller requiring DirectComposition device creation.
- Potential repeated `FIXME` log spam under workloads probing capability.
- No parameter validation/output initialization beyond logging; callers relying on side effects will not get them.

**Study notes**
- First implementation milestone is likely COM object scaffolding for requested interface IDs with proper `QueryInterface` behavior.
- Compare expected Windows behavior for null/invalid parameters to avoid subtle compatibility regressions.
- Investigate common consumers (`DWM`-adjacent, modern UI/game overlays) to target minimum viable interface set.

