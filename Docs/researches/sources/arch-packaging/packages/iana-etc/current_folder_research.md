# Folder Research: sources/arch-packaging/packages/iana-etc

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 9
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/packages/iana-etc/LICENSES`

## Direct File Signals

### `sources/arch-packaging/packages/iana-etc/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata generated from `PKGBUILD` for Arch tooling (`makepkg`, repo automation, review workflows).
- - `pkgbase/pkgname`: `iana-etc`.

### `sources/arch-packaging/packages/iana-etc/.git`

- Status: `OK`
- Git submodule/worktree pointer file indicating the package directory is backed by a separate gitdir in the superproject module store.
- - Content: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/iana-etc`.

### `sources/arch-packaging/packages/iana-etc/.nvchecker.toml`

- Status: `OK`
- Defines upstream version detection for `nvchecker` by scraping IANA service-name XML for date-style revisions.
- - Table: `[iana-etc]`.

### `sources/arch-packaging/packages/iana-etc/LICENSE`

- Status: `OK`
- Repository-side license text (0BSD-style permission notice) covering Arch packaging contributions in this directory.
- - Grants use/copy/modify/distribute with or without fee.

### `sources/arch-packaging/packages/iana-etc/PKGBUILD`

- Status: `OK`
- Build recipe that packages IANA protocol/service registries into Arch Linux files: canonical snapshots under `/usr/share/iana-etc` and generated compatibility files `/etc/protocols` and `/etc/services`.
- - Core metadata: `pkgname=iana-etc`, `pkgver=20260511`, `_ports=service-names-port-numbers-${pkgver}`, `_protocols=protocol-numbers-20260310`, `pkgrel=1`, `arch=('any')`.

### `sources/arch-packaging/packages/iana-etc/REUSE.toml`

- Status: `OK`
- Declares REUSE SPDX annotations for packaging files in this directory to standardize licensing metadata.
- - `version = 1` (REUSE spec format indicator).

### `sources/arch-packaging/packages/iana-etc/iana-versioned.sh`

- Status: `OK`
- Operational helper script to fetch IANA XML registries and save date-stamped local copies for packaging mirror ingestion.
- - `URLS`: service names/ports XML and protocol numbers XML endpoints.

### `sources/arch-packaging/packages/iana-etc/license-from-upstream`

- Status: `OK`
- Short upstream licensing/provenance statement bundled into the package license path for shipped IANA data files.
- - Exact statement: content is “inelligible” for copyright protection (note: likely typo for “ineligible”).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
