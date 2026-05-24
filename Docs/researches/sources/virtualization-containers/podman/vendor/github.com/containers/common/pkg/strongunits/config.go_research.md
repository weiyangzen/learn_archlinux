# Research: sources/virtualization-containers/podman/vendor/github.com/containers/common/pkg/strongunits/config.go

Source group: `group-035146-0d797b8b9627`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/common/pkg/strongunits/config.go`

### Purpose
Defines strongly-typed storage unit wrappers (`B`, `KiB`, `MiB`, `GiB`) and conversion helpers to normalize values to bytes and convert bytes upward to larger binary units.

### Important symbols / configuration
- Types:
  - `type B uint64`
  - `type KiB uint64`
  - `type MiB uint64`
  - `type GiB uint64`
- Constants (binary unit factors):
  - `kibToB = 1 << 10`
  - `mibToB = 1 << 20`
  - `gibToB = 1 << 30`
- Interface:
  - `StorageUnits { ToBytes() B }`
- Methods:
  - `(B).ToBytes()`, `(KiB).ToBytes()`, `(MiB).ToBytes()`, `(GiB).ToBytes()`
- Free functions:
  - `ToKiB(StorageUnits) KiB`
  - `ToMib(StorageUnits) MiB`
  - `ToGiB(StorageUnits) GiB`

### Dependencies
- No external imports; fully self-contained.
- Relies on Go integer arithmetic and bit shifting semantics over `uint64`.

### Integration role
- Acts as a small unit-conversion primitive layer likely consumed by config/resource code in the vendored `containers/common` tree.
- `StorageUnits` interface allows APIs to accept any supported unit type and normalize via `ToBytes()`.

### Risks / edge cases
- Down-conversions (`ToKiB`, `ToMib`, `ToGiB`) use right shifts, so they truncate (floor) sub-unit remainders.
- Multiplication in `KiB/MiB/GiB -> B` can overflow `uint64` for very large inputs (wraparound risk).
- Naming inconsistency: function `ToMib` returns `MiB` (lowercase `b` in name) may be mildly confusing.

### Study notes
- Uses binary units (powers of 2), not decimal SI (KB/MB/GB).
- Strong typing helps prevent accidental mixing of raw numbers and unit-scaled values.
- Interface-based conversion keeps call sites simple when handling heterogeneous unit inputs.

