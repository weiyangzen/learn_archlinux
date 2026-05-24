# Folder Research: sources/base-system/bluez

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 26
- Recursive files: 998
- Direct child folders: 21

## Direct Child Folders

- `sources/base-system/bluez/.github`
- `sources/base-system/bluez/LICENSES`
- `sources/base-system/bluez/attrib`
- `sources/base-system/bluez/btio`
- `sources/base-system/bluez/client`
- `sources/base-system/bluez/completion`
- `sources/base-system/bluez/doc`
- `sources/base-system/bluez/emulator`
- `sources/base-system/bluez/gdbus`
- `sources/base-system/bluez/gobex`
- `sources/base-system/bluez/lib`
- `sources/base-system/bluez/mesh`
- `sources/base-system/bluez/monitor`
- `sources/base-system/bluez/obexd`
- `sources/base-system/bluez/peripheral`
- `sources/base-system/bluez/plugins`
- `sources/base-system/bluez/profiles`
- `sources/base-system/bluez/src`
- `sources/base-system/bluez/test`
- `sources/base-system/bluez/tools`
- `sources/base-system/bluez/unit`

## Direct File Signals

### `sources/base-system/bluez/.b4-config`

- Status: `OK`
- Repository-level configuration for `b4`, aligning BlueZ patch submission with Linux kernel mailing-list workflows.
- - `[b4]` section sets:

### `sources/base-system/bluez/.checkpatch.conf`

- Status: `OK`
- Preset arguments for Linux `checkpatch` style validation tuned for BlueZ’s patch policy.
- - Enables summary/type output and max line length of 80.

### `sources/base-system/bluez/.clang-format`

- Status: `OK`
- Defines canonical auto-format rules for C/C++ sources, closely mirroring kernel-like style.
- - `ColumnLimit: 80`, `IndentWidth: 8`, `UseTab: Always`.

### `sources/base-system/bluez/.editorconfig`

- Status: `OK`
- Cross-editor whitespace and encoding policy for repository file classes.
- - Root config (`root = true`) with UTF-8/LF/final newline defaults.

### `sources/base-system/bluez/.git`

- Status: `OK`
- Submodule gitdir pointer, not a full `.git` directory.
- - Single line: `gitdir: ../../../.git/modules/sources/base-system/bluez`.

### `sources/base-system/bluez/.gitignore`

- Status: `OK`
- Excludes build outputs, generated files, temporary artifacts, test binaries, and runtime byproducts.
- - Ignores autotools outputs (`configure`, `Makefile`, `*.la`, `autom4te.cache`, etc.).

### `sources/base-system/bluez/.gitlint`

- Status: `OK`
- Defines local commit-message lint defaults for contributors.
- - `title-max-length = 72`.

### `sources/base-system/bluez/.mailmap`

- Status: `OK`
- Normalizes contributor identities (name/email variants) for git shortlog/blame statistics.
- - Maps alternate email forms and capitalization variants to canonical identities.

### `sources/base-system/bluez/AUTHORS`

- Status: `OK`
- Curated contributor roster documenting key participants and contact addresses.
- - Flat list of contributor `Name <email>` entries.

### `sources/base-system/bluez/COPYING`

- Status: `OK`
- Project license text for GNU GPL version 2 (June 1991).
- - Full GPLv2 terms: copying, modification, redistribution, source-offer obligations, warranty disclaimer.

### `sources/base-system/bluez/COPYING.LIB`

- Status: `OK`
- GNU LGPL version 2.1 license text for library-oriented portions.
- - Full LGPL-2.1 terms on linking, relinking rights, and distribution requirements.

### `sources/base-system/bluez/ChangeLog`

- Status: `OK`
- Chronological release history and feature/fix ledger from early `2.0-pre*` to `5.86`.
- - Structured by `ver X.Y:` blocks with concise bullet summaries.

### `sources/base-system/bluez/HACKING`

