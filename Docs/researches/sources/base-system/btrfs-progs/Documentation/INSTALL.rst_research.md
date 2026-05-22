# Research: sources/base-system/btrfs-progs/Documentation/INSTALL.rst

## Purpose
Build and installation instructions for btrfs-progs.

## Important Symbols and Config
- Core library requirements listed (uuid, blkid, lzo2, zlib, zstd)
- Optional checksum backends (gcrypt, sodium, kcapi, Botan, OpenSSL)
- Build flow with autogen/configure/make/install
- Static build and all-in-one box targets

## Dependencies
- Depends on autotools toolchain and distro package availability.

## Integration Role
Primary onboarding doc for building from source.

## Risks
- Dependency versions can drift
- Static builds often fail if static libs are missing

## Study Notes
- Includes Python bindings install path and 32-bit build caveat.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/INSTALL.rst
- File type: ASCII text
- File size: 3705 bytes
- Line count: 134
