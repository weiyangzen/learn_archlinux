# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/scsi/scsi_ioctl.h

Source group: `group-003175-aef80ab8dbd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/scsi/scsi.h`

**Purpose**
- Exposes Linux SCSI protocol constants and basic structs to user space via glibc headers.
- Acts as a shared ABI vocabulary for command opcodes, status/sense values, device types, message codes, and select SCSI ioctls.

**Important symbols / configuration**
- Command opcodes: `READ_10`, `WRITE_10`, `INQUIRY`, `MODE_SENSE`, `SG`-relevant CDB operation codes.
- Result decoding: `GOOD`, `CHECK_CONDITION`, `STATUS_MASK`; sense keys like `NOT_READY`, `ILLEGAL_REQUEST`.
- Peripheral types: `TYPE_DISK`, `TYPE_ROM`, `TYPE_MEDIUM_CHANGER`, etc.
- Legacy mode-select payload: `struct ccs_modesel_head`.
- SCSI ioctls: `SCSI_IOCTL_GET_IDLUN`, `SCSI_IOCTL_TAGGED_ENABLE`, `SCSI_IOCTL_PROBE_HOST`, etc.

**Dependencies**
- Only `<features.h>`; otherwise macro/struct definitions are self-contained.

**Integration role**
- Low-level apps/libraries using `/dev/sg*` or block-device ioctls use these constants to build CDBs and interpret results.
- Pairs with `scsi_ioctl.h` and `sg.h` for complete user-space SCSI control.

**Risks / caveats**
- Legacy-heavy namespace (SCSI-1/2 era symbols) can encourage outdated behavior if used without modern SPC/SBC docs.
- Numeric ioctl/opcode ABI must match kernel expectations exactly; any divergence breaks interoperability.

**Study notes**
- Treat this as an ABI mirror, not policy logic.
- Cross-check command semantics in current SCSI standards/kernel docs before issuing raw commands.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/scsi/scsi_ioctl.h`

**Purpose**
- Defines classic SCSI ioctl command numbers for simple device control paths.

**Important symbols / configuration**
- Core ioctl IDs: `SCSI_IOCTL_SEND_COMMAND`, `SCSI_IOCTL_TEST_UNIT_READY`, `SCSI_IOCTL_SYNC`, `SCSI_IOCTL_START_UNIT`, `SCSI_IOCTL_STOP_UNIT`.
- Media lock controls: `SCSI_IOCTL_DOORLOCK` (`0x5380`), `SCSI_IOCTL_DOORUNLOCK` (`0x5381`).

**Dependencies**
- No includes; pure macro definitions.

**Integration role**
- Minimal ioctl layer used by user-space tooling for basic unit-ready/start-stop/eject-lock operations.
- Complements richer `SG_IO`-based flows in `sg.h`.

**Risks / caveats**
- Very old interface; capabilities and behavior depend on driver support.
- Limited structure/typing compared to `sg_io_hdr_t` path; easier to misuse and harder to get rich error detail.

**Study notes**
- Prefer `SG_IO` for robust command transport and sense handling when available.
- Keep these for compatibility and simple control actions.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/scsi/sg.h`

**Purpose**
- Main user-space ABI for Linux SCSI Generic (SG) driver, especially SG 3.x interface.
- Defines command submission structure, flags, request metadata, and SG-specific ioctls.

**Important symbols / configuration**
- Data structures:
- `sg_iovec_t`: scatter-gather segment descriptor.
- `sg_io_hdr_t`: central request/response envelope for `SG_IO`.
- `sg_scsi_id`, `sg_req_info_t`: topology/request state introspection.
- Transfer direction constants: `SG_DXFER_NONE`, `SG_DXFER_TO_DEV`, `SG_DXFER_FROM_DEV`, `SG_DXFER_TO_FROM_DEV`.
- Behavior flags: `SG_FLAG_DIRECT_IO`, `SG_FLAG_LUN_INHIBIT`, `SG_FLAG_NO_DXFER`.
- Result info bits: `SG_INFO_OK_MASK`, `SG_INFO_DIRECT_IO_MASK`, `SG_INFO_MIXED_IO`.
- Key ioctls: `SG_IO`, `SG_GET_SCSI_ID`, `SG_GET_NUM_WAITING`, `SG_SCSI_RESET`, timeout/queue controls.
- Legacy compatibility block: `struct sg_header` and older SG 2.x ioctls retained.

**Dependencies**
- `<features.h>`, `<stddef.h>` (`size_t`); otherwise header is mostly standalone.
- Implicit ecosystem dependency on kernel SG driver ABI and SCSI status codes (`<scsi/scsi.h>` mentions).

**Integration role**
- Primary boundary between user processes and kernel SG driver for raw/pass-through SCSI commands.
- Used by diagnostics, storage utilities, tape/changer tooling, and low-level management software.

**Risks / caveats**
- ABI is sensitive: incorrect `cmd_len`, buffer pointers, direction flags, or timeout can cause failed I/O or device-side effects.
- Contains legacy/compat sections that can confuse new code paths.
- Notable header inconsistency: typedef alias uses `struct sg_io_vec` (`typedef struct sg_io_vec Sg_io_vec;`) while defined struct is `sg_iovec`; likely historical typo/compat artifact.
- `SG_DEFAULT_TIMEOUT (60*HZ)` relies on `HZ` visibility; can be problematic in pure user-space compilation contexts unless provided via other headers/toolchain context.

**Study notes**
- For modern usage, center on `sg_io_hdr_t + SG_IO`; treat `sg_header` as compatibility only.
- Validate alignment and buffer lifetime carefully, especially with direct I/O and scatter-gather.
- Map `status/host_status/driver_status/sense` together for correct error interpretation.

