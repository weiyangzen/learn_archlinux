# Folder Research: sources/arch-packaging/archiso

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 13
- Recursive files: 94
- Direct child folders: 6

## Direct Child Folders

- `sources/arch-packaging/archiso/.gitlab`
- `sources/arch-packaging/archiso/archiso`
- `sources/arch-packaging/archiso/configs`
- `sources/arch-packaging/archiso/docs`
- `sources/arch-packaging/archiso/man`
- `sources/arch-packaging/archiso/scripts`

## Direct File Signals

### `sources/arch-packaging/archiso/.editorconfig`

- Status: `OK`
- Defines repository-wide editor and formatting conventions for source, docs, YAML, and Makefile files.
- - `root = true` marks this as the top EditorConfig.

### `sources/arch-packaging/archiso/.git`

- Status: `OK`
- Git submodule indirection file pointing this directory to its actual git metadata location.
- - Content: `gitdir: ../../../.git/modules/sources/arch-packaging/archiso`.

### `sources/arch-packaging/archiso/.gitattributes`

- Status: `OK`
- Controls export behavior for selected housekeeping files.
- - `.gitattributes export-ignore`

### `sources/arch-packaging/archiso/.gitignore`

- Status: `OK`
- Ignores local build artifacts, temporary files, and generated outputs from archiso workflows.
- - Generic temp/archive ignores: `*~`, `*.tar`, `*.tar.*`.

### `sources/arch-packaging/archiso/.gitlab-ci.yml`

- Status: `OK`
- Defines GitLab CI pipeline for lint checking and building archiso artifacts across baseline/releng modes.
- - `stages`: `check`, `build`.

### `sources/arch-packaging/archiso/.mailmap`

- Status: `OK`
- Normalizes contributor identities (names/emails) for git history reporting.
- - Maps alternate/legacy identities to canonical identities (e.g., personal emails, arch-releng aliases, historical addresses).

### `sources/arch-packaging/archiso/.shellcheckrc`

- Status: `OK`
- Enables specific ShellCheck optional rules to tighten shell scripting quality.
- Enabled checks:

### `sources/arch-packaging/archiso/AUTHORS.rst`

- Status: `OK`
- Maintains a curated list of past and present archiso contributors.
- - RST document with title `Archiso Authors` and bullet list of contributor names/emails.

### `sources/arch-packaging/archiso/CHANGELOG.rst`

- Status: `OK`
- Chronological release history describing additions, changes, deprecations, fixes, and removals for archiso.
- - Uses structured sections per release: `Added`, `Changed`, `Deprecated`, `Fixed`, `Removed`.

### `sources/arch-packaging/archiso/CONTRIBUTING.rst`

- Status: `OK`
- Defines contribution expectations for formatting, linting, changelog updates, merge workflow, and testing.
- - Contributions fall under GPL-3.0-or-later.

### `sources/arch-packaging/archiso/LICENSE`

- Status: `OK`
- Provides full legal text of GNU General Public License v3 for archiso distribution and modification terms.
- - License: GNU GPL version 3, dated 29 June 2007.

### `sources/arch-packaging/archiso/Makefile`

- Status: `OK`
- Build/install automation for archiso scripts, profiles, documentation, and manpage generation.
- - Install path variables: `PREFIX`, `BIN_DIR`, `DOC_DIR`, `MAN_DIR`, `PROFILE_DIR` (with `DESTDIR` support).

### `sources/arch-packaging/archiso/README.rst`

- Status: `OK`
- Top-level user/developer documentation for building, testing, installing, contributing to, and verifying archiso releases.
- - Describes project scope: building ISO/bootstrap/netboot artifacts.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
