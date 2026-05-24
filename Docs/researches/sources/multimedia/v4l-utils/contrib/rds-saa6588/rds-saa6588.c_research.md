# Research: sources/multimedia/v4l-utils/contrib/rds-saa6588/rds-saa6588.c

Source group: `group-026266-33643a10f8b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/contrib/rds-saa6588/meson.build`
- **Purpose**: Defines build rules for a small contrib utility binary `rds-saa6588`.
- **Important symbols/configuration**:
  - `rds_saa6588_sources = files('rds-saa6588.c')`
  - `executable('rds-saa6588', ..., include_directories : v4l2_utils_incdir)`
- **Dependencies**:
  - Build-time dependency on Meson.
  - Uses include path `v4l2_utils_incdir` (provided by parent project config).
- **Integration role**:
  - Wires this contrib tool into the `v4l-utils` build graph as a standalone executable.
  - No extra link args or feature flags here, so behavior mostly follows project defaults.
- **Risks / caveats**:
  - Assumes `v4l2_utils_incdir` is defined in outer scope; missing/renamed variable breaks configuration.
  - No conditional guarding for platform/kernel headers; portability is deferred to compile stage.
- **Study notes**:
  - Minimal Meson target; useful as a reference pattern for single-file contrib tools.

### `sources/multimedia/v4l-utils/contrib/rds-saa6588/rds-saa6588.c`
- **Purpose**: Polls a Philips SAA6588 RDS receiver over Linux I2C char device and decodes selected RDS groups into Program Service Name (`PSN`) and RadioText (`TXT`).
- **Important symbols/configuration**:
  - Globals: `int debug;`, `char rds_psn[9];`, `char rds_txt[65];`
  - Decoder entry: `static void rds_decode(int blkno, int b1, int b2)`
  - Device default: `"/dev/i2c-0"`, override via `-d`.
  - I2C slave set by `ioctl(f, I2C_SLAVE, 0x20 >> 1)` (7-bit address).
  - Loop reads 6 bytes per frame; block number from `no = b[0] >> 5`.
- **Dependencies**:
  - libc/POSIX: `open/read/ioctl/usleep/close/getopt`.
  - Linux kernel userspace headers: `linux/i2c.h`, `linux/i2c-dev.h`, `linux/types.h`.
- **Integration role**:
  - Standalone diagnostic/demo utility in `contrib`, not a shared library component.
  - Provides raw and decoded RDS output to stderr for hardware bring-up/debug.
- **Risks / caveats**:
  - `ioctl(I2C_SLAVE, ...)` return value is unchecked.
  - `rds_psn`/`rds_txt` are printed as C strings but not explicitly null-terminated after updates; global zero-init helps initially, but partial/overwritten content can produce stale text artifacts.
  - Busy infinite polling loop with fixed `usleep(10ms)`; no signal handling/clean shutdown path.
  - Uses hardcoded status-bit interpretation and group handling only for group `0` and `4`; other RDS groups ignored.
  - “no signal” log uses carriage return (`\r`) and can spam stderr.
- **Study notes**:
  - Decoder state is split across blocks via static locals (`group`, `spare`, `c1`, `c2`), matching RDS A/B/C/D block sequencing.
  - Block dedup logic (`lastno != no`) suppresses repeated block-number processing, likely to avoid duplicate decode on unchanged block index.
  - Good candidate for modernization: stronger error checks, explicit string termination, structured logging, and graceful termination.

