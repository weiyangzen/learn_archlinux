# Research: sources/base-system/btrfs-progs/libbtrfs/ioctl.h

## Purpose
Defines Btrfs ioctl UAPI types, constants, command numbers, and capability/compat helper declarations used by userspace tools and libbtrfs.

## Important Symbols / Config
- Base ioctl constants:
- `BTRFS_IOCTL_MAGIC`, name/path limits, UUID/FSID sizes.
- Core argument structs:
- Volume/subvolume args (`btrfs_ioctl_vol_args`, `_v2`), search args (`btrfs_ioctl_search_args`, `_v2`), scrub/balance/quota/send/dev-replace/fs-info/dev-info and many specialized structs.
- Send-related flags and args:
- `BTRFS_SEND_FLAG_*` (`NO_FILE_DATA`, `OMIT_*`, `VERSION`, `COMPRESSED`), `BTRFS_SEND_FLAG_MASK`, `struct btrfs_ioctl_send_args`.
- Encoded I/O API:
- `struct btrfs_ioctl_encoded_io_args`, compression/encryption enum values.
- Ioctl op definitions:
- `BTRFS_IOC_*` macros mapping command numbers to typed payloads, including compatibility variants (`*_32`, `*_64`).
- Kernel error-code mapping helper:
- `enum btrfs_err_code` + `btrfs_err_str(...)`.

## Dependencies
- Kernel headers: `<asm/types.h>`, `<linux/ioctl.h>`.
- Standard `<stddef.h>` and implied `struct iovec` consumer context.

## Integration Role
Provides ioctl wire format used by operational code such as `send-utils.c` (`BTRFS_IOC_TREE_SEARCH`, `BTRFS_IOC_INO_LOOKUP`) and any code interacting with kernel Btrfs control plane.

## Risks
- Structure packing/field width must match kernel expectations exactly; 32/64-bit compatibility paths are easy to misuse.
- Some flags/ioctls are marked obsolete or behavior-changed by kernel version; stale caller assumptions can break runtime behavior.
- `encoded_io` intentionally bypasses page cache and requires privilege; misuse can produce hard-to-debug data issues.

## Study Notes
- Read by functional families: subvol/snapshot lifecycle, search/lookup, maintenance (scrub/balance/quota), send/receive, encoded I/O.
- Compatibility marker macros (`*_COMPAT_DEFINED`) indicate dual ioctl-number acceptance across ABI variants.