- Status: `OK`
- Contributor workflow guide for building, testing, running, and submitting BlueZ patches.
- - Recommends `./bootstrap-configure` for repo builds.

### `sources/base-system/bluez/INSTALL`

- Status: `OK`
- Generic GNU autotools installation instructions template.
- - Standard `configure`/`make`/`make check`/`make install` flow.

### `sources/base-system/bluez/Makefile.am`

- Status: `OK`
- Top-level automake orchestration for BlueZ daemons, libraries, plugins, docs, tests, and packaging artifacts.
- - Defines global flags/paths (`AM_CFLAGS`, `AM_LDFLAGS`, `confdir`, `pkglibexecdir`, systemd/dbus dirs).

### `sources/base-system/bluez/Makefile.mesh`

- Status: `OK`
- Automake fragment defining Bluetooth Mesh daemon build/install rules when mesh support is enabled.
- - Guarded by `if MESH`.

### `sources/base-system/bluez/Makefile.obexd`

- Status: `OK`
- Automake fragment for OBEX daemon (`obexd`) build, plugin composition, and D-Bus/systemd integration.
- - Active under `if OBEX`.

### `sources/base-system/bluez/Makefile.plugins`

- Status: `OK`
- Declares built-in `bluetoothd` plugin modules and their source sets under feature flags.
- - Base plugins: `hostname`, `autopair`, `policy`, `gap`, `scanparam`, `deviceinfo`, `battery`, `rap`.

### `sources/base-system/bluez/Makefile.tools`

- Status: `OK`
- Automake fragment that defines CLI utilities, monitor tools, test binaries, deprecated tools, mesh utilities, and helper scripts.
- - Major conditional groups: `CLIENT`, `MONITOR`, `LOGGER`, `TESTING`, `TOOLS`, `MESH`, `DEPRECATED`, `READLINE`, `CUPS`, `BTPCLIENT`, `HID2HCI`.

### `sources/base-system/bluez/NEWS`

- Status: `OK`
- Reserved changelog/release-notes file, currently empty.
- - File size: `0` bytes.

### `sources/base-system/bluez/README`

- Status: `OK`
- Primary project overview for BlueZ build prerequisites, feature toggles, meshPrimary project overview for BlueZ build prerequisites, feature toggles, meshPrimary prps: GCC, GLib, D-BuPrimary project overview for BlueZ...
- - Mesh kernel crypto prerequisites (minimum kernel 4.9 and required `CONFIG_CRYPTO_*` options).

### `sources/base-system/bluez/TODO`

- Status: `OK`
- Backlog of planned technical work across BlueZ subsystems with explicit priority and complexity estimates.
- - Defines scales:

### `sources/base-system/bluez/acinclude.m4`

- Status: `OK`
- Custom autoconf macro library for compiler capability probing and BlueZ compile/link flag composition.
- - Probe macros: `AC_PROG_CC_PIE`, `AC_PROG_CC_ASAN`, `AC_PROG_CC_LSAN`, `AC_PROG_CC_UBSAN`.

### `sources/base-system/bluez/bootstrap`

- Status: `OK`
- Minimal bootstrap script that generates autotools build system files from source templates.
- - Sequential commands: `aclocal`, `autoheader`, `libtoolize --automake --copy --force`, `automake --add-missing --copy`, `autoconf`.

### `sources/base-system/bluez/bootstrap-configure`

- Status: `OK`
- Developer convenience wrapper: cleans previous configure state, re-bootstrap buildsystem, then runs `configure` with an aggressive feature/debug profile.
- - If `config.status` exists, runs `make maintainer-clean`.

### `sources/base-system/bluez/configure.ac`

- Status: `OK`
- `configure.ac` is BlueZ's Autotools configuration entrypoint. It defines package metadata (`bluez` version `5.86`), compiler/toolchain requirements, hard runtime prerequisites, optional feature flags, install-path der...
- - Package/init macros:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
