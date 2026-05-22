## Purpose
Primary Arch build recipe for BlueZ 5.86 (`pkgrel=6`) producing eight split packages covering daemon, utilities, legacy components, mesh, HID conversion helpers, CUPS backend, and OBEX.

## Important Symbols And Config
- Core package identity:
  - `pkgbase=bluez`
  - split `pkgname=(bluez bluez-utils bluez-libs bluez-cups bluez-deprecated-tools bluez-hid2hci bluez-mesh bluez-obex)`.
- Build inputs:
  - tarball + detached signature from kernel.org
  - local `bluetooth.modprobe`
  - three upstream commit patches for stdin and A2DP behavior regressions.
- `prepare()`:
  - removes vendored `ell/` (forces external `ell` usage).
  - applies three patches with rationale links in comments.
- `build()`:
  - configures with broad feature set (`--enable-mesh`, `--enable-midi`, `--enable-sixaxis`, `--enable-btpclient`, `--enable-hid2hci`, `--enable-experimental`, `--enable-external-ell`, `--enable-library --enable-deprecated`).
  - performs staged fake install (`DESTDIR="$srcdir/fakeinstall"`) then manually installs extra executable tools and manpages from `tools/` and `doc/`.
- `_install()` helper:
  - copies from fakeinstall into package roots while preserving fakeroot-tracked metadata and removing moved files.
- `check()`:
  - runs `make check || true` (test failures do not fail packaging).
- Split package functions:
  - `package_bluez`: daemon, dbus/systemd units, base config backups, modprobe and modules-load snippets.
  - `package_bluez-utils`: admin/debug tools, manpages, zsh completion, `provides/replaces` for `bluez-plugins`.
  - `package_bluez-deprecated-tools`: legacy CLI tools and docs.
  - `package_bluez-libs`: deprecated headers/libs/pkgconfig with `LGPL-2.1-only`.
  - `package_bluez-cups`: CUPS backend only.
  - `package_bluez-hid2hci`: udev rules and hid2hci manpage.
  - `package_bluez-mesh`: mesh daemon, configs, dbus/systemd integration.
  - `package_bluez-obex`: obex tools/daemon/units/dbus entries and final fakeinstall cleanup.

## Dependencies
- `makedepends`: `dbus`, `libical`, `systemd`, `alsa-lib`, `json-c`, `ell`, `python-docutils`, `python-pygments`, `cups`.
- Runtime deps are explicitly minimized per split package, reducing mandatory install footprint.
- External `ell` requirement is both a build-time and runtime dependency for mesh and `btpclient`.

## Integration Role
- Central integration hub between upstream BlueZ source, Arch policy, and system runtime behavior:
  - systemd service delivery (`bluetooth.service`, `bluetooth-mesh.service`, user `obex.service`).
  - D-Bus service and policy file installation.
  - kernel behavior tuning via modprobe and `modules-load.d`.
- Feeds `.SRCINFO` generation and binary package outputs consumed by the wider distribution.

## Risks
- `make check || true` masks regressions, especially relevant because mesh crypto checks already fail in comments.
- Patch carry risk: local patches can become stale when upstream updates or rewrites adjacent code paths.
- Manually copied `tools/` executables and manpages may drift from upstream install rules and silently miss new/renamed artifacts.
- Enabling experimental/deprecated features broadens surface area for runtime instability and maintenance burden.
- Typo in comment (`seperated`) is harmless but indicates minimal linting in comments.

## Study Notes
- For troubleshooting package content, inspect each `package_*` function first; file ownership is fully explicit there.
- For regressions in audio/stdin behavior, prioritize the three patch files and corresponding issue links in `prepare()`.
- When version bumping, verify:
  - patch applicability,
  - split file lists still exist upstream,
  - fakeinstall cleanup still empties residual directories.
