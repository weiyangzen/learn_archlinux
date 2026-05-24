# Research: sources/gaming/wine/dlls/kernelbase/winerror.mc

Source group: `group-018967-5687b9240697`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernelbase/winerror.mc`

### Purpose
Master message-compiler source for Windows-compatible error text in Wine’s `kernelbase`: maps numeric status/error codes to symbolic names and user-facing strings used by APIs like `FormatMessage`.

### Important symbols / configuration
- `LanguageNames=(ENU=0x409:winerr)`: defines English (US) message table source.
- `SeverityNames=(CoError=0x2:STATUS_SEVERITY_COERROR)`: enables HRESULT-style severity composition.
- `FacilityNames=(Trust=0xb:FACILITY_CERT, Security=0x9:FACILITY_SECURITY)`: custom facility mappings for composed codes.
- Repeated record schema:
  - `MessageId=<number or hex>`
  - optional `Severity=` / `Facility=`
  - `SymbolicName=<CONST>`
  - `Language=ENU`
  - message text (supports inserts like `%1`, `%2`)
- Contains broad families of constants:
  - Core Win32 (`ERROR_*`)
  - RPC (`RPC_*`, `EPT_*`)
  - networking / socket (`WSA*`)
  - security / trust (`CRYPT_E_*`, `TRUST_E_*`)
  - COM-style (`E_NOTIMPL`, `E_FAIL`)
  - graphics/runtime-specific entries (e.g., `DXGI_ERROR_*`)

### Dependencies
- Coupled to Windows ABI numeric assignments (must match expected code values).
- Coupled to consumers that use symbolic constants from headers (`winerror.h`-style definitions) and expect exact message text/IDs.
- Build depends on message compilation into resource tables consumed by `kernelbase`.

### Integration role
This file is a compatibility anchor: Windows software running on Wine relies on these exact codes/messages for error handling, logging, installer behavior, RPC/network diagnostics, and sometimes string-matching logic in legacy apps/tests.

### Risks
- ABI break risk if any `MessageId` or mapping changes.
- Placeholder mismatch risk (`%1`, `%2`) can break runtime formatting.
- Text drift vs Windows can cause app/test regressions.
- ENU-only content here implies localization coverage depends on other files/resources.
- Large flat table increases chance of accidental duplicate/misaligned edits.

### Study notes
- IDs are intentionally sparse/non-sequential to mirror Windows, not to be “cleaned up.”
- Hex `MessageId` + `Severity`/`Facility` entries illustrate HRESULT composition patterns.
- When researching failures, verify all three layers: numeric code, symbolic name, and rendered message string.

