# Research: sources/base-system/e2fsprogs/debian/attic/e2fslibsg-dev.menu

Source group: `group-001497-e8ddf630e9bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/debian/attic/comerrg-dev.info`

- **Purpose**: Debian metadata fragment describing an `info` documentation entry for the com_err development package.
- **Important symbols/configuration**:
  - `DESCR="The Common Error Description library."`
  - `SECTION_MATCH="Development"`
  - `SECTION_NAME="Development"`
  - `FILE=com_err.info` (points to the GNU info manual basename)
- **Dependencies**: No runtime dependency declared here; only categorization and doc file mapping.
- **Integration role**: Likely consumed by Debian packaging/doc tools to register package docs under Development and map to `com_err.info`.
- **Risks**:
  - Located under `debian/attic/`, so may be legacy/unused.
  - Hardcoded `FILE` name can drift if doc generation/installation names change.
- **Study notes**: Compare with active Debian packaging files (outside `attic`) to confirm whether this metadata is still referenced.

## `sources/base-system/e2fsprogs/debian/attic/comerrg-dev.menu`

- **Purpose**: Debian menu entry for the `comerrg-dev` package, intended for `dwww` documentation browsing.
- **Important symbols/configuration**:
  - `?package(comerrg-dev):needs="dwww" section="Apps/Programming"`
  - `title`, `longtitle`, multi-line `description`
  - `command="/usr/doc/comerrg-dev/html-info/com_err_toc.html"`
- **Dependencies**:
  - Explicit: `needs="dwww"` (menu entry is meaningful only with dwww installed).
  - Implicit: existence of generated HTML info docs at the specified path.
- **Integration role**: Adds a Programming menu item to open com_err docs in dwww.
- **Risks**:
  - Uses `/usr/doc/...` path, which may be outdated relative to modern `/usr/share/doc/...` conventions.
  - Package name/path mismatch or removed dwww integration could make entry stale.
- **Study notes**: Verify current Debian menu policy usage and whether this package still emits `.menu` files.

## `sources/base-system/e2fsprogs/debian/attic/e2fslibsg-dev.info`

- **Purpose**: Documentation metadata for ext2fs development library package.
- **Important symbols/configuration**:
  - `DESCR="Library of routines to manipulate an ext2 filesystem."`
  - `SECTION_MATCH="Development"`
  - `SECTION_NAME="Development"`
  - `FILE=libext2fs.info`
- **Dependencies**: None declared here beyond expected presence of `libext2fs.info`.
- **Integration role**: Registers/manages placement of the library’s info manual in Development docs.
- **Risks**:
  - `attic` placement suggests potential obsolescence.
  - Static file mapping can break if documentation output name changes.
- **Study notes**: Cross-check naming (`e2fslibsg-dev`) against current package names to detect historical rename drift.

## `sources/base-system/e2fsprogs/debian/attic/e2fslibsg-dev.menu`

- **Purpose**: Debian menu definition exposing ext2fs library docs in a programming menu via dwww.
- **Important symbols/configuration**:
  - `?package(e2fslibsg-dev):needs="dwww" section="Apps/Programming"`
  - `title="The ext2fs library."`
  - `longtitle="A library to handle low-level structures in an ext2 filesystem"`
  - `command="/usr/doc/e2fslibsg-dev/html-info/libext2fs_toc.html"`
- **Dependencies**:
  - Explicit: `dwww`.
  - Implicit: generated HTML info pages at configured location.
- **Integration role**: Connects package docs to desktop/menu-driven doc browsing.
- **Risks**:
  - Legacy doc path style and potentially deprecated Debian menu workflow.
  - If package/document path changed, menu command becomes broken.
- **Study notes**: Validate whether equivalent functionality moved to other doc indexing systems (e.g., doc-base) in non-attic packaging.

