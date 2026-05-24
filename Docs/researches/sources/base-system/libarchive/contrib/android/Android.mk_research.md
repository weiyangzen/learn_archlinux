# Research: sources/base-system/libarchive/contrib/android/Android.mk

Source group: `group-003608-e4e22a3fe657`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/contrib/android/Android.mk`

**Purpose**
- Android makefile for building `libarchive` and related tools (`bsdtar`, `bsdcpio`, `bsdcat`) for both host and Android target within the classic `Android.mk`/`ndk-build` style flow.
- Centralizes source lists and per-platform build rules, including special recovery binary output (`bsdtar-recovery`).

**Important symbols / configuration**
- `LOCAL_PATH := $(subst /contrib/android,,$(call my-dir))`: non-standard path normalization so module root is the project top, not `contrib/android`.
- `libarchive_target_config := contrib/android/config/android.h`
- `libarchive_host_config := contrib/android/config/$(HOST_OS)_host.h` (when host build enabled)
- Source-set variables:
  - `libarchive_src_files` (core library implementation)
  - `libarchive_host_src_files` (Windows-only host additions)
  - `libarchive_fe_src_files` (frontend helpers)
  - `bsdtar_src_files`, `bsdcpio_src_files`, `bsdcat_src_files`
- Key compile defs:
  - `-DPLATFORM_CONFIG_H=\"...\"` selects platform config header at compile time.
  - `-D*VERSION_STRING=ARCHIVE_VERSION_ONLY_STRING` for tool version branding.
- Platform gates:
  - `HOST_OS=darwin`: host build skipped with warning.
  - `HOST_OS=linux`: enables host tools and all target builds.
  - `HOST_OS=windows`: adds Windows-specific host source files.

**Dependencies**
- Host side:
  - `libz-host` for shared lib/tool linkage.
  - `libarchive_fe` statically linked into host tools.
- Target side:
  - `libz`, `liblz4` for `libarchive` static build.
  - shared `libarchive` wraps whole static `libarchive`.
  - target tools link `libarchive` + `libarchive_fe` + `libz` (varies by module).
- Build-system primitives: `CLEAR_VARS`, `BUILD_*` macros, recovery output vars (`TARGET_RECOVERY_ROOT_OUT`).

**Integration role**
- Bridge layer between libarchive upstream source layout and Android platform build graph.
- Produces:
  - Host artifacts (static/shared `libarchive`, `libarchive_fe`, and optionally host executables).
  - Target artifacts (static/shared `libarchive`, `libarchive_fe`, executables, recovery static `bsdtar`).
- Ensures config header selection differs for host vs target without changing source code includes.

**Risks / maintenance concerns**
- Very long manual source lists can drift from upstream additions/removals.
- Host support is asymmetric (`darwin` skipped), which may break developer workflows on macOS.
- Dual module naming (`libarchive` static and shared) relies on Android build conventions; fragile if build-system semantics change.
- Conditional Linux-only target build block may hide issues on non-Linux hosts until CI/integration.
- Recovery binary forces static linking; dependency or ABI changes can break recovery image constraints.

**Study notes**
- To understand feature coverage, map `archive_read_support_*` / `archive_write_set_format_*` files to enabled formats and filters.
- Verify how `contrib/android/config/*` headers differ; behavior is largely controlled through those platform config headers.
- Compare this file against newer Soong (`Android.bp`) equivalents if modernization is planned.

