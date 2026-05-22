# Research: sources/base-system/btrfs-progs/INSTALL

## Purpose
Canonical build/install instructions and dependency matrix for btrfs-progs.

## Important Symbols/Config
- Core deps: `libuuid`, `libblkid`, `liblzo2`, `zlib`, `libzstd>=1.0.0`.
- Optional crypto backends: `libgcrypt`, `libsodium`, `libkcapi`, `Botan>=3`, `OpenSSL>=3.2`.
- Optional multipath integration: `libudev`.
- Zoned mode requirement: Linux headers `>=5.10`.
- Build flow: `./autogen.sh` (git source), then `./configure && make && make install`.
- Supports static build and busybox-style all-in-one binary (`btrfs.box`).

## Dependencies
- Tight coupling with autotools, Makefile targets, and distro-provided static/shared libs.

## Integration Role
Onboarding doc for developers, distributors, and rescue-environment builders.

## Risks
- Static builds commonly fail without static variants of all dependencies.
- Incorrect flag passing (to `make` vs `configure`) can cause subtle misbuilds.

## Study Notes
Mentions `EXTRA_CFLAGS`/`EXTRA_LDFLAGS` usage and points to `./configure --help` for feature gating.
