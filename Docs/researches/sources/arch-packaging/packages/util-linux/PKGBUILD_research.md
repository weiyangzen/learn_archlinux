# Research: sources/arch-packaging/packages/util-linux/PKGBUILD

## Purpose
Primary Arch build recipe defining fetch, patch/prepare, compile, test, split-package install, and file ownership for util-linux.

## Important Symbols / Config
- Split packages: `pkgname=(util-linux util-linux-libs)` with shared `pkgbase=util-linux`.
- Source integrity:
  - Signed upstream git tag: `#tag=v${pkgver/rc/-rc}?signed`.
  - PGP trust anchor `validpgpkeys` for Karel Zak.
  - Static `sha256sums` for all local/remote sources.
- Build system:
  - Meson via `arch-meson` and `meson compile`.
  - Feature gates: disables `libuser`, `libutempter`, `ncurses` (enables `ncursesw`), `econf`; enables selected login utilities.
- `prepare()`:
  - Optional `_backports`/`_reverts` arrays support cherry-picks/reverts.
  - Edits `tools/git-version-gen` to clear dirty marker.
- `check()` runs upstream test harness `../util-linux/tests/run.sh --show-diff`.
- `package_util-linux()`:
  - Setsuid on `newgrp`, `chsh`, `chfn`.
  - Installs PAM policies, udev rule, rfkill units, sysusers config.
  - Moves runtime libs/headers/pkgconfig/python site-packages/man3 staging into temporary `util-linux-libs/` area for split packaging.
  - Injects `RuntimeDirectory=uuidd` into `uuidd.socket`.
- `package_util-linux-libs()`:
  - Installs shared libs, headers, Python bindings, man3 pages.
  - Declares ABI `provides` and compatibility `conflicts/replaces`.

## Dependencies
- Build-time: asciidoctor, meson, git, po4a, systemd, sqlite, python, etc.
- Runtime: broad core stack (`glibc`, `pam`, `libcap-ng`, `readline`, `shadow`, `systemd-libs`, etc.).
- Consumes local policy files (`*.pam`, `.rules`, `.service`, `.sysusers`).

## Integration Role
Defines how util-linux is transformed into Arch deliverables and how legacy package transitions (`rfkill`, `hardlink`, `libutil-linux`) are handled.

## Risks
- Split-package file moves are order-sensitive; path drift upstream could break packaging.
- Setuid binaries and PAM policy changes are security-critical.
- Sed patching of upstream files/socket units may fail if upstream format changes.
- Backport/revert arrays are currently empty; future population needs careful conflict handling.

## Study Notes
- The script is heavily integration-focused: packaging policy, security defaults, and compatibility transitions are as important as compilation.
- Python stdlib path is computed dynamically for portability across Python minor versions.
