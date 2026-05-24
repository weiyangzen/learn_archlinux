# Research: sources/base-system/coreutils/scripts/autotools-install

Source group: `group-001153-3fd5ebd09416`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/coreutils/scripts/autotools-install`

**Purpose**
- Bootstraps a local GNU autotools toolchain (m4, autoconf, automake, libtool, gettext, pkg-config) for building coreutils from git when distro-provided tools are too old.
- Installs everything under a user-provided absolute `--prefix`, intended for non-root per-user environments.

**Important symbols / configuration**
- `VERSION='2017-09-19 07:31'` indicates this script snapshot is old.
- `MAKE=${MAKE-make}` allows overriding vendor `make`.
- `tarballs` hardcodes exact source URLs and versions.
- CLI options:
  - `--prefix=PREFIX` (required, must be absolute, must not be system bin dirs)
  - `--skip-check` (skips `make check`)
  - `--help`
- Safety/flow controls:
  - `set -e`
  - Refuses root (`id -u != 0`)
  - Builds in `.build-auto-tools`
- `get_sources()`:
  - Detects supported wget cache flags.
  - Downloads tarballs and optional `.sig`.
  - Attempts GPG verification with fixed trusted key IDs.
  - On verify failure, only logs info and continues.

**Dependencies**
- Required tools: `sh`, `wget`, `gpg`, `gzip`, `tar`, `make`, compiler toolchain, standard Unix utilities (`id`, `expr`, `basename`, `date`).
- Network access to GNU/Freedesktop mirrors.
- Uses downloaded source package `./configure && make && make check && make install`.

**Integration role**
- Auxiliary developer bootstrap script in `coreutils/scripts`, not core runtime logic.
- Helps create a deterministic-ish local build environment before running coreutils autotools bootstrap/build steps.
- Exports `PATH=$prefix/bin:$PATH` so newly built tools are used for subsequent packages in the same run.

**Risks / limitations**
- Very old pinned package versions and key assumptions may fail on modern systems.
- Signature verification is non-blocking (`|| echo ...`), so integrity failures do not stop execution.
- Uses `--trust-model=always` plus embedded trusted keys; trust handling is rigid and dated.
- No checksum fallback; if signatures are unavailable/invalid, script still proceeds.
- Quoting is minimal in several places (`$prefix`, `$pkg`, `$dir`), which is fragile with spaces.
- Writes build logs to `makerr-*` files but does not surface failures beyond `set -e` abort.
- Hardcoded `PKG_CONFIG_PATH` suggestion includes `/usr/lib/pkgconfig`, which may differ by distro/multiarch layout.

**Study notes**
- This is a historical convenience script, useful to understand legacy bootstrap expectations in GNU projects.
- For modern usage, verify current upstream versions/keys and tighten verification to fail closed.
- If analyzing reproducibility/security posture, this script is a clear candidate for modernization.

