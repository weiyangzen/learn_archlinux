## CHUNK: `zerrors_windows.go` (chunk-3a09fb4af7f5-00002-of-00004)

### Purpose
This chunk is a generated constant table mapping large sets of Windows status/error codes to Go symbols. It provides symbolic names for raw numeric return codes so callers can branch/report on Windows failures without hardcoding integers.

### Important symbols and configuration
- `syscall.Errno` constants for many Win32-style error ranges (for example IPsec/IKE, SxS, Event Log, MUI/MRM, AppX install/state/store).
- `Handle`-typed constants for HRESULT-style values (for example `E_*`, `CO_E_*`, `RPC_E_*`, `SEC_E_*`, `CRYPT_E_*`, `CERTSRV_E_*`, `SPAPI_E_*`, `SCARD_*`, `FVE_E_*`).
- Alias constants map semantic names to existing codes, e.g. `E_NOT_SET = ERROR_NOT_FOUND`, `SEC_E_NO_SPM = SEC_E_INTERNAL_ERROR`.
- Structural/meta constants appear too, e.g. `SEVERITY_SUCCESS`, `SEVERITY_ERROR`, `FACILITY_NT_BIT`.

### Dependencies
- Depends on Go’s `syscall` package for `syscall.Errno`.
- Depends on `Handle` type defined in the same `windows` package (outside this chunk).
- No runtime logic here; purely compile-time constant definitions.

### Integration role
- Acts as shared vocabulary for Windows-specific branches in vendored `golang.org/x/sys/windows`.
- In this repository (Skopeo vendored tree), it supports cross-platform compilation and any Windows-targeted error handling paths in dependencies.

### Risks
- Type-mismatch risk: some codes are `syscall.Errno`, others are `Handle`/HRESULT; comparing across types can silently fail.
- Generated-file drift risk: Windows adds new codes; stale vendored snapshots may miss newer constants.
- Debugging risk from similar prefixes and aliases (`*_E_*`, `*_S_*`, duplicated semantic meanings).
- This chunk ends mid-identifier (`FVE_E_POLICY_USER_CONFIGURE_FDV_AUTOUNLOCK_NOT_`), confirming it is only a partial view.

### Study notes
- Treat prefixes as subsystem keys: `IPSEC_`, `SXS_`, `APPX_`, `RPC_`, `SEC_`, `CRYPT_`, `TPM_`, `FVE_`, etc.
- Distinguish HRESULT-pattern hex values (`0x8...` failures, `0x0...` success/info) from Win32 decimal `Errno` ranges.
- When tracing an error path, first identify the code family/type, then compare against the matching constant set in this file.
