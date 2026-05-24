# Research: sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/capabilities/capabilities.go

Source group: `group-035172-c68206c51c74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/capabilities/capabilities.go`

### Purpose
Defines psgo’s internal mapping from Linux capability bit positions to human-readable capability names, and provides conversion from a `uint64` capability mask to a slice of names.

### Important symbols / configuration
- `capabilities map[uint]string`
  - Static lookup table: bit index (`0..40`) -> capability label (`"CHOWN"`, `"SYS_ADMIN"`, `"BPF"`, etc.).
  - Explicitly documented as needing sync with Linux kernel `capability.h`.
- `FullCAPs uint64 = 0x1FFFFFFFFFF`
  - Precomputed “all known capabilities set” mask (bits `0..40`).
- `TranslateMask(mask uint64) []string`
  - Scans 64 bits, appends capability names for set bits.
  - Unknown set bits (not in the map) are emitted as `"unknown"` to surface kernel drift/new caps.

### Dependencies
- No external package imports in this file.
- Relies on Go built-ins/types (`map`, `uint64`, bit shifting).
- Semantically depends on Linux kernel capability numbering remaining aligned with the hardcoded table.

### Integration role
- Acts as a normalization layer for capability display/reporting in vendored `psgo` logic used by Podman tooling.
- Converts low-level bitmasks (likely from `/proc`/kernel-facing parsing elsewhere) into stable textual output consumed by process/container inspection paths.

### Risks
- **Kernel drift risk:** new kernel capabilities require manual table updates; otherwise output becomes `"unknown"`.
- **Potential semantic ambiguity:** multiple unknown bits all collapse to same string `"unknown"` (loses exact bit identity).
- **Go version sensitivity:** `for i := range uint(64)` relies on modern Go integer-range behavior; older Go toolchains won’t compile this form.

### Study notes
- `FullCAPs` matches currently enumerated bits (`41` capabilities).
- Iteration is always over 64 bits, so high bits are safely checked and explicitly surfaced if set.
- Ordering of output follows ascending bit index, which is useful for deterministic display/comparison.

