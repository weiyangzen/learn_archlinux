# Research: sources/base-system/zstd/build/meson/programs/meson.build

Source group: `group-009548-3808d8c83ef9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/build/meson/programs/meson.build`

**Purpose**
- Defines Meson build/install logic for Zstandard CLI programs (`zstd`, `zstd-frugal`) plus helper scripts/manpages/symlinks.
- Encodes feature toggles (threading, zlib/lzma/lz4 support, backtrace behavior, Windows resource handling).

**Important symbols / configuration**
- `zstd_rootdir`: root-relative anchor for source/man/script paths.
- `zstd_programs_sources`: full CLI source set (includes bench, dict/lorem/datagen, trace, async I/O).
- `zstd_frugal_sources`: reduced source set for minimal binary.
- `zstd_deps`, `zstd_c_args`: primary executable deps/flags; seeded from `libzstd_internal_dep` and `libzstd_debug_cflags`.
- `zstd_frugal_deps`, `zstd_frugal_c_args`: minimal build flags:
  - `-DZSTD_NOBENCH`, `-DZSTD_NODICT`, `-DZSTD_NOTRACE`
  - optionally `-DZSTD_MULTITHREAD` if enabled.
- Feature gates:
  - `use_multi_thread` adds `thread_dep` and MT define(s).
  - `use_zlib` / `use_lzma` / `use_lz4` add deps and corresponding compress/decompress defines.
- Backtrace logic:
  - probes `execinfo.h` via `cc.has_header(..., required: use_backtrace)`.
  - if absent: `-DBACKTRACE_ENABLE=0`.
  - MinGW debug special case: `-DBACKTRACE_ENABLE=1` + `export_dynamic_on_windows=true`.
- MSVC path: adds `.rc` resource compilation when non-static default library.
- Install controls:
  - `bin_programs` controls default build/install of main program; `subdir_done()` stops install-script/manpage processing when disabled.
  - Always installs `zstd-frugal` (`install: true`) in this file’s logic.

**Dependencies**
- Internal: `libzstd_internal_dep`, `libzstd_debug_cflags`, `libzstd_includes`, `zstd_bindir`, `zstd_mandir`, `windows_mod`, compiler/OS vars.
- Optional external: `thread_dep`, `zlib_dep`, `lzma_dep`, `lz4_dep`.
- Install-time helper: `../InstallSymlink.py`.
- Meson version check affects manpage extension behavior (`.1` vs `.1.gz` via `meson.version() >= 0.49.0`).

**Integration role**
- Bridges core `libzstd` build outputs with user-facing CLI artifacts and packaging layout.
- Ensures platform-specific behavior (Windows resources, executable suffixes) and docs/symlink installation (`zstdcat`, `unzstd`, optional `zstdmt`).

**Risks / edge cases**
- `zstd-frugal` installs regardless of `bin_programs`; may be surprising in packaging profiles expecting all program installs disabled.
- Manpage extension logic tied to Meson version, not compression settings; mismatch risk if distro tooling expects different manpage compression conventions.
- Backtrace behavior depends on header detection + platform/debug branching; MinGW path explicitly alters symbol export behavior.
- Optional codec features rely on correct dep discovery elsewhere; missing deps silently remove related functionality via compile-time flags.

**Study notes**
- Compare with top-level/parent Meson options to confirm defaults for `bin_programs`, `use_backtrace`, and codec toggles.
- Inspect `InstallSymlink.py` to understand idempotency/error handling during install.
- Verify downstream packaging expectations for `zstd-frugal`, symlink generation, and manpage suffixes across Meson versions.

