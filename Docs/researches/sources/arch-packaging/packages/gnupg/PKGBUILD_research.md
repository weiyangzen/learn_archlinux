# Research: sources/arch-packaging/packages/gnupg/PKGBUILD

## Purpose
Primary Arch build recipe for gnupg: source acquisition, patch application, configure/build/test/package/install layout.

## Important Symbols/Config
- VCS source: signed git tag `gnupg-2.4.9`.
- `prepare()` applies all `*.patch` entries in source order via `patch -Np1`.
- Splits upstream `COPYING.other` into individual license text files for installation.
- Build flags include `--enable-g13`, `--enable-large-secmem`, and explicit filesystem prefixes.
- `check()` runs full `make check` upstream tests.
- `package()` installs binaries, manpage `keyboxd.8`, license files, symlinks `gpg2`/`gpgv2`, and user/systemd unit topology.
- Socket handling logic installs `@` templates into system scope and user sockets into user scope with `sockets.target.wants` symlinks.

## Dependencies
- Heavy runtime deps: crypto libs (`libgcrypt`, `libksba`, `gnutls`), ipc/thread libs (`libassuan`, `npth`), database (`sqlite`), UI (`pinentry`).
- Build/test deps include `git`, `readline`, `openssh`, graphics/doc tools.

## Integration Role
Defines final Arch package behavior, including downstream policy hardening and systemd integration choices.

## Risks
- Large local patchset increases rebase/merge debt on upstream updates.
- Any patch failure in `prepare()` blocks build.
- `make check` may be flaky across environments; test gating can affect CI stability.

## Study Notes
- Central coordination file for all other listed artifacts.
- Patch ordering is semantically important (later compliance patches depend on earlier refactors).
