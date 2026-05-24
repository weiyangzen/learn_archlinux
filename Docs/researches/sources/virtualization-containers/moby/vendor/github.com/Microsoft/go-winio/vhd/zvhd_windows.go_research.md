# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/vhd/zvhd_windows.go

Source group: `group-032900-95910fb5b9d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/vhd/vhd.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/vhd/vhd.go)

**Purpose**
Windows-only VHD/VHDX wrapper layer over `virtdisk.dll` for create/open/attach/detach/query operations, plus a few convenience helpers (`CreateVhdx`, `AttachVhd`, `DetachVhd`, `CreateDiffVhd`).

**Important symbols/configuration**
- Build gate: `//go:build windows`.
- Syscall declarations (`//sys ... = virtdisk.*`) generated into `zvhd_windows.go`.
- Core public types: `VirtualStorageType`, `CreateVirtualDiskParameters`, `OpenVirtualDiskParameters`, `AttachVirtualDiskParameters`.
- Internal ABI bridge types: `openVersion2`, `openVirtualDiskParameters` (bool-to-`BOOL` conversion).
- Constants define access masks and flags for create/open/attach/detach flows.
- Hard requirement checks: create/open parameter `Version` must be `2`.

**Dependencies**
- `golang.org/x/sys/windows` for UTF-16 helpers.
- `github.com/Microsoft/go-winio/pkg/guid` for GUID-typed fields.
- `syscall` handles/close and overlapped structs.
- Generated calls in same package (`createVirtualDisk`, `openVirtualDisk`, etc.).

**Integration role**
Acts as the higher-level, safer API surface used by upstream Windows container/runtime code to manipulate virtual disks while hiding raw DLL calling details and struct layout differences.

**Risks**
- Windows-ABI sensitivity: any struct field mismatch/order issue would break calls.
- `GetVirtualDiskPhysicalPath` uses fixed 256-wide-char buffer; long paths may truncate/fail.
- Helper methods open handles and rely on close paths; misuse outside helpers can leak handles.
- `AttachVirtualDisk` comment notes OS-version nuance (v1/v2 support), so compatibility depends on caller/host version behavior.

**Study notes**
- Read together with generated file to verify exact syscall marshaling.
- `OpenVirtualDiskWithParameters` is the key correctness spot (bool conversion to `int32`).
- `defaultType` is zero-value `VirtualStorageType` in create/open, relying on virtdisk defaults.

---

## [sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/vhd/zvhd_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/Microsoft/go-winio/vhd/zvhd_windows.go)

**Purpose**
Auto-generated syscall binding layer from `mkwinsyscall`, directly invoking `virtdisk.dll` procedures.

**Important symbols/configuration**
- Build gate: `//go:build windows`.
- Generated DLL/proc loaders: `modvirtdisk`, `procAttachVirtualDisk`, `procCreateVirtualDisk`, etc.
- Thin wrappers for each API (`attachVirtualDisk`, `createVirtualDisk`, `openVirtualDisk`, ...), using `syscall.SyscallN`.
- String path marshaling with `syscall.UTF16PtrFromString`.
- `errnoErr` helper exists for boxed errno reuse, though wrappers mostly set `syscall.Errno(r0)` directly.

**Dependencies**
- `golang.org/x/sys/windows` for lazy DLL loading.
- `syscall` and `unsafe` for low-level call marshalling.
- Package-local structs from `vhd.go` for parameter memory layout.

**Integration role**
Provides the concrete runtime bridge that `vhd.go` depends on; without this file, `//sys` declarations have no implementation.

**Risks**
- Regeneration required if signatures in `vhd.go` change; manual edits are unsafe (`DO NOT EDIT`).
- Unsafe pointer usage is unavoidable; correctness depends on exact struct definitions in companion file.
- Runtime failure if `virtdisk.dll`/procedure availability differs on target Windows editions.

**Study notes**
- Treat as generated ABI glue, not business logic.
- For behavior changes, update `vhd.go` declarations/types and regenerate instead of patching this file directly.

