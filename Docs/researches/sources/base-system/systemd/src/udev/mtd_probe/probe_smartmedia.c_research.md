# Research: sources/base-system/systemd/src/udev/mtd_probe/probe_smartmedia.c

Source group: `group-008876-61a669777c04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/udev/mtd_probe/mtd_probe.c`
- **Purpose:** CLI entrypoint for `mtd_probe`; parses args, opens an MTD device, fetches MTD metadata via `MEMGETINFO`, then delegates format detection to `probe_smart_media()`.
- **Important symbols/config:**
  - `arg_device`: single positional device path (`/dev/mtd[n]`).
  - `parse_argv()`: accepts only common `--help`/`--version` plus exactly one device argument.
  - `run()`: open with `O_RDONLY|O_CLOEXEC|O_NOCTTY`; `ioctl(..., MEMGETINFO, ...)`; calls `probe_smart_media`.
  - `DEFINE_MAIN_FUNCTION(run)`: hooks into systemd’s standard main wrapper.
- **Dependencies:** Linux MTD userspace API (`mtd/mtd-user.h`, `MEMGETINFO`), systemd shared helpers (`options`, logging, help/table utilities, fd cleanup macros).
- **Integration role:** Acts as the udev helper binary frontend; normalizes CLI/logging behavior and hands low-level media detection to probe logic.
- **Risks/edge cases:**
  - Any non-absent open error becomes warning + negative errno return.
  - Device-absent/empty is intentionally non-fatal (`0`), which can hide transient availability problems.
  - Only one probe path is currently invoked (`probe_smart_media`), so extensibility depends on adding more probes.
- **Study notes:** Good file for understanding systemd helper conventions (`OptionParser`, synthetic errno usage, cleanup macros, return-code semantics).

## `sources/base-system/systemd/src/udev/mtd_probe/mtd_probe.h`
- **Purpose:** Shared SmartMedia/FTL probe definitions and public probe API.
- **Important symbols/config:**
  - `struct sm_oob` (`_packed_`): SmartMedia OOB layout fields (`data_status`, `block_status`, LBA copies, ECC slots).
  - Constants:
    - `SM_SECTOR_SIZE` = 512
    - `SM_OOB_SIZE` = 16
    - `SM_MAX_ZONE_SIZE` = 1024
    - Small-page NAND support: `SM_SMALL_PAGE` = 256, `SM_SMALL_OOB_SIZE` = 8
  - API: `int probe_smart_media(int mtd_fd, mtd_info_t *info);`
- **Dependencies:** `mtd/mtd-user.h` for `mtd_info_t`; `shared-forward.h` for shared annotations/macros (e.g., `_packed_` support path).
- **Integration role:** Contract boundary between main helper and SmartMedia detection implementation.
- **Risks/edge cases:**
  - Packed struct layout is ABI-sensitive; compiler/arch assumptions matter.
  - Constants encode media assumptions; uncommon NAND geometries may not fit.
- **Study notes:** This header captures the on-flash metadata model expected by probe code; useful when validating legacy SmartMedia handling.

## `sources/base-system/systemd/src/udev/mtd_probe/probe_smartmedia.c`
- **Purpose:** Heuristic SmartMedia detection against an open NAND MTD device by scanning for a CIS signature.
- **Important symbols/config:**
  - `cis_signature[]`: 10-byte expected CIS prefix.
  - Validates `info->type == MTD_NANDFLASH`.
  - Accepts `writesize` of `512` or `256` only.
  - `spare_count` derived from total MiB (`1/2 -> 6`, `4 -> 12`, else `24`).
  - Scan loop reads 512-byte chunks across first `block_size * spare_count` bytes.
  - Signature check at offset `0` and `+SM_SMALL_PAGE` (for small-page packing).
  - Success output: `printf("MTD_FTL=smartmedia\n");`
- **Dependencies:** POSIX I/O (`lseek`, `read`), `memcmp`, systemd logging/oom helpers, constants from `mtd_probe.h`.
- **Integration role:** Detection backend that emits a key-value line intended for udev/property import workflows (format identification as SmartMedia FTL).
- **Risks/edge cases:**
  - `(void) lseek(...)` ignores seek failures.
  - Read success is only tested for exact 512 bytes; partial reads are treated as miss with no detailed diagnostics.
  - Heuristic relies on fixed geometry/CIS placement assumptions, so false negatives are possible on atypical or corrupted media.
  - `size_in_megs` coarse bucket logic may over/under-scan on unusual device sizes.
- **Study notes:** Core logic is intentionally narrow and conservative; useful to compare with other FTL/media probes to understand detection tradeoffs and why output is a simple environment-style tag.

