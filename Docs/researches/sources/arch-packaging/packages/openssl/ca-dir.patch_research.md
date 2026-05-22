# Research: sources/arch-packaging/packages/openssl/ca-dir.patch

## Purpose
Distro patch that changes OpenSSL default CA/TSA directory references from local `./demoCA` to system path `/etc/ssl`.

## Important Symbols / Config
- Patches `apps/CA.pl.in`: `CATOP` default becomes `/etc/ssl`.
- Patches `apps/openssl.cnf` in `[ CA_default ]` and `[ tsa_config1 ]`: `dir` becomes `/etc/ssl`.
- Patch format: unified diff against upstream files.

## Dependencies
Applied in `PKGBUILD prepare()` and intentionally reverted/reapplied in `check()` because upstream tests expect writable CA directories.

## Integration Role
Implements Arch-specific runtime defaults so CLI/config behavior aligns with system certificate directory layout.

## Risks
- Upstream file changes can cause patch apply failures during version bumps.
- Redirecting defaults to `/etc/ssl` introduces permission sensitivity in tests and tools that expect user-writable demo CA paths.

## Study Notes
- Small patch with outsized behavior impact; tightly coupled with test-phase patch choreography in `PKGBUILD`.
