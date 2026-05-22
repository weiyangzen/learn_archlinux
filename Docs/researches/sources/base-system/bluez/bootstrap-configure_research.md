# Research: sources/base-system/bluez/bootstrap-configure

## Purpose
Developer convenience wrapper: cleans previous configure state, re-bootstrap buildsystem, then runs `configure` with an aggressive feature/debug profile.

## Important symbols/config
- If `config.status` exists, runs `make maintainer-clean`.
- Calls `./bootstrap` then `./configure` with many flags, including:
- maintainer/debug/sanitizers/PIE enabled.
- tools/manpages/testing/experimental/deprecated/logger/mesh/btpclient/admin/library/external-plugins enabled.
- `--disable-datafiles` by default.
- Standard FHS install prefixes (`/usr`, `/etc`, `/var`).
- Passes through extra CLI args via `$*`.

## Dependencies
- Depends on bootstrap toolchain and all optional dependencies for enabled features.
- Closely aligned with contributor workflow in `HACKING`.

## Integration role
Standardized “full developer build” configuration path for local hacking and CI-like validation.

## Risks
- Broad enablement increases dependency burden and can fail on minimal systems.
- `--disable-datafiles` may surprise users expecting installable service/config assets.

## Study notes
Use this script for maximum feature coverage while developing, not for production packaging defaults.
