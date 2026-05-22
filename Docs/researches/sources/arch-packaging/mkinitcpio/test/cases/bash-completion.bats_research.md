# Research: sources/arch-packaging/mkinitcpio/test/cases/bash-completion.bats

## Purpose
This Bats test validates kernel version detection logic exposed through the bash completion script loader path (`./shell/mkinitcpio`). It is a focused regression check for `_detect_kver` behavior across CPU architecture patterns.

## Important symbols and config
- `shopt -s extglob`: enables extended glob syntax used in the architecture match expression.
- `setup()`: sources `./shell/mkinitcpio` (with `|| true` to avoid hard fail on source-time issues in the test harness).
- `@test "_detect_kver"`: single behavioral test.
- `arch="$(uname -m)"` and conditional `[[ "$arch" != @(i?86|x86_64) ]]`: branch for platforms where Linux banner prefix handling is expected.
- `__gen_test_kernel` (from `test/helpers/common`): generates a synthetic kernel binary/banner fixture.
- `run _detect_kver "$tmp_knl"` + `assert_output "6.0.9-arch1-1"`: expected normalized kernel release extraction.

## Dependencies
- Bats runtime and libraries: `bats-assert`, `bats-support`.
- Project helper loader: `../helpers/common`.
- Completion script under test: `./shell/mkinitcpio`.
- Host tool dependency: `uname` for architecture detection.

## Integration role
- Guards completion-time kernel introspection parity with main mkinitcpio logic.
- Protects architecture-sensitive parsing, especially non-x86 handling where `Linux version` banner prefix may be mandatory.
- Acts as a tiny smoke test ensuring completion script can be sourced in test context.

## Risks and edge observations
- Architecture branch only checks host `uname -m`; no matrixed architecture emulation here.
- Source guarded by `|| true` can mask source-time failures unless downstream assertions expose them.
- Single test case; malformed/unusual banner formats are not covered.

## Study notes
- Bash and zsh completion tests are intentionally symmetric in structure; they differ only in sourced script path.
- The hardcoded banner includes full build metadata but assertion intentionally targets only `KERNELRELEASE` token extraction.
