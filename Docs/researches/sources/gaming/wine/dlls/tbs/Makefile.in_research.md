# Research: sources/gaming/wine/dlls/tbs/Makefile.in

Source group: `group-019505-1040dd8e3716`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/tbs/Makefile.in`

**Purpose**
- Declares Wine build metadata for the `tbs` DLL module (`tbs.dll`).
- Defines a minimal source set: only `tbs.c`.

**Important symbols/configuration**
- `MODULE = tbs.dll`: module identity in Wine’s DLL build system.
- `SOURCES = tbs.c`: single compilation unit, implying very limited implementation surface.

**Dependencies**
- Build-time dependency on Wine’s make/build infrastructure conventions for DLL modules.
- No extra source files listed, so no internal multi-file linkage here.

**Integration role**
- Entry point for wiring the TPM Base Services DLL into Wine’s build graph.
- Confirms this DLL is currently intended as a thin/stubbed module.

**Risks**
- Single-source module with stub behavior likely provides API presence without functional TPM behavior.
- Future expansion may require updating this file to include additional implementation units.

**Study notes**
- Track changes here to detect when the module transitions from stubs to fuller implementation (new files added).

---

## FILE: `sources/gaming/wine/dlls/tbs/tbs.c`

**Purpose**
- Implements exported TPM Base Services functions for Wine, currently as stubs.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(tbs)`: enables categorized debug logging under `tbs`.
- Implemented functions:
  - `Tbsi_Context_Create(const TBS_CONTEXT_PARAMS *params, TBS_HCONTEXT *out)` → returns `TBS_E_TPM_NOT_FOUND`.
  - `Tbsi_GetDeviceInfo(UINT32 size, void *info)` → returns `TBS_E_TPM_NOT_FOUND`.
  - `GetDeviceIDString(WCHAR *out, UINT32 size, UINT32 *used, BOOL *tpm)` → returns `E_NOTIMPL`.
- All three log `FIXME(... stub)` messages, signaling intentionally incomplete behavior.

**Dependencies**
- `windef.h`: Windows base types/macros.
- `tbs.h`: TPM Base Services API types/constants (e.g., `TBS_RESULT`, `TBS_E_TPM_NOT_FOUND`).
- `wine/debug.h`: Wine debug logging macros (`FIXME`, channel setup).

**Integration role**
- Provides concrete definitions for a subset of `tbs.spec` exports so programs can link/load.
- Establishes predictable failure semantics for unsupported TPM operations in current Wine state.

**Risks**
- Apps requiring real TPM interaction will fail or degrade due to hardcoded “TPM not found” / “not implemented”.
- Return-code differences (`TBS_E_TPM_NOT_FOUND` vs `E_NOTIMPL`) may affect app fallback paths inconsistently.
- Output parameters are not populated in stubs, so callers must tolerate untouched outputs.

**Study notes**
- Useful baseline for compatibility mapping: identify which callers only check DLL presence vs require functional TPM stack.
- Follow-up research should compare native Windows behavior for edge cases (buffer sizing, `used`, `tpm` semantics) before implementing.

---

## FILE: `sources/gaming/wine/dlls/tbs/tbs.spec`

**Purpose**
- Defines the export table and calling conventions for `tbs.dll`.

**Important symbols/configuration**
- Implemented exports in this snapshot:
  - `GetDeviceIDString` as `@ stdcall GetDeviceIDString(ptr long ptr ptr)`
  - `Tbsi_Context_Create` as `@ stdcall Tbsi_Context_Create(ptr ptr)`
  - `Tbsi_GetDeviceInfo` as `@ stdcall Tbsi_GetDeviceInfo(long ptr)`
- Remaining listed APIs are `stub` entries, including context submit/close and log/attestation helpers.

**Dependencies**
- Depends on matching C implementations for non-stub entries (`tbs.c` currently provides those three).
- Relies on Wine spec tooling for generating export glue and ABI-compatible entry points.

**Integration role**
- ABI contract layer between Windows applications and Wine’s `tbs` implementation.
- Makes many TPM-related symbols discoverable even when functionality is stubbed.

**Risks**
- Large stub surface may satisfy load-time checks but fail at runtime when functions are called.
- Calling convention/signature drift between `.spec` and C prototypes would cause ABI bugs; this file is central to avoiding that.

**Study notes**
- Use this file as authoritative checklist for implementation completeness.
- Prioritize non-stub implementation by caller prevalence: command submission/context lifecycle functions are likely high impact.

