# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/pkg/dm/dm_linux.go

Source group: `group-028766-74b453d75618`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/pkg/dm/dm_linux.go`

**Purpose**
Implements a Linux-only device-mapper control layer over `/dev/mapper/control` using raw `ioctl` calls. It manages DM devices/tables and inspects kernel dm-verity target version support (including signature capability check).

**Important symbols and configuration**
- `Control` wraps an open fd for DM control.
- Kernel/UAPI layout mirrors:
  - `dmIoctl`, `dmTargetSpec`, `dmTargetVersions` structs.
  - ioctl encoding helpers `ioc`, `iowr`, `dmReq`.
- Command constants: `DMDevCreateCMD`, `DMDevRemoveCMD`, `DMDevSuspendCMD`, `DMDevStatusCMD`, `DMTableLoadCMD`, `DMTableClearCMD`, `DMTableStatusCMD`, `DMListVersionsCMD`.
- Flags: `DMReadOnlyFlag`, `DMSuspendFlag`, `DMStatusTableFlag`, `DMActivePresentFlag`, `DMInactivePresentFlag`.
- Version handshake defaults: `DMVersionMajor/Minor/Patch = 4.0.0`.

**Dependencies**
- `golang.org/x/sys/unix` for `Syscall`, errno values, and major/minor extraction.
- `unsafe` for binary layout and in-place casting to ioctl buffer structs.
- Linux device-mapper UAPI expectations (`<linux/dm-ioctl.h>` semantics encoded manually).

**Integration role**
- Core runtime bridge for higher dm-verity flows:
  - `CreateDevice`/`RemoveDevice` lifecycle.
  - `LoadTable` pushes target specs and params for activation.
  - `SuspendDevice` toggles active state.
  - `DeviceStatus`/`TableStatus` introspect state and table text.
  - `CheckVeritySignatureSupport` gates features requiring dm-verity target version `>= 1.5.0`.

**Risks / edge cases**
- `unsafe` struct packing and manual offsets are ABI-sensitive; kernel/header drift or architecture differences can break parsing.
- `LoadTable` force-sets `DMReadOnlyFlag`; callers must understand this policy.
- `TableStatus` retries only 3 times with doubling buffer; very large tables may still fail.
- `CheckVeritySignatureSupport` uses fixed extra buffer (`+4096`) and no retry path for larger version lists.
- `rawIoctl` assumes `Control.fd` is valid; nil/closed misuse can panic earlier (`c.fd.Fd()`).

**Study notes**
- Pay attention to alignment logic in `LoadTable` (`8-byte` padding and `spec.Next` chaining); this is critical for multi-target correctness.
- `io.DataStart`/`io.DataSize` are reused both for request and response parsing; validate assumptions when extending.
- `ioctlSyscall` is a variable, enabling test stubbing/mocking of kernel interactions.


### `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-dmverity/pkg/dm/target.go`

**Purpose**
Builds the dm-verity target parameter string (`dmsetup table`-style payload) from structured `OpenArgs`, including optional flags and root hash signature key descriptor.

**Important symbols and configuration**
- `OpenArgs` fields define dm-verity table inputs:
  - devices, block sizes, data block count, hash algorithm, root digest, salt, hash area start, optional flags, `RootHashSigKeyDesc`.
- `BuildTargetParams`:
  - validates required fields and alignment (`HashStartBytes % HashBlockSize == 0`).
  - defaults hash algorithm to `"sha256"` if empty.
  - encodes digest/salt as lowercase hex; salt `"-"` when absent.
  - computes `hashStartBlocks` from bytes.
  - appends optional args count, then flags, then `root_hash_sig_key_desc <desc>` when present.

**Dependencies**
- `encoding/hex` for digest/salt serialization.
- `strings` for normalized hash algorithm name.
- `fmt` for compact string assembly and validation errors.

**Integration role**
- Supplies the `Target.Params` string consumed by DM table loading (`LoadTable` in `dm_linux.go`), effectively translating higher-level verity config into kernel-expected table syntax.

**Risks / edge cases**
- No validation of allowed/known flag values; invalid flags pass through to kernel and fail later.
- `RootHashSigKeyDesc` is inserted raw (space-sensitive); malformed descriptors can break parsing.
- No escaping/quoting for device paths or descriptor fields; assumes whitespace-safe inputs.
- `Version` is passed through directly; caller must set compatible dm-verity format version.

**Study notes**
- Optional argument count handling is subtle: count is `len(Flags)` plus `2` when signature key descriptor is used (keyword + value), matching dm-verity argument grammar.
- This function is pure and deterministic; ideal unit-test target for table string compatibility cases.

