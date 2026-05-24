## Chunk Notes: `zerrors_windows.go` (chunk `57cdf0eda54f-00004-of-00004`)

### Purpose
This chunk is a generated constant table in `golang.org/x/sys/windows` defining many `NTStatus` numeric codes. It provides Go names for raw Windows kernel/driver status values so callers can compare, branch, and report errors without hardcoding hex values.

### Important symbols / configuration
- Core symbol pattern: `STATUS_* NTStatus = 0x...`.
- Type used throughout: `NTStatus` (Windows status code domain, not plain `syscall.Errno`).
- This tail chunk contains large status families, including:
  - App/container/security policy (`STATUS_NOT_APPCONTAINER`, `STATUS_LPAC_ACCESS_DENIED`, Secure Boot/System Integrity statuses).
  - Virtualization/storage (`STATUS_HV_*`, `STATUS_VID_*`, `STATUS_VHD_*`, `STATUS_SVHDX_*`).
  - Filesystem/cloud file/filtering (`STATUS_CLOUD_FILE_*`, `STATUS_FLT_*`, `STATUS_FILE_SYSTEM_VIRTUALIZATION_*`).
  - Networking/security stack (`STATUS_FWP_*`, `STATUS_NDIS_*`, `STATUS_IPSEC_*`, `STATUS_TPM_*`).
- Mixed severities are present by value prefix (`0xC...` errors, plus some `0x8...` warnings and `0x4...` informational codes).

### Dependencies
- Depends on Windows NT status conventions and upstream `x/sys/windows` generation pipeline.
- No runtime logic in this chunk; consumers elsewhere in the package/repo depend on these names for comparisons and formatting.

### Integration role
- Acts as a canonical lookup surface for Windows-specific error handling in vendored code.
- Particularly relevant for components touching Hyper-V, virtual disks, storage stack, or policy-enforced execution paths.

### Risks
- Generated/vendor file: manual edits are fragile and likely to be overwritten on dependency updates.
- Potential drift vs newer Windows releases if vendored `x/sys` is old.
- Easy to misuse if code assumes all nonzero statuses are fatal; some listed statuses are informational/warning.

### Study notes
- Treat this as data, not behavior: understand how calling code interprets `NTStatus`.
- When debugging Windows failures, map observed hex status directly to these constants first.
- For virtualization-heavy paths, focus on `STATUS_HV_*`, `STATUS_VID_*`, `STATUS_VHD_*`, and `STATUS_SVHDX_*` groups in this chunk.
