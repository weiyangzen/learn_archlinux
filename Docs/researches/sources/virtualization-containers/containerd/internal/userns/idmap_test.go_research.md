# Research: sources/virtualization-containers/containerd/internal/userns/idmap_test.go

Source group: `group-028500-5f9cf353d911`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/internal/userns/idmap.go`

- **Purpose**
  - Implements user-namespace UID/GID translation utilities for containerd internals.
  - Provides conversion from container IDs to host IDs plus string serialization/deserialization for ID maps.

- **Important symbols / configuration**
  - `const invalidID = 1<<32 - 1`: sentinel (`uint32` max) used as invalid result.
  - `var invalidUser = User{Uid: invalidID, Gid: invalidID}`: error sentinel for pair conversions.
  - `type User { Uid, Gid uint32 }`: container/host identity pair.
  - `type IDMap { UidMap, GidMap []specs.LinuxIDMapping }`: runtime-spec-based mapping config.
  - `(*IDMap).RootPair()`: resolves container root (`0:0`) into host IDs.
  - `(*IDMap).ToHost(User)`: resolves arbitrary container UID/GID pair to host pair.
  - `(*IDMap).Marshal()/Unmarshal()`: converts mappings to/from `"ctr:host:size,..."` strings.
  - `toHost()`: core range-based translation with overflow checks.
  - `safeSum()`: guards uint32 overflow.
  - `deserializeLinuxIDMapping()`: validates parse and rejects negative / `>= invalidID` values.

- **Dependencies**
  - Standard libs: `errors`, `fmt`, `strings`.
  - External: `github.com/opencontainers/runtime-spec/specs-go` (`LinuxIDMapping`).

- **Integration role**
  - Sits as a normalization and safety layer around OCI ID mappings before container setup logic consumes them.
  - Supports persistence/transport of maps as compact strings via `Marshal`/`Unmarshal`.

- **Risks / edge cases**
  - `toHost` treats `nil` map as identity mapping, but empty non-nil slice as “no mapping” (returns error); callers must be explicit.
  - `Unmarshal` appends to existing slices and does not clear previous values; repeated calls accumulate state.
  - `Unmarshal` can partially mutate object (e.g., UID parsed, GID fails), leaving partial data on error.
  - Sentinel design forbids legitimate value `4294967295` in parsed mappings (`>= invalidID` invalid), by intent.
  - Overflow handling intentionally fails closed; malformed large ranges produce mapping errors.

- **Study notes**
  - Mapping semantics are half-open intervals: `[ContainerID, ContainerID+Size)`.
  - Host ID is computed as `HostID + (contID - ContainerID)`.
  - Error path returns `invalidUser`/`invalidID`, not zero values.

---

### FILE: `sources/virtualization-containers/containerd/internal/userns/idmap_test.go`

- **Purpose**
  - Unit-tests translation and serialization behavior of `idmap.go`, including normal mappings, overflow, and invalid input handling.

- **Important symbols / test focus**
  - `TestRootPair`: verifies root mapping success/failure.
  - `TestToHost`: checks multi-range UID/GID mapping and unmapped cases.
  - `TestToHostOverflow`: exercises overflow and near-`uint32` boundary failures.
  - `TestMarshal`: validates exact output formatting and empty-map behavior.
  - `TestUnmarshal`: validates parsing success/failure across valid, malformed, and out-of-range strings.
  - Uses `invalidUser` sentinel in assertions, confirming API contract.

- **Dependencies**
  - `testing`
  - `github.com/opencontainers/runtime-spec/specs-go`
  - `github.com/stretchr/testify/assert`

- **Integration role**
  - Locks compatibility of map string format and translation semantics relied on by upstream caller code.
  - Guards safety invariants (`invalidUser` on failures, overflow rejection).

- **Risks / gaps**
  - No explicit test for `nil` vs empty-slice behavior in `toHost` identity mapping path.
  - No explicit test for `Unmarshal` accumulation on pre-populated `IDMap` or partial mutation when second phase fails.
  - No round-trip property test (`Marshal` then `Unmarshal` equality across randomized maps).

- **Study notes**
  - Tests encode the intended boundary policy: ranges touching `uint32` max or host-offset overflow must fail.
  - String parser is strict about `:` delimiters and full 3-field format.

