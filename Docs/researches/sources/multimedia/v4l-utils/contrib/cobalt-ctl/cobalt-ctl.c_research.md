# Research: sources/multimedia/v4l-utils/contrib/cobalt-ctl/cobalt-ctl.c

Source group: `group-026245-b5af9273b0ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/contrib/cobalt-ctl/cobalt-ctl.c`

**Purpose**
- CLI utility for Cisco Cobalt card NOR flash maintenance: scan MTD devices, show flash info, read flash ranges to file, and write firmware from S-record `.flash` files.

**Important symbols/configuration**
- Flash/layout constants: `COBALT_FLASH_SIZE` (64 MiB), `SIZEOF_PAGE` (0xC00000), `PAGE0_OFFSET` (factory), `PAGE1_OFFSET` (default write/read page), `DEFAULT_READ_SIZE/OFFSET`.
- Safety gate for writes: `allow_factory_write` toggles minimum write offset (`PAGE0_OFFSET` vs `PAGE1_OFFSET`).
- Write granularity control: `-m/--multiple` clamped to `2..64` bytes.
- Core functions:
- `scan_for_mtd_devices()` discovers cards via `/sys/bus/pci/drivers/cobalt/`.
- `get_mtd_device()` maps sysfs `mtd_master` to `/dev/mtdX`.
- `show_flash_info()` via `MEMGETINFO`.
- `read_flash()` reads by `st_blksize`.
- `write_flash()` parses S-record, erases used blocks, writes, then verifies byte chunks.

**Dependencies**
- Linux MTD userspace ABI: `<mtd/mtd-abi.h>`, `MEMGETINFO`, `MEMERASE`.
- Sysfs layout for Cobalt PCI/video/MTD discovery.
- Local parser: `s_record_to_bin()` from `s-record.c`.
- POSIX file/dir/ioctl/stat APIs and GNU `error()`.

**Integration role**
- Front-end orchestration layer: CLI parsing + device discovery + policy checks + low-level flash operations.
- Delegates image decoding to `s-record.c`, then applies erase/write/verify policy against MTD device.

**Risks / weaknesses**
- Several I/O calls ignore return values (`lseek`, `write`, some `read` paths), reducing robustness.
- `if (fd > 0) close(fd);` misses valid `fd == 0` case in multiple functions.
- `get_srecord_file()` may assign uninitialized `buffer` to `*srecord` on allocation failure path.
- Hardcoded sysfs paths and fixed small path buffers (`char[256]`, `char[20]`) can be brittle.
- No explicit checksum validation in this file (depends entirely on parser behavior).
- High-stakes operation: bad image or parser bug can corrupt flash despite offset guards.

**Study notes**
- Verify intended Cobalt flash partition/page model against driver docs.
- Trace expected `.flash` S-record variant and whether factory-region protection policy matches deployment workflow.
- Review error-handling consistency before operational use in recovery scenarios.

---

## FILE: `sources/multimedia/v4l-utils/contrib/cobalt-ctl/meson.build`

**Purpose**
- Build definition for `cobalt-ctl` helper tool.

**Important symbols/configuration**
- Source set: `cobalt-ctl.c`, `s-record.c`.
- Target: `executable('cobalt-ctl', ...)`.
- Include dependency: `v4l2_utils_incdir`.

**Dependencies**
- Meson build system and whatever provides `v4l2_utils_incdir` in parent project.

**Integration role**
- Minimal glue to compile the standalone flash utility as part of `v4l-utils` contrib tools.

**Risks / weaknesses**
- No explicit conditional checks here for platform-specific MTD headers; portability constraints are implicit.

**Study notes**
- Confirm parent Meson files gate this target on Linux/MTD availability.

---

## FILE: `sources/multimedia/v4l-utils/contrib/cobalt-ctl/s-record.c`

**Purpose**
- Converts Motorola S-record text input into a binary flash image buffer at absolute offsets.

**Important symbols/configuration**
- Record tags: `S0..S3` constants; implementation effectively handles `S0` and `S3`.
- Helpers:
- `digit_to_val`, `char_to_val` for hex decoding.
- `str_to_char` for hex-string-to-bytes copy.
- Main API: `s_record_to_bin(file_buffer, flash_buffer, file_size, flash_size)`.

**Dependencies**
- Standard C/POSIX runtime only; exported via `s-record.h`.
- Consumed by `write_flash()` in `cobalt-ctl.c`.

**Integration role**
- Data-plane decoder: transforms firmware file bytes into memory image used for erase-region detection and write/verify loops.

**Risks / weaknesses**
- DOS/Unix newline detection uses `strstr(sline + 2, "S") - 2` without null check; malformed input can crash.
- No checksum verification of S-record lines.
- Supports limited record types (primarily `S3` payload addressing), rejects others.
- Line-length/payload calculations are tightly coupled to assumptions; malformed lines may cause parsing errors.

**Study notes**
- Confirm all vendor `.flash` files are strictly `S3`-addressed and newline format assumptions hold.
- Add checksum and structural validation if this tool is used beyond controlled manufacturing images.

---

## FILE: `sources/multimedia/v4l-utils/contrib/cobalt-ctl/s-record.h`

**Purpose**
- Header exporting S-record conversion function.

**Important symbols/configuration**
- Declaration:
- `int s_record_to_bin(char *file_buffer, unsigned char *flash_buffer, int file_size, int flash_size);`
- Include guard `S_RECORD_H`.

**Dependencies**
- Paired directly with `s-record.c`; included by `cobalt-ctl.c`.

**Integration role**
- Narrow interface boundary between CLI/flash logic and S-record decoding.

**Risks / weaknesses**
- API uses mutable pointers and `int` sizes (not `size_t`), which can limit type safety on very large buffers.

**Study notes**
- If hardening, consider const-correctness (`const char *file_buffer`) and wider size types.

