# Research: sources/arch-packaging/packages/openssh/PKGBUILD

## Purpose
Primary Arch build recipe for `openssh` (`10.3p1-1`): fetch, verify, patch config defaults, build, test, and package binaries/config/systemd units.

## Important symbols/config
- Core metadata: `pkgname=openssh`, `arch=(x86_64)`, split multi-license array.
- Source verification: upstream tarball + `.asc`, checksums (`sha256`, `b2`), and maintainer PGP key fingerprint.
- `prepare()`:
- Removes variable header line from upstream `ssh_config` and `sshd_config`.
- Prepends include directives for `/etc/ssh/{sshd_config.d,ssh_config.d}/*.conf`.
- Extracts multiple license snippets from upstream `LICENCE` into separate `*.txt` files.
- `build()` configure flags:
- Enables PAM, Kerberos, libedit, built-in security key support, SSL engine, Arch-specific paths (`/etc/ssh`, `/run`, `/usr/lib/ssh`).
- Disables lastlog and strip; bypasses zlib version check.
- `check()` runs `file-tests`, `interop-tests`, and `unit` (explicit note that `t-exec` is unsuitable in Arch build env).
- `package()`:
- Adds runtime package deps and soname deps.
- Installs binaries/config, Arch drop-ins, systemd units, PAM file, pacman hook.
- Installs factory copies under `/usr/share/factory/...`.
- Installs tmpfiles config and package-maintainer 0BSD license file.

## Dependencies
Build-time: `krb5`, `libedit`, `libfido2`, `libxcrypt`, `linux-headers`, `openssl`, `pam`, `zlib`.
Runtime: glibc plus explicitly listed libraries and sonames.

## Integration role
Defines the entire package lifecycle and ties together all local support files in this folder.

## Risks
- Any configure flag/path change can alter auth/security behavior.
- License extraction uses hardcoded line ranges from upstream `LICENCE`; can break silently if upstream file layout changes.
- Service restart hook and systemd units can impact remote access availability if misconfigured.

## Study notes
This is the authoritative file for behavior; `.SRCINFO` is a generated projection.
