# Research: sources/arch-packaging/packages/linux-firmware/LICENSE

## Purpose
Repository-level license text for the packaging code in this directory (not the upstream firmware blobs themselves).

## Important symbols/config
- Copyright holder: `Arch Linux Contributors`.
- Permission terms match 0BSD-style grant (use/copy/modify/distribute with no fee).
- Full warranty disclaimer and liability limitation present.

## Dependencies
- Referenced by REUSE metadata (`SPDX-License-Identifier = "0BSD"`).
- Applies to packaging artifacts such as `PKGBUILD`, metadata files, and helper configs.

## Integration role
Provides legal basis for reusing and redistributing Arch packaging scripts/configuration while firmware payload licenses remain split by vendor files (`WHENCE`, `LICEN*`, `LICENSE.*`).

## Risks
- Confusion risk between packaging license and firmware content licenses if consumers do not read split-package licensing.
- If REUSE annotations and this text diverge, compliance tooling can flag inconsistencies.

## Study notes
- Provenance: UTF-8 text, 646 bytes, human-readable.
- In this package, licensing is intentionally layered: permissive packaging code vs heterogeneous firmware licenses.
