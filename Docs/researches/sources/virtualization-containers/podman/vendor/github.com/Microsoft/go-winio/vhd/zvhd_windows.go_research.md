# Research: sources/virtualization-containers/podman/vendor/github.com/Microsoft/go-winio/vhd/zvhd_windows.go

Source group: `group-035120-6672dd46f4ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/Microsoft/go-winio/vhd/vhd.go`

**Purpose**
Windows-only high-level wrapper around `virtdisk.dll` for VHD/VHDX lifecycle operations: create, open, attach, detach, query physical path, and create differencing disks.

**Important symbols / configuration**
- Build constraint: `//go:build windows`.
- `//go:generate ... mkwinsyscall` drives generation of low-level syscall bindings (`zvhd_windows.go`).
- Public type aliases for API flags/masks:
  - `CreateVirtualDiskFlag`, `VirtualDiskFlag`, `AttachVirtualDiskFlag`, `DetachVirtualDiskFlag`, `VirtualDiskAccessMask`.
- Parameter structs mirror Win32 contracts:
  - `CreateVirtualDiskParameters` (`Version` must be `2`).
  - `OpenVirtualDiskParameters` (`Version` must be `2`).
  - `AttachVirtualDiskParameters`.
- Internal translation layer:
  - `OpenVersion2` uses Go `bool`; internal `openVersion2` uses Win32-style `int32` booleans.
- Helper functions:
  - `CreateVhdx`, `AttachVhd`, `DetachVhd`, `CreateDiffVhd`.
- Core wrappers:
  - `CreateVirtualDisk`, `OpenVirtualDisk`, `OpenVirtualDiskWithParameters`, `AttachVirtualDisk`, `DetachVirtualDisk`, `GetVirtualDiskPhysicalPath`.

**Dependencies**
- `syscall` for handle type/closing and overlapped structures.
- `golang.org/x/sys/windows` for UTF-16 conversion.
- `github.com/Microsoft/go-winio/pkg/guid` for storage/vendor GUID fields.
- Low-level generated calls: `createVirtualDisk`, `openVirtualDisk`, etc.

**Integration role**
Acts as the ergonomic layer used by higher-level Windows container/virtualization flows in vendored `go-winio`, shielding callers from raw syscall signatures and Win32 struct quirks while enforcing some invariants (notably parameter version 2).

**Risks / edge cases**
- Strict `Version == 2` checks reject other struct versions.
- Handle lifecycle is caller-sensitive; leaks possible if wrappers are bypassed.
- `GetVirtualDiskPhysicalPath` uses fixed 256 UTF-16 buffer; long paths could truncate/fail.
- Many helpers pass `VirtualDiskAccessNone`; behavior depends on Win32 defaults and chosen flags.
- Windows-only behavior may diverge across OS releases (comment notes attach v2 availability concerns).

**Study notes**
- Trace call sites of `AttachVhd`/`DetachVhd` to confirm expected privilege/context handling.
- Verify whether 256-char physical-path buffer is sufficient for target environments.
- Review how callers choose access masks/flags, especially for RW attach and differencing chains.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/Microsoft/go-winio/vhd/zvhd_windows.go`

**Purpose**
Generated Windows syscall binding layer that directly invokes `virtdisk.dll` procedures used by `vhd.go`.

**Important symbols / configuration**
- Build constraint: `//go:build windows`.
- Generated notice: do not edit manually.
- Lazy DLL/proc loaders:
  - `modvirtdisk = windows.NewLazySystemDLL("virtdisk.dll")`
  - `procAttachVirtualDisk`, `procCreateVirtualDisk`, `procDetachVirtualDisk`, `procGetVirtualDiskPhysicalPath`, `procOpenVirtualDisk`.
- Wrapper functions:
  - `attachVirtualDisk`, `createVirtualDisk`/`_createVirtualDisk`, `detachVirtualDisk`, `getVirtualDiskPhysicalPath`, `openVirtualDisk`/`_openVirtualDisk`.
- UTF-16 path conversion in string-taking wrappers before calling `_...` pointer variants.
- `errnoErr` helper exists for boxed errno reuse (common mkwinsyscall pattern), though these wrappers mostly return raw `syscall.Errno(r0)`.

**Dependencies**
- `syscall`, `unsafe`, `golang.org/x/sys/windows`.
- Function signatures depend on structs declared in `vhd.go` (`VirtualStorageType`, `CreateVirtualDiskParameters`, etc.).

**Integration role**
Provides the low-level ABI bridge; `vhd.go` composes these primitives into safer and more ergonomic APIs with validation and error context.

**Risks / edge cases**
- Any struct layout mismatch between Go types and Win32 expectations can cause silent corruption/failure.
- Uses `syscall.SyscallN` and pointer passing; correctness depends on stable calling conventions and exact parameter ordering.
- Generated code can be overwritten; manual fixes must be made at generator/source definition level.

**Study notes**
- If behavior breaks after dependency updates, re-check generated output against `virtdisk` API signatures.
- Treat this file as generated artifact; audit source directives in `vhd.go` and generator tool version rather than editing here.

