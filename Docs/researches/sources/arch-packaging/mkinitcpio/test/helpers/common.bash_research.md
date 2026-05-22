# Research: sources/arch-packaging/mkinitcpio/test/helpers/common.bash

## Purpose
This Bash helper module supports `mkinitcpio` Bats tests by generating temporary fixture artifacts and utility checks. It focuses on synthetic images/kernels/initramfs payloads used to validate compression and kernel parsing behavior.

## Important Symbols and Config
- `__gen_test_image([compress_cmd...])`
  - Creates a tar stream containing a test file, pipes it through a provided compressor (default `cat`), and returns the temporary image path.
  - Uses `BATS_RUN_TMPDIR` and `mktemp`; installs `EXIT` traps for cleanup.
- `__gen_test_kernel(kernel_ver)`
  - Builds a dummy kernel blob with a specific layout and embeds kernel version text after a crafted offset region.
  - Uses `dd` and raw byte writes to control offsets (`0x20E` -> pointer to `0x210`).
- `__gen_test_zboot_kernel(kernel_ver, comp_type)`
  - Creates a synthetic zboot-like image with randomized zero-padded prefix, compressed version payload, and header fields (`zimg`, compression type, start/size offsets).
  - Supported `comp_type` mapping: `gzip`, `lz4`, `lzma`, `lzo` (`lzop`), `xzkern` (`xz --check=crc32`), `zstd22` (`zstd -T0`).
- `__gen_test_initcpio(compression)`
  - Writes a minimal `mkinitcpio.conf` with `HOOKS=(base)` and selected `COMPRESSION`, then runs local `./mkinitcpio` to produce an initramfs.
- `__check_binary(binary)`
  - Skips current Bats test if dependency binary is absent.
- `__gen_bmp()`
  - Emits a minimal BMP byte stream via `printf` for tests requiring image-like binary input.

## Dependencies
External commands used directly:
- Core utilities: `mktemp`, `rm`, `echo`, `cat`, `head`, `cksum`, `awk`, `stat`, `dd`, `printf`.
- Archive/compression: `bsdtar`, `gzip`, `lz4`, `lzma`, `lzop`, `xz`, `zstd`.
- Test framework integration: Bats variables (`BATS_RUN_TMPDIR`, `BATS_TEST_NAME`) and `skip` function.
- Project integration: expects executable `./mkinitcpio` in repository working directory.

## Integration Role
- Shared fixture provider for test suites under `sources/arch-packaging/mkinitcpio/test`.
- Encapsulates low-level binary fabrication so individual tests can focus on assertions rather than blob construction.
- Ensures test isolation through temporary per-test artifacts rooted in Bats temp directory.

## Risks and Edge Cases
- `trap ... EXIT` is set multiple times in several functions; later trap definitions can override earlier ones, which may leave some temp files uncleaned.
- `stat -c %s` is GNU-style; portability may break on BSD/macOS without GNU coreutils.
- Randomized prefix size in `__gen_test_zboot_kernel` introduces non-determinism in generated blobs (acceptable for format tests, but may complicate byte-for-byte expectations).
- Compression helper assumes compressors are installed and callable; missing binaries must be pre-guarded with `__check_binary` in callers.
- `__gen_test_initcpio` assumes invocation from repo root (relative `./mkinitcpio`).

## Study Notes
- Header-writing logic in `__gen_test_zboot_kernel` is the most format-sensitive section: it manually writes little-endian `start` and `size` fields with shell string slicing.
- `__gen_test_kernel` offset comments and byte writes imply these fixtures emulate specific kernel metadata lookup behavior; related parser tests should be reviewed alongside this helper.
- If extending compression coverage, update both case mapping and prerequisite checks in tests to keep failures actionable.
