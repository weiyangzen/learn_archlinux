# Research: sources/arch-packaging/archiso/configs/releng/airootfs/root/.gnupg/scdaemon.conf

## Purpose
This file configures GnuPG's `scdaemon` (smartcard daemon) inside the Archiso `releng` live environment root filesystem. It sets smartcard access behavior for the root user's GnuPG runtime in the built ISO.

## Important Symbols / Config
- `disable-ccid`: disables scdaemon's internal CCID driver.
- `disable-pinpad`: disables reader pinpad support path from scdaemon.
- `pcsc-driver /usr/lib/libpcsclite.so`: explicitly points to the system PC/SC library.
- `pcsc-shared`: enables shared PC/SC access mode.

## Dependencies
- Runtime dependency on GnuPG `scdaemon` consuming this config.
- Runtime dependency on `pcsc-lite` library at `/usr/lib/libpcsclite.so`.
- Implicit dependency on available PC/SC stack/services in the live environment.

## Integration Role
- Lives under `airootfs/root/.gnupg/`, so it is baked into the live ISO's root account home.
- Shapes smartcard behavior for packaging, signing, or key operations that may run as root in releng media workflows.
- Forces scdaemon to use PC/SC rather than its internal CCID path, reducing driver contention in mixed smartcard environments.

## Risks
- Hardcoded library path can break if library location changes.
- Disabling CCID can reduce compatibility for devices that work better with internal driver.
- Root-scoped config may not apply to non-root users in the same image, causing behavior differences.

## Study Notes
- File is small (76 bytes), ASCII text, and purely declarative.
- Configuration strongly indicates preference for external PC/SC mediation and shared access semantics.
- Worth cross-checking with any packaged `pcscd` service defaults in releng when troubleshooting token detection.
