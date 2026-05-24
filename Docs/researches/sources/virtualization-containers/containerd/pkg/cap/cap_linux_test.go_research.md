# Research: sources/virtualization-containers/containerd/pkg/cap/cap_linux_test.go

Source group: `group-028509-1475bcc27298`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/cap/cap_linux.go`

**Purpose**
- Linux capability utility layer for containerd: maps capability bit positions to names, parses `/proc/<pid>/status` capability fields, and returns current process effective capabilities.

**Important symbols / configuration**
- `FromNumber(num int) string`: index -> capability name from `capsLatest`; returns `""` for out-of-range.
- `FromBitmap(v uint64) ([]string, []int)`: decodes 64-bit capability mask into known names plus unknown bit indexes.
- `Type` enum + constants: `Effective`, `Permitted`, `Inheritable`, `Bounding`, `Ambient` mapped to bit flags.
- `ParseProcPIDStatus(r io.Reader) (map[Type]uint64, error)`: scans lines, extracts `CapInh/CapPrm/CapEff/CapBnd/CapAmb` as hex `uint64`.
- `Current() ([]string, error)`: reads `/proc/self/status`, parses, returns known effective caps.
- Static capability tables: `caps35`, `caps316`, `caps58`, `caps59`; `capsLatest = caps59`.
- `Known() []string`: returns `capsLatest` (comment says latest is kernel 5.9).

**Dependencies**
- Stdlib only: `bufio`, `fmt`, `io`, `os`, `strconv`, `strings`.
- Runtime dependency on Linux procfs path `/proc/self/status` and expected kernel status field names.

**Integration role**
- Shared helper likely used by runtime/security/reporting code to interpret kernel capability masks into readable names.
- `ParseProcPIDStatus` is the key integration seam for callers parsing arbitrary process status content.

**Risks / edge cases**
- Capability table is manually version-pinned (`capsLatest` at 5.9); newer kernel capability bits become “unknown”.
- `Current()` silently drops unknown effective bits (`names, _ := FromBitmap(capEff)`), so caller loses visibility unless parsing directly.
- Parser accepts only exact `Cap*` keys and 64-bit hex; malformed lines return an error, missing fields just omit map entries.
- `Known()` returns the backing slice directly (not copied), so external mutation is technically possible.

**Study notes**
- Nice backward-compat model: known names preserved by kernel-era tables; unknown bits still surfaced by `FromBitmap`.
- `Type` as bit flags is mostly a key type here (not currently used in bitwise combinations in this file).

---

## `sources/virtualization-containers/containerd/pkg/cap/cap_linux_test.go`

**Purpose**
- Validates capability table sizes/content assumptions, bitmap decoding behavior across kernel eras, `/proc` status parsing, and basic runtime call stability for `Current()`.

**Important symbols / test coverage**
- `procPIDStatus` fixture: representative `/proc/<pid>/status` with full `Cap*` lines.
- `TestCapsList`: asserts table lengths (`caps316=38`, `caps58=40`, `caps59=41`).
- `TestFromNumber`: validates known indexes and out-of-range behavior.
- `TestFromBitmap`: checks no-cap, kernel-version masks, and unknown high bits (`60..63`).
- `TestParseProcPIDStatus`: asserts parsed map values from fixture.
- `TestCurrent`: smoke test only (`NoError` + manual log).
- `TestKnown`: ensures `Known()` equals `caps59`.
- `FuzzParseProcPIDStatus`: invariant that `(err != nil) => result == nil`.

**Dependencies**
- `testing`, `bytes`, `strings`.
- `github.com/stretchr/testify/assert` for assertions.
- Linux environment assumptions only for `TestCurrent` (reads real `/proc/self/status`).

**Integration role**
- Guards correctness of low-level capability translation/parsing used by higher-level runtime code.
- Fuzz test adds resilience against malformed or unexpected `/proc` input shapes.

**Risks / gaps**
- Tests encode static kernel-cap list expectations; updating capabilities requires synchronized code+tests.
- `TestCurrent` does not validate semantic correctness of capability set, only call success.
- No explicit test for `Known()` mutation safety (it currently returns mutable underlying slice).

**Study notes**
- The bitmap fixtures are strong documentation of expected mask boundaries per supported kernel capability generation.
- Fuzzing focus is parser safety, not completeness of parsed fields.

