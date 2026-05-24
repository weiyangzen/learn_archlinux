# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/cap/cap_linux.go

Source group: `group-033180-9e2700e4c2bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/cap/cap_linux.go`

### Purpose
Linux capability utility for containerd vendored in Moby. It translates capability bitmaps/numbers into symbolic names, parses capability sets from `/proc/<pid>/status`, and exposes helpers to read current process effective capabilities.

### Important Symbols / Configuration
- `FromNumber(num int) string`
  - Maps capability index to name via `capsLatest`; returns `""` if out of range.
- `FromBitmap(v uint64) ([]string, []int)`
  - Decodes set bits (0..63) into known cap names plus unknown numeric indices.
- `Type` enum + constants:
  - `Effective`, `Permitted`, `Inheritable`, `Bounding`, `Ambient` as bitflag-like `iota` values.
- `ParseProcPIDStatus(r io.Reader) (map[Type]uint64, error)`
  - Scans proc status lines and parses hex values for `CapInh/CapPrm/CapEff/CapBnd/CapAmb`.
- `Current() ([]string, error)`
  - Opens `/proc/self/status`, parses, returns known effective capability names.
- Capability tables:
  - `caps35`, `caps316`, `caps58`, `caps59`, `capsLatest = caps59`.
  - `Known() []string` returns `capsLatest`.
  - Comment states latest known kernel capability set is 5.9.

### Dependencies
- Standard library only: `bufio`, `fmt`, `io`, `os`, `strconv`, `strings`.
- Runtime dependency on Linux procfs structure/content (`/proc/self/status` and capability field format).

### Integration Role
- Provides capability introspection utilities to higher-level container/runtime code without direct syscall parsing.
- Acts as a compatibility layer from kernel bitmap representation to human-readable capability names.
- Unknown bits are preserved as numeric indices, allowing callers to detect kernel/user-space table mismatch.

### Risks / Limitations
- `capsLatest` is static (up to kernel 5.9 here); newer capability bits become “unknown”.
- `Known()` returns internal slice directly (no defensive copy), so external mutation could corrupt global mapping.
- `Current()` ignores unknown effective bits (`names, _ := FromBitmap(capEff)`), potentially hiding capabilities not in table.
- Parser is strict on hex parse errors for capability lines and fails entire parse on malformed matching line.
- `FromBitmap` only checks 64 bits, aligned with current proc hex width but fixed by design.

### Study Notes
- Proc status capability fields are hex bitmasks; this file maps them to symbolic names.
- Versioned capability arrays are cumulative via `append`, reflecting kernel feature growth.
- Good candidate to watch during kernel capability additions (update `capsLatest` and comments).

