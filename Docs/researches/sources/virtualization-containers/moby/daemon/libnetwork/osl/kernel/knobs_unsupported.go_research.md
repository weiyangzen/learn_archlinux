# Research: sources/virtualization-containers/moby/daemon/libnetwork/osl/kernel/knobs_unsupported.go

Source group: `group-032592-080c548a016f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/kernel/knobs.go`

**Purpose**
- Defines the minimal policy model for kernel-tunable updates: a desired value plus an optional conditional gate.

**Important symbols / configuration**
- `type conditionalCheck func(val1, val2 string) bool`: predicate signature (`current`, `target`) used to decide whether a write should happen.
- `type OSValue struct { Value string; CheckFn conditionalCheck }`: per-sysctl desired state.
- `propertyIsValid(val1, val2 string, check conditionalCheck) bool`: returns `true` when no check is provided, or when predicate passes.

**Dependencies**
- No external imports; pure local policy logic.

**Integration role**
- Shared by Linux and non-Linux builds; Linux path uses it to gate `/proc/sys` writes.

**Risks**
- Naming ambiguity: `propertyIsValid` semantically means “eligible to apply,” not structural validation.
- `string`-only comparisons push parsing/normalization burden to callers’ `CheckFn`.

**Study notes**
- This file is the abstraction seam: value-selection policy is separated from platform-specific I/O.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/kernel/knobs_linux.go`

**Purpose**
- Linux implementation for reading/writing sysctl-like kernel knobs under `/proc/sys`, and applying a batch config.

**Important symbols / configuration**
- `writeSystemProperty(key, value string) error`: maps dot key (`net.ipv4.ip_forward`) to `/proc/sys/net/ipv4/ip_forward` and writes `0644`.
- `readSystemProperty(key string) (string, error)`: reads and `TrimSpace`s value from mapped path.
- `ApplyOSTweaks(osConfig map[string]*OSValue)`: iterates map entries, reads current value, conditionally writes new value, logs failures/debug updates.
- Key mapping rule: `"." -> "/"`.
- Error handling: ignores `os.IsNotExist`; logs other read errors as error and write failures as warning.

**Dependencies**
- Standard lib: `context`, `os`, `path`, `strings`.
- External: `github.com/containerd/log`.

**Integration role**
- Called by higher-level libnetwork/daemon startup/tuning paths to enforce runtime kernel defaults.
- Consumes `OSValue` and `CheckFn` from `knobs.go`.

**Risks**
- Requires host privileges/capabilities; writes can fail in rootless/restricted/containerized contexts.
- `/proc/sys` write side effects are immediate/global to host namespace scope.
- Uses `context.TODO()` in logs (no request-scoped context).
- Iteration over map is non-deterministic; log/update order is unspecified.
- `path` (not `filepath`) is correct for procfs-style paths, but only meaningful on Linux.

**Study notes**
- Behavior is intentionally best-effort: failed or missing keys do not abort loop.
- `propertyIsValid` currently controls *whether to attempt overwrite* based on old/new strings and optional predicate.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/kernel/knobs_linux_test.go`

**Purpose**
- Integration-style test that exercises real kernel knob read/write roundtrip on selected IPv4 neighbor GC thresholds.

**Important symbols / configuration**
- `TestReadWriteKnobs`:
  - keys tested:  
    - `net.ipv4.neigh.default.gc_thresh1`  
    - `net.ipv4.neigh.default.gc_thresh2`  
    - `net.ipv4.neigh.default.gc_thresh3`
  - Reads current value; if unreadable logs warning and skips that key.
  - Writes `"10000"`, verifies readback, then restores original value.

**Dependencies**
- `testing`
- `github.com/containerd/log`
- `gotest.tools/v3/assert` and `assert/cmp`

**Integration role**
- Validates Linux helper functions against actual procfs behavior rather than mocks.

**Risks**
- Mutates host kernel params during test run; potentially unsafe outside isolated CI/VM.
- Can be flaky/non-portable due to permissions, missing keys, kernel config differences.
- Lacks explicit cleanup guard on mid-test failure (restore happens only on normal path).

**Study notes**
- This is a privileged environment test, not a pure unit test; suitable signal is “mechanics work where permitted.”

---

### `sources/virtualization-containers/moby/daemon/libnetwork/osl/kernel/knobs_unsupported.go`

**Purpose**
- Non-Linux stub to keep API consistent without attempting unsupported sysctl operations.

**Important symbols / configuration**
- Build tag: `//go:build !linux`
- `ApplyOSTweaks(osConfig map[string]*OSValue) {}`: no-op implementation.

**Dependencies**
- None.

**Integration role**
- Provides cross-platform compile compatibility for callers that invoke `ApplyOSTweaks` unconditionally.

**Risks**
- Silent no-op may hide expected tuning absence on non-Linux platforms unless callers/logging handle platform differences.

**Study notes**
- Classic Go platform-split pattern: shared types in common file, behavior in OS-specific files.

