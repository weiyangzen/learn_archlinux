# Research: sources/gaming/wine/dlls/sppc/Makefile.in

Source group: `group-019483-7226fd807e20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/sppc/Makefile.in`

**Purpose**
Build definition for Wine’s `sppc.dll` module (Software Licensing API surface).

**Important symbols / configuration**
- `EXTRADEFS = -D_SLC_`: enables `_SLC_` compile-time macro, likely matching licensing-related header expectations.
- `MODULE = sppc.dll`: names produced DLL.
- `EXTRADLLFLAGS = -Wb,--prefer-native`: prefers native Windows DLL over Wine builtin when both are available.
- `SOURCES = sppc.c`: single implementation unit.

**Dependencies**
- Wine build system (`Makefile.in` conventions, Wine build flags).
- `sppc.c` as the only compiled source.

**Integration role**
- Declares `sppc` as a compatibility DLL within Wine’s DLL tree.
- `--prefer-native` indicates this module is expected to be incomplete and should defer to native behavior where possible.

**Risks**
- Native preference can mask missing builtin behavior during testing.
- Single-source module with many API stubs suggests broad functional gaps.

**Study notes**
- Cross-check with `sppc.spec` to see declared export surface vs actually implemented functions.
- `_SLC_` usage should be traced in included headers (`slpublic.h`) for ABI/struct gating.

---

## FILE: `sources/gaming/wine/dlls/sppc/sppc.c`

**Purpose**
Minimal/stub implementation of selected SPPC (Software Protection Platform Client) entry points.

**Important symbols / behavior**
- `WINE_DEFAULT_DEBUG_CHANNEL(slc)`: all logs routed through `slc` debug channel.
- Implemented exports:
  - `SLGetLicensingStatusInformation(...)`: stub; logs `FIXME`; returns `SL_E_RIGHT_NOT_CONSUMED`.
  - `SLOpen(HSLC *handle)`: validates pointer, returns `E_INVALIDARG` if null; otherwise sets fake handle `0xdeadbeef` and returns `S_OK`.
  - `SLClose(HSLC handle)`: stub; always `S_OK`.
  - `SLPersistApplicationPolicies(const SLID *app, const SLID *product, DWORD flags)`: checks `app` only; returns `E_INVALIDARG` when null; else `S_OK`.
- Uses Wine debug helpers: `debugstr_w`, `wine_dbgstr_guid`.

**Dependencies**
- Windows/Wine core headers: `windef.h`, `winbase.h`, `winternl.h`, `ntstatus.h`.
- Licensing headers: `slpublic.h`, `slerror.h` (types like `HSLC`, `SLID`, licensing error constants).
- Wine debug infrastructure (`wine/debug.h`).

**Integration role**
- Provides ABI-compatible exported functions so apps can load/link against `sppc.dll`.
- Currently functions as compatibility scaffolding rather than real licensing logic.

**Risks**
- Fake handle (`0xdeadbeef`) and unconditional success paths can cause misleading app state.
- Stub return `SL_E_RIGHT_NOT_CONSUMED` may trigger license-failure code paths in software relying on genuine licensing status.
- Incomplete argument validation (`product`, other outputs not validated) may diverge from native semantics.

**Study notes**
- Verify expected native return contracts for each API before extending behavior.
- Map each `FIXME` call to concrete app breakages to prioritize implementation.
- Confirm memory ownership expectations for `SL_LICENSING_STATUS **status` in future implementation.

---

## FILE: `sources/gaming/wine/dlls/sppc/sppc.spec`

**Purpose**
Export table/spec file defining callable `sppc.dll` API surface and calling conventions for Wine loader.

**Important symbols / configuration**
- Majority of exports marked `@ stub ...` (unimplemented placeholders).
- Implemented bindings with stdcall signatures:
  - `SLClose(ptr)`
  - `SLGetLicensingStatusInformation(ptr ptr ptr wstr ptr ptr)`
  - `SLOpen(ptr)`
  - `SLPersistApplicationPolicies(ptr ptr long)`

**Dependencies**
- Must match function implementations in `sppc.c` (name + signature).
- Wine spec/loader toolchain that generates export thunks from `.spec`.

**Integration role**
- Defines ABI contract exposed to Windows applications.
- Allows partial functionality while preserving broad symbol availability.

**Risks**
- Large stubbed surface means many runtime `stub` failures if applications call beyond the 4 implemented exports.
- Signature mismatches between `.spec` and C prototypes would be high-risk ABI bugs (current listed ones appear aligned with `sppc.c`).

**Study notes**
- Build an implementation matrix from `.spec` vs source to track coverage.
- Prioritize non-stub exports by observed app call frequency (trace logs) rather than breadth-first filling stubs.

