# Folder Research: sources/base-system/acl

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 192
- Direct child folders: 10

## Direct Child Folders

- `sources/base-system/acl/doc`
- `sources/base-system/acl/examples`
- `sources/base-system/acl/include`
- `sources/base-system/acl/libacl`
- `sources/base-system/acl/libmisc`
- `sources/base-system/acl/m4`
- `sources/base-system/acl/man`
- `sources/base-system/acl/po`
- `sources/base-system/acl/test`
- `sources/base-system/acl/tools`

## Direct File Signals

### `sources/base-system/acl/.git`

- Status: `OK`
- This file is a Git gitfile pointer for the `sources/base-system/acl` submodule checkout rather than a full `.git/` directory. It redirects Git metadata operations to the superproject’s submodule metadata location.
- - `gitdir: ../../../.git/modules/sources/base-system/acl`

### `sources/base-system/acl/.gitignore`

- Status: `OK`
- Defines repository-local ignore rules for Autotools build artifacts, generated config files, binaries, logs, and temporary outputs for the ACL project.
- - Generic build ignores: `*.o`, `*.lo`, `*.la`, `.deps/`, `.libs/`, `.dirstamp`.

### `sources/base-system/acl/Makefile.am`

- Status: `OK`
- Top-level Automake manifest that defines global build flags, distribution extras, major subdirectories, and inclusion of per-module `Makemodule.am` fragments.
- - `ACLOCAL_AMFLAGS = -I m4` to include local macro directory.

### `sources/base-system/acl/README`

- Status: `OK`
- Provides minimal project orientation for ACL package consumers and contributors: upstream home, install documentation location, and conceptual ACL manual reference.
- - Upstream project URL: `https://savannah.nongnu.org/projects/acl`.

### `sources/base-system/acl/autogen.sh`

- Status: `OK`
- Bootstrap script to prepare a developer build system by regenerating translation metadata and Autotools infrastructure before configuration/build.
- - Shebang/options: `#!/bin/sh -ex` (exit on errors, echo commands).

### `sources/base-system/acl/configure.ac`

- Status: `OK`
- Defines Autoconf/Automake project configuration for ACL 2.3.2: compiler/toolchain checks, feature toggles, gettext setup, libtool versioning input, dependency probes, generated files, and post-config symlink commands.
- - Project identity: `AC_INIT([acl], [2.3.2], [acl-devel@nongnu.org])`.

### `sources/base-system/acl/exports`

- Status: `OK`
- GNU ld/libtool symbol version script for `libacl`, defining exported API sets by ABI version namespace and hiding internal symbols.
- - Version block `ACL_1.0` exports POSIX draft ACL APIs and Linux extensions.

### `sources/base-system/acl/libacl.pc.in`

- Status: `OK`
- Template for generating `pkg-config` metadata (`libacl.pc`) so downstream projects can discover include/link flags and package metadata for `libacl`.
- - Variable substitutions from `configure`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
