# Research: sources/base-system/systemd/mkosi/mkosi.images/minimal-base/mkosi.postinst

Source group: `group-008522-f0ff4d6befde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.images/minimal-base/mkosi.conf`

**Purpose**
- Defines a very small, non-bootable mkosi image profile (`minimal-base`) for systemd-related build/test workflows.

**Important symbols / configuration**
- `[Output] Format=directory`: emits a plain directory tree instead of disk image formats.
- `[Build] Environment=SYSTEMD_REQUIRED_DEPS_ONLY=1`: injects an env var to constrain build-time/systemd dependency scope.
- `[Content]`
  - `Bootable=no`: explicitly not intended to boot.
  - `Locale=C.UTF-8`: deterministic UTF-8 locale.
  - `WithDocs=no`: strips documentation.
  - `CleanPackageMetadata=yes`: reduces package-manager metadata residue.
- `Packages=` includes only `bash`, `grep`, `socat`, `util-linux`.
- `[Include] Include=%D/mkosi/mkosi.sanitizers`: pulls shared sanitizer-related mkosi settings from repo defaults.

**Dependencies**
- mkosi config schema/runner.
- Base distro package repos providing listed packages.
- External include file: `%D/mkosi/mkosi.sanitizers`.

**Integration role**
- Acts as a minimal foundational image definition likely reused in tests/CI where full boot and full package set are unnecessary.
- The include suggests alignment with broader sanitizer/test infrastructure.

**Risks / caveats**
- Very small package set may cause hidden test coupling failures if scripts assume additional tools.
- `SYSTEMD_REQUIRED_DEPS_ONLY=1` behavior depends on consumers honoring the env var.
- External include file creates implicit behavior not visible in this file alone.

**Study notes**
- Inspect `mkosi.sanitizers` to understand effective merged configuration.
- Trace where this profile is invoked (CI jobs, test harnesses, scripts) to map constraints vs expectations.

---

### `sources/base-system/systemd/mkosi/mkosi.images/minimal-base/mkosi.postinst`

**Purpose**
- Post-install hook that patches the minimal image rootfs for test/container use, not real boot operation.

**Important symbols / behavior**
- `set -e`: fail fast on command errors.
- Creates `$BUILDROOT/sbin/init` dummy script:
  - Prints a message.
  - Runs `ip link`.
- Comment explains avoiding `mkosi.extra` due to historical `cp` + `/usr/sbin` symlink handling issues before coreutils 9.5.
- Ensures `/etc/os-release` symlink exists if missing:
  - `../usr/lib/os-release` target.
- Conditionally copies `$BUILDDIR/test-fdstore` to `$BUILDROOT/usr/bin/test-fdstore` if executable.

**Dependencies**
- Runtime tools in build env: `bash`, `mkdir`, `rm`, `cat`, `chmod`, `ln`, `cp`.
- mkosi-provided env vars: `BUILDROOT`, `BUILDDIR`.
- Optional artifact: `test-fdstore` binary.
- `ip` command availability at runtime of dummy init (typically from `iproute2`; not installed by the shown package list, so this may come transitively or may fail when executed).

**Integration role**
- Bridges a stripped image to expected test semantics:
  - Provides a predictable `init` path.
  - Normalizes `os-release` presence for distro/tool compatibility.
  - Injects `test-fdstore` helper for minimal container scenarios.

**Risks / caveats**
- Dummy `init` is non-production and intentionally fake; accidental reuse outside tests could be misleading.
- `ip link` in dummy init can fail if `ip` is unavailable.
- Conditional `test-fdstore` copy can introduce non-determinism across builds depending on whether artifact exists.
- Symlink fix for `/etc/os-release` assumes relative path layout remains stable.

**Study notes**
- Verify where/when dummy `init` is executed (if ever) in this image pipeline.
- Confirm provenance/build step for `test-fdstore` to understand optional-path behavior.
- Check whether image consumers require strict reproducibility; if so, optional copy may need explicit gating or logging.

