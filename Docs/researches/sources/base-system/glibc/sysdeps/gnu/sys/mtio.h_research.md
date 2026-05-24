# Research: sources/base-system/glibc/sysdeps/gnu/sys/mtio.h

Source group: `group-002694-e143f74d4d2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/gnu/sys/mtio.h`

### Purpose
Defines the user-space ABI for magnetic tape `ioctl` operations in glibc: command payload structs, op/status constants, and ioctl numbers (`MTIOCTOP`, `MTIOCGET`, `MTIOCPOS`, config ioctls). It is a compatibility-facing interface layer, not driver logic.

### Important Symbols / Configuration
- Command structs:
  - `struct mtop`: operation code + repeat count for `MTIOCTOP`.
  - `struct mtget`: device status snapshot (`mt_type`, `mt_resid`, `mt_gstat`, etc.).
  - `struct mtpos`: current block number.
  - `struct mtconfiginfo`: runtime config (legacy QIC-02 oriented fields + capability bitfields).
- Operation codes (`mt_op`):
  - Core motion/media ops: `MTFSF`, `MTBSF`, `MTFSR`, `MTBSR`, `MTWEOF`, `MTREW`, `MTEOM`, `MTERASE`, etc.
  - Device controls: `MTLOCK`, `MTUNLOCK`, `MTLOAD`, `MTUNLOAD`, `MTCOMPRESSION`, `MTSETDRVBUFFER`.
- Status helpers:
  - Generic status bit macros over `mt_gstat`: `GMT_EOF`, `GMT_BOT`, `GMT_EOT`, `GMT_ONLINE`, `GMT_WR_PROT`, etc.
- SCSI/driver option bitfields:
  - `MT_ST_*` masks/shifts/options for block size, density, soft errors, and `MTSETDRVBUFFER` behaviors.
- Default device path:
  - `DEFTAPE` defaults to `"/dev/tape"` unless overridden.

### Dependencies
- Includes `sys/types.h` and `sys/ioctl.h`.
- Uses `_IOR/_IOW` ioctl encoding macros.
- Uses `__daddr_t` and Hurd-specific `_IOT_*` type descriptors.

### Integration Role
- Shared contract between user programs (`mt`, backup/archive tools, tape utilities) and kernel tape drivers.
- Bridges portable user-space code to driver-specific capabilities via common opcodes and status bits.
- The `MT_TAPE_INFO` table offers optional type-id-to-string mapping for diagnostics/UI.

### Risks / Caveats
- Driver support is explicitly non-uniform; many opcodes/constants are conditional in practice.
- Several fields are documented as device-dependent or uncertain (`mt_resid` semantics).
- Heavy legacy surface (QIC, old drive IDs) may mislead modern implementations.
- `_IOT_mtconfiginfo` is marked `/* XXX wrong */`, indicating potential Hurd ioctl type-description mismatch.
- Bitmask misuse risk: callers must separate option selector bits from value payload bits correctly.

### Study Notes
- Treat this header as ABI definitions: values and layout stability matter more than style.
- When analyzing tape behavior, cross-check with kernel `mtio` headers/driver docs for real support matrix.
- Focus first on `mtop` + `MTIOCTOP` workflow, then `mtget/mt_gstat` interpretation, then SCSI option packing (`MT_ST_*`).

