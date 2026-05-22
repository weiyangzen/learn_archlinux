# Research: sources/arch-packaging/mkinitcpio/test/cases/mkinitcpio.bats

## Purpose
End-to-end Bats suite for `mkinitcpio` and `lsinitcpio` command flows: reproducibility, UKI assembly modes, cmdline/splash embedding semantics, early CPIO behavior, compression matrix generation, preset variable precedence, module root override, and extra file inclusion.

## Important symbols and config
- Reproducibility checks:
  - Builds two initramfs images with same config (`HOOKS=(base)`) and `cmp`s outputs.
  - Builds two UKIs (`--no-ukify`) and checks hash + byte equality.
- UKI validation helper `__validate_uki(mode, ...)`:
  - Creates synthetic kernel/uname/osrel/cmdline/splash inputs.
  - Invokes `./mkinitcpio ... --uki ...` with either ukify or objcopy path.
  - Extracts `.linux/.initrd/.uname/.osrel/.cmdline/.splash` sections via `objcopy --dump-section` and compares with source files.
- UKI feature tests:
  - `--no-cmdline` omits `.cmdline` section.
  - `--cmdline` directory input concatenates ordered fragments as expected.
- Early CPIO tests:
  - Hook writes into `EARLYROOT`; output must include success message.
  - With compressed artifacts under `BUILDROOT`, validates `.zst` relocation into early cpio and corresponding absence/presence in main cpio.
- Compression matrix image generation:
  - `__gen_test_initcpio` exercised across `zstd/gzip/bzip2/lzma/xz/lzop/lz4/cat`.
- Preset behavior:
  - `ALL_cmdline`, `ALL_splash`, per-preset cmdline overrides, and interaction with `*_options`.
  - `ALL_kerneldest` and per-preset `*_kerneldest` override logic tested via mini shell scripts.
- Additional flags:
  - `--moduleroot` path remapping validation.
  - `--include`/`-I src:dest` addfiles semantics.

## Dependencies
- Bats libs plus helper loader `../helpers/common`.
- Runtime tools: `objcopy`, `objdump`, `sha256sum`, `cmp`, `dd`, `grep`, `ln`, `mktemp`.
- Optional `ukify` binary for ukify-mode test.
- Kernel modules at `/lib/modules/$(uname -r)` for most image/UKI build tests.
- UKI fixture asset: `test/fixtures/uki/splash.bmp`.

## Integration role
- Primary integration confidence layer for CLI-level mkinitcpio behavior and artifact composition.
- Verifies fidelity of section-level UKI payload embedding, not just file existence.
- Captures preset parsing precedence rules that downstream packagers/users depend on.

## Risks and edge observations
- Heavy environment dependence (local kernel modules, tool availability) can cause frequent skips.
- Some preset tests validate behavior through hand-written script mimicry rather than invoking full preset pipeline for kerneldest export.
- Reproducibility assertions rely on stable host/toolchain behavior; upstream tool updates may require expectation adjustments.

## Study notes
- The cmdline section intentionally ends with `" \n\0"`; tests encode that exact formatting contract.
- The early CPIO relocation test is important for compressed microcode/firmware handling expectations.
- The preset/options interaction test confirms preset-level cmdline/splash variables are still honored when options include `-c` overrides.
