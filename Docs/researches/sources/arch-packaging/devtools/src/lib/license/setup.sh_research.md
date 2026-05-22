# Research: `sources/arch-packaging/devtools/src/lib/license/setup.sh`

## Purpose
`pkgctl_license_setup` bootstraps REUSE-related licensing files for Arch packaging repos by reading `PKGBUILD` metadata and generating:
- `LICENSE` with Arch-specific 0BSD text.
- `LICENSES/0BSD.txt` symlink.
- `REUSE.toml` with default annotations and optional `.patch` annotations.

It can optionally run `pkgctl_license_check` afterward as post-setup validation.

## Important Symbols and Config
- `DEVTOOLS_INCLUDE_LICENSE_SETUP_SH`: include guard.
- `_DEVTOOLS_LIBRARY_DIR`: shared devtools library/data path.
- `pkgctl_license_setup_usage()`: CLI help.
- `pkgctl_license_setup()`: argument parsing (`--force`, `--no-check`) and orchestration over target paths.
- `license_setup(path, force)`: per-directory workflow.
- `license_file_setup(pkgbase, force)`: writes/verifies `LICENSE`, maintains `LICENSES/0BSD.txt` symlink.
- `reuse_default_annotations()`: baseline `REUSE.toml` content for common packaging files.
- `reuse_setup(pkgbase, force, licenses...)`: writes `REUSE.toml`, infers patch annotation licenses, runs `reuse download --all` when safe.
- `is_valid_license(name)`: validates SPDX identifier against `reuse supported-licenses`.
- `patch_annotations(...)`: appends `[[annotations]]` TOML block for patch files.

## Dependencies
- Internal: `common.sh` and `lib/license/check.sh` (post-setup checks and shared helpers).
- System scripts: `/usr/share/makepkg/util/message.sh` for user-visible status/warnings.
- External tools: `reuse` CLI (`supported-licenses`, `download`), shell utilities (`awk`, `grep`, `basename`, `ln`, `mkdir`).
- Package metadata: sources `./PKGBUILD` directly to read `pkgbase`, `pkgname`, `license` array.

## Integration Role
- Primary automation path for maintainers to make package repos REUSE-ready.
- Delegates validation to `pkgctl_license_check`, coupling setup and enforcement into one flow.
- Designed for batch operation across multiple package directories with partial success tracking (`checks[]`, `exit_code`).

## Risks and Edge Cases
- Sourcing `PKGBUILD` executes shell code; malformed or side-effecting PKGBUILD content can impact runtime.
- Patch license inference is conservative: multiple licenses or complex SPDX expressions trigger TODO placeholders and warning failure.
- Function may return nonzero after writing partial outputs (e.g., warning during patch inference), leaving repo half-configured.
- Uses `echo -e` in `patch_annotations`; escape-sensitive content could render unexpectedly.
- CLI requires `reuse` but does not independently preflight all secondary commands used by downstream check.
- Output includes a Unicode radar symbol in status line (`📡`), which may render poorly in limited locales.

## Study Notes
- The script favors safe ambiguity handling over guessing patch license metadata.
- `--force` is central to idempotent regeneration when files already exist.
- Default annotation patterns codify Arch packaging file conventions and can serve as policy reference for similar tooling.
