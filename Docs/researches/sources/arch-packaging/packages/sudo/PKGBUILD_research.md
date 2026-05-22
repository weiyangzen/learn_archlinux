# Research: sources/arch-packaging/packages/sudo/PKGBUILD

## Purpose
Primary Arch build recipe for compiling, testing, and packaging `sudo` with distro-specific defaults.

## Important symbols/config
- Core vars: `pkgname=sudo`, `_sudover=1.9.17p2`, `pkgrel=2`, `pkgver=${_sudover/p/.p}`
- Runtime deps: `glibc openssl pam libldap zlib`; package-time soname deps appended: `libcrypto.so`, `libssl.so`
- Sources: upstream tarball + detached signature + local PAM and systemd unit
- Trust: `validpgpkeys` pins upstream signer fingerprint
- `configure` flags enable PAM/SSSD/LDAP, tmpfiles integration, secure path, custom password prompt, and `--with-all-insults`
- Lifecycle functions:
  - `build()`: configure + make
  - `check()`: `make check`
  - `package()`: install, add service file, remove `sudoers.dist`, remove packaged `/run/sudo`, install PAM file and license

## Dependencies
- Build/runtime: GNU toolchain/autotools-produced build system, OpenSSL, PAM, LDAP stack.
- Packaging companions: `sudo.install`, `sudo.pam`, `sudo_logsrvd.service`, `.SRCINFO` synchronization.

## Integration role
Defines final distro behavior of sudo authentication, command path policy, and logsrvd service availability.

## Risks
- Security-sensitive package: misconfigured flags or dependency drift can affect privilege escalation safety.
- `check()` failures may be environment-sensitive; skipped tests would reduce assurance.
- Manual cleanup of `/run` paths assumes upstream install layout remains unchanged.

## Study notes
- Recipe intentionally prefers system-managed runtime dir via tmpfiles instead of shipping static `/run` directories.
- Keeping `_sudover` and `pkgver` mapping synchronized is central for release automation.
