## `sources/gaming/wine/dlls/ntdll/error.h` (chunk `...00002-of-00002`)

### Purpose
This chunk is the tail of Wine `ntdll`’s NTSTATUS-to-Win32 error translation data.  
It defines:
- A large `error_map[]` slice mapping many high-range `STATUS_*` values to `ERROR_*`/`TPM_E_*`/`E_*` codes.
- A compact range index `table[162]` (`start`, `end`, `offset`) for fast lookup.
- `map_status(NTSTATUS status)`, which binary-searches `table` and returns mapped errors or `ERROR_MR_MID_NOT_FOUND`.

### Important Symbols / Configuration
- `error_map[...]`: dense flattened mapping values; this chunk includes modern domains (TPM/PCP, Hyper-V, IPsec, VID/VolMgr, VHD/VirtDisk, SecureBoot, Spaces, AppExec, etc.).
- `table[162]`: sorted, non-overlapping NTSTATUS ranges with offsets into `error_map`.
- `map_status()`:
  - `low/high/pos` binary search over `table`.
  - Index calculation: `table[pos].offset + (status - table[pos].start)`.
  - Default fallback: `ERROR_MR_MID_NOT_FOUND`.

### Dependencies
- Types/macros: `NTSTATUS`, `ULONG`, `ARRAY_SIZE`.
- Symbol universe: many Windows `ERROR_*`, `TPM_E_*`, `E_BLUETOOTH_*`, `IORING_E_*` constants.
- Implicit dependency on exact ordering/alignment between `table` ranges and `error_map` entries.

### Integration Role
This is core translation infrastructure for ntdll-style status conversion (used when surfacing kernel-style `NTSTATUS` as Win32-style error codes).  
Correctness here directly affects application-visible error behavior and compatibility.

### Risks
- Data coupling risk: if any `table` range length mismatches corresponding `error_map` segment, lookups silently return wrong errors.
- Many statuses intentionally collapse to generic codes (`ERROR_INVALID_PARAMETER`, `ERROR_INTERNAL_ERROR`, `ERROR_MR_MID_NOT_FOUND`), reducing fidelity.
- Maintenance risk: modern status families are extensive; omissions/default fallback can cause compatibility gaps.
- Numeric/ordering subtlety: lookup assumes status/range comparisons behave consistently across signed `NTSTATUS` and unsigned range constants.

### Study Notes
- Treat this as a generated/curated mapping table where invariants matter more than algorithm complexity.
- Verification focus:
  - `table` monotonicity and non-overlap.
  - Segment length == `(end - start + 1)` for each row.
  - Offset continuity against `error_map`.
- Chunk begins mid-array (`TATUS_...`), so full-file context (array declaration start and callers) is outside this excerpt.
