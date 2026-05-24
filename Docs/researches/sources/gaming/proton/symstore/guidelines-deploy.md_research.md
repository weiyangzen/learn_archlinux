# Research: sources/gaming/proton/symstore/guidelines-deploy.md

Source group: `group-018202-03d4d19e5889`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/symstore/Makefile`
- **Purpose:** Builds a single utility binary `symstore` from `symstore.c`.
- **Important config/symbols:** Uses `$(CC)` and optional `$(SYMSTORE_CFLAGS)`; defines `__WINESRC__` and `WINE_UNIX_LIB` at compile time.
- **Dependencies:** Assumes Wine/Proton-compatible headers and toolchain are available in the build environment.
- **Integration role:** Likely invoked by higher-level Proton packaging targets (for example `symstore-tarball` referenced in docs) to produce symbol-store artifacts.
- **Risks:** Repeated `-Wall` is harmless but noisy; no install/test targets; debug flag `-g` is always on.

### `sources/gaming/proton/symstore/guidelines-deploy.md`
- **Purpose:** Deployment notes for producing and hosting Proton symbol-store archives.
- **Important config/symbols:** Build step is `make symstore-tarball`; output path is `<BUILD>/symstore/<BUILD_NAME>-symstore.zip`.
- **Dependencies:** Requires a web/file server mapping `<TOP>` recursively.
- **Integration role:** Defines operational requirements for serving symbols to debuggers.
- **Risks:** Two hard requirements are easy to violate in generic hosting: binary-safe serving and **case-insensitive** path mapping.

### `sources/gaming/proton/symstore/guidelines.md`
- **Purpose:** Consumer-side usage guide for loading Proton crash minidumps in Windows debuggers.
- **Important config/symbols:** Symbol path format `srv*<SYMSTORE>` (local) or `srv*<SYMSTORE_URI>` (public); package naming `<BUILD_NAME>-symstore.zip`; availability starts at Proton `8.0-4`.
- **Dependencies:** Matching Proton version symbols are mandatory; tools called out: WinDbg and Visual Studio.
- **Integration role:** Connects produced symbol-store zip artifacts to real debugging workflows; documents public endpoint `https://proton-archive.steamos.cloud/`.
- **Risks:** Version mismatch leads to misleading stack/module resolution; note explicitly excludes managed-code scenarios due to .NET/Mono compatibility issues.

### `sources/gaming/proton/symstore/symstore.c`
- **Purpose:** Walks a Proton distribution tree, identifies PE images, derives symbol-store discriminants, and writes files in `symstore` layout: `<dst>/<filename>/<timestamp+size>/<filename>`.
- **Important symbols/configuration:**
  - CLI flags: `-v`, `--skip-managed`, `--lower-case`, `--upper-case`.
  - Global counters: `inserted_files`, `skipped_files`, `conflict_files`.
  - Core helpers: `validate_proton_dist()`, `get_pe_srvinfo()`, `get_discriminant()`, `insert()`, `recurse()`.
  - Uses PE header fields `TimeDateStamp` + `SizeOfImage` as discriminant key.
- **Dependencies:** POSIX FS APIs (`open/read/stat/opendir/readdir/mkdir`), C stdio, and Wine Windows header types (`IMAGE_*`, `MAX_PATH`, `BOOL`).
- **Integration role:** Core producer used by Proton build/release flow to populate symbol-store content consumed by WinDbg/VS or hosted public store.
- **Risks:**
  - Path handling relies on fixed `MAX_PATH` buffers with unchecked `strcpy` in some paths.
  - `--lower-case/--upper-case` is applied during traversal path mutation, which can break source-file lookup on case-sensitive filesystems if names are not already normalized.
  - PE header parsing reads only first 1024 bytes; unusual header offsets can be missed.
  - No atomic copy/locking; existing-file and conflict behavior is best-effort.
- **Study notes:** The disabled PDB/GUID branch (`#if 0`) indicates current implementation is PE-image-centric; if symbol fidelity gaps appear, this area and packaging targets around `symstore-tarball` are key follow-up points.

