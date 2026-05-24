# Research: sources/virtualization-containers/podman/pkg/selinux/selinux.go

Source group: `group-034771-85487ab0fa32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/selinux/selinux.go`

### Purpose
Small SELinux helper layer that derives a new container label by replacing the SELinux `type` field in an existing container label (`cLabel`) with a specialized process type for:
- KVM-isolated containers (`KVMLabel`)
- systemd/init-based containers (`InitLabel`)

If `cLabel` is empty, it treats SELinux as disabled and returns `""` without error.

### Important symbols / behavior
- `KVMLabel(cLabel string) (string, error)`
  - Gets `processLabel` from `selinux.KVMContainerLabel()`
  - Releases that label via `selinux.ReleaseLabel(processLabel)`
  - Calls `swapSELinuxLabel(cLabel, processLabel)` to graft only the `type`.
- `InitLabel(cLabel string) (string, error)`
  - Same flow but uses `selinux.InitContainerLabel()`.
- `swapSELinuxLabel(cLabel, processLabel string) (string, error)`
  - Parses both labels with `selinux.NewContext(...)`
  - Sets destination context `dcon["type"] = scon["type"]`
  - Returns serialized context via `dcon.Get()`.

### Dependencies
- External: `github.com/opencontainers/selinux/go-selinux`
  - `KVMContainerLabel`, `InitContainerLabel`, `ReleaseLabel`
  - `NewContext`, context map access, `Get`.

### Integration role
- Acts as a focused adapter inside Podman SELinux handling:
  - Keeps original container label fields intact (user/role/level), but swaps `type` to match runtime mode (KVM/init).
  - Centralizes label mutation logic so callers can request mode-specific labels without manual context manipulation.

### Risks / edge cases
- `ReleaseLabel(processLabel)` is called before `swapSELinuxLabel`; safe if release only frees reservation, but correctness depends on upstream library semantics.
- Assumes both parsed contexts contain a valid `"type"` key; malformed labels could produce empty/invalid type replacement.
- Empty `cLabel` is interpreted as SELinux disabled; if caller passes empty by mistake, SELinux labeling is silently skipped.

### Study notes
- This file does not allocate/apply labels itself; it only transforms label strings.
- Security-sensitive behavior is in field-level SELinux context editing (`type` swap). Verify upstream expectations for which fields may be changed for each container mode.
- Good follow-up: trace callers of `KVMLabel`/`InitLabel` to confirm when these transformed labels are applied (process label vs mount label paths).

