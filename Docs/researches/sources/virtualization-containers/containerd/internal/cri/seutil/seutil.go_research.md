# Research: sources/virtualization-containers/containerd/internal/cri/seutil/seutil.go

Source group: `group-028472-bc6e5252a2d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/internal/cri/seutil/seutil.go`

### Purpose
Small SELinux helper in CRI path that rewrites a provided process label to use the SELinux **type** used for KVM containers, enabling VM-related workloads to run with the expected domain type.

### Important Symbols / Configuration
- `ChangeToKVM(l string) (string, error)`
  - Fast-exit behavior:
    - If input label is empty, returns `("", nil)`.
    - If SELinux is disabled (`!selinux.GetEnabled()`), returns `("", nil)`.
  - Obtains KVM label template via `selinux.KVMContainerLabels()`.
  - Parses:
    - current label context from input `l` (`selinux.NewContext(l)`).
    - target context from KVM proc label (`selinux.NewContext(proc)`).
  - Mutation logic:
    - `current["type"] = next["type"]`
    - Returns rebuilt context via `current.Get()`.

### Dependencies
- External package: `github.com/opencontainers/selinux/go-selinux`.
- Relies on SELinux runtime state and label format validity.

### Integration Role
- Sits under `internal/cri`, so it is likely used by CRI runtime setup paths when constructing process labels for sandbox/container processes that need KVM-compatible SELinux type transitions.
- Encapsulates one policy tweak (type substitution) instead of spreading SELinux context manipulation across call sites.

### Risks / Edge Cases
- Returns empty label with `nil` error when SELinux is disabled or input empty; callers must interpret empty string correctly (could otherwise accidentally clear labels).
- Ignores error from `selinux.KVMContainerLabels()` (`proc, _ := ...`), which may mask failure and propagate malformed/empty `proc`.
- Assumes `next["type"]` exists; if missing, resulting label may be invalid.
- Calls `selinux.ReleaseLabel(proc)` immediately after fetching; correct for reservation cleanup, but behavior depends on upstream API guarantees.

### Study Notes
- Verify all call sites handle `("", nil)` as “no relabeling” rather than “set empty label”.
- Check upstream `go-selinux` contract for `KVMContainerLabels()` and whether ignoring its error is intentional technical debt.
- If hardening, consider explicit validation that both contexts contain `"type"` before assignment.

