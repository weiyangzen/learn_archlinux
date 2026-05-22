# Research: sources/arch-packaging/mkinitcpio/test/cases/functions.bats

## Purpose
Comprehensive Bats coverage for core shell library behaviors in `functions`, including compression detection, kernel version extraction, buildroot initialization, file staging utilities, and symbol-to-module resolution helpers.

## Important symbols and config
- `setup() { source "functions"; }`: loads primary function library under test.
- Compression/kver surface:
  - `detect_compression` tested for `bzip2`, `gzip`, `lz4` (modern + legacy), `lzma`, `lzop`, `xz`, `zstd`, uncompressed (`cat`), zboot wrappers, and offset probing.
  - `kver_x86` and custom `kver_zimage()` wrapper around `_zboot_cat` validate version extraction from compressed kernel images.
- Decompression fixture sweep:
  - `decompress_cat ARM zImage` iterates `test/fixtures/arm-zimage/*.zimage.bin`, compares decoded payload to reference `image.bin`, and asserts stderr expectations.
- Buildroot behavior:
  - `initialize_buildroot` success and permission-failure cases (unwritable parent/working directory).
- File staging APIs:
  - `add_file` variants: normal copy, explicit target path, mode override, symlink parent handling, directory target semantics, stdin handling.
  - `add_binary` warnings for missing interpreter and mode override semantics.
  - `add_full_dir` recursive copy and glob-filter behavior.
- Module symbol helpers:
  - `find_module_from_symbol`, `add_all_modules_from_symbol`, `add_checked_modules_from_symbol` with autodetect cache permutations.

## Dependencies
- Bats libs: `bats-assert`, `bats-support` and helper loader `../helpers/common`.
- External binaries used conditionally: `lzop`, `dd`, `cmp`, `diff`, `find`, `realpath`, `stat`, `mktemp`.
- Runtime kernel module tree: `/lib/modules/$(uname -r)` for module-symbol tests.
- Test fixtures in `test/fixtures/arm-zimage`.

## Integration role
- This is the main unit/integration safety net for mkinitcpio’s reusable shell primitives.
- Bridges low-level function correctness to higher-level image assembly tests in `mkinitcpio.bats`.
- Encodes compatibility expectations for multiple compression formats and kernel container styles (including zboot payloads).

## Risks and edge observations
- Several tests are environment-gated (kernel modules presence, optional binaries), so CI coverage can vary by runner.
- Certain assertions are partial string matches; unexpected extra output may not fail tests unless specifically checked.
- Symlink/path tests are filesystem-behavior sensitive; cross-platform differences could affect portability.
- `add_file` stdin behavior intentionally rejects non-explicit stdin usage; this nuance is easy to regress.

## Study notes
- The lz4 test explicitly flags newer stream format warning semantics; this is a boot-compatibility signal, not just parser behavior.
- `add_checked_modules_from_symbol` illustrates the contract: include only autodetected modules when cache is populated, otherwise fallback to broad symbol scan.
- ARM zImage fixture loop is a high-value regression area for decompressor robustness and warning hygiene.
