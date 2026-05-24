# Research: sources/base-system/systemd/src/libsystemd/sd-path/test-sd-path.c

Source group: `group-008716-fa1348378d5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-path/path-lookup.c`

- **Purpose**: Builds unit/generator/control/transient directory paths for `systemd` across `RUNTIME_SCOPE_SYSTEM`, `USER`, and `GLOBAL`; centralizes search-order construction and lifecycle-related directory handling.
- **Important symbols/configuration**:
  - `lookup_paths_init()` is the core constructor for `LookupPaths`, including `search_path` priority order.
  - `LookupDirType` + `acquire_lookup_dirs()` table-drive persistent/runtime directory pairs per scope.
  - `acquire_generator_dirs()` / `acquire_transient_dir()` derive generated/transient locations, with optional temporary root (`LOOKUP_PATHS_TEMPORARY_GENERATED`).
  - `runtime_directory()` honors `$RUNTIME_DIRECTORY` first; fallback path returns `1` (semantic signal that fallback was used).
  - `runtime_directory_make()` creates/marks cleanup only when fallback path is used, not when manager-provided runtime dir is present.
  - Environment override path handling: `get_paths_from_environ("SYSTEMD_UNIT_PATH", …)` with trailing `:` meaning “append defaults”.
  - `patch_root_prefix*()` rewrites paths under `root_dir` (non-user scope only).
  - `generator_binary_paths_internal()` supports overrides via `SYSTEMD_GENERATOR_PATH` and `SYSTEMD_ENVIRONMENT_GENERATOR_PATH`.
- **Dependencies**:
  - `sd_path_lookup*()` for XDG and search roots, `strv` helpers for ordered list assembly, `path_*` helpers, `mkdir_p`, `mkdtemp_malloc`, logging/util macros.
- **Integration role**:
  - Feeds unit loading/install logic via `LookupPaths.search_path`.
  - Used by higher-level `sd_path` search APIs for system/user unit and generator discovery.
- **Risks / edge behavior**:
  - Return-code semantics are nuanced (`runtime_directory()` uses positive return to indicate fallback).
  - `XDG_RUNTIME_DIR` absence is tolerated in some paths (`runtime_*` may become `NULL`) but can disable generator/transient directories.
  - Env parsing has a known TODO: empty non-terminal path components are not rejected.
  - Search list may contain duplicates intentionally; dedup happens at end via `strv_uniq()`.
  - Comments note coupling with `systemd.pc.in` path constants; divergence risk if changed in one place only.
- **Study notes**:
  - Track search order carefully; earlier entries are higher priority.
  - Review `LOOKUP_PATHS_SPLIT_USR` legacy handling (`/lib/systemd/system`) for image compatibility behavior.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-path/path-lookup.h`

- **Purpose**: Public/internal interface for lookup-path construction and runtime/config/state directory helpers.
- **Important symbols/configuration**:
  - `LookupPathsFlags`: `EXCLUDE_GENERATED`, `TEMPORARY_GENERATED`, `SPLIT_USR` (legacy).
  - `LookupPaths` struct fields document operational semantics for each directory class (config, attached, generated, transient, control, root/temp).
  - API: `lookup_paths_init*()`, `lookup_paths_log()`, `lookup_paths_done()`, plus `*_directory_*` helpers.
  - Inline wrappers map XDG/runtime/store lookups to `sd_path_lookup*()` types.
- **Dependencies**:
  - Depends on `sd-path` API types plus `RuntimeScope`.
- **Integration role**:
  - Contract consumed by unit-path resolution code and callers needing canonical writable/readable directories.
- **Risks**:
  - Flag combinations and scope expectations are enforced in implementation, not fully in type system.
  - Callers must respect ownership/lifecycle (`lookup_paths_done()` required).
- **Study notes**:
  - Header comments are critical: they encode intended mutability and cleanup semantics of each directory category.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-path/sd-path.c`

- **Purpose**: Implements `sd_path_lookup()` and `sd_path_lookup_strv()` by mapping `SD_PATH_*` ids to concrete single paths or ordered search path lists.
- **Important symbols/configuration**:
  - `get_path()` handles single-path enums (system dirs, user dirs, systemd-specific dirs, credential-store bases).
  - `get_search()` handles multi-path enums (PATH-like search lists, unit/generator searches, network dirs, credential-store searches).
  - `search_from_environment()` composes defaults with env vars (`PATH`, `XDG_*`, `LD_LIBRARY_PATH`) and optional home-derived prefixes.
  - `from_xdg_user_dir()` parses `user-dirs.dirs` with fallback behavior.
  - Fallback bridge: `sd_path_lookup()` falls back to joining `sd_path_lookup_strv()` with `:`, and vice versa (`sd_path_lookup_strv()` falls back to singleton from `get_path_alloc()`).
- **Dependencies**:
  - Uses `path-lookup` for systemd unit/generator path generation (`lookup_paths_init`, `generator_binary_paths_internal`).
  - Uses many utility modules: `path`, `strv`, home/user lookup, file parsing, architecture constants.
- **Integration role**:
  - Canonical path-resolution layer used by other systemd/libsystemd components and by inline helpers in `path-lookup.h`.
- **Risks / edge behavior**:
  - Env values are accepted only if absolute for many vars; relative env paths are ignored.
  - `SD_PATH_USER_RUNTIME` may return `-ENXIO` if `XDG_RUNTIME_DIR` missing; callers must handle.
  - `from_xdg_user_dir()` parser intentionally simple; malformed config can silently fall through to defaults.
  - Some unsupported types return `-EOPNOTSUPP`; callers relying on exhaustive support must branch correctly.
- **Study notes**:
  - Distinguish “single location” vs “search locations” codepaths; behavior differs for suffixing and fallback.
  - Credential-store search behavior differs between system and user (user probes config/runtime/private-lib and skips missing runtime).

## FILE: `sources/base-system/systemd/src/libsystemd/sd-path/test-sd-path.c`

- **Purpose**: Coverage-style tests for all `SD_PATH_*` enum values through both lookup APIs.
- **Important symbols/configuration**:
  - `TEST(sd_path_lookup)` iterates `0.._SD_PATH_MAX-1`, validates success and suffix joining; permits `SD_PATH_USER_RUNTIME == -ENXIO`.
  - `TEST(sd_path_lookup_strv)` mirrors the above for strv API and checks each element gets `/suffix`.
  - Asserts `_SD_PATH_MAX` is unsupported (`-EOPNOTSUPP`).
- **Dependencies**:
  - Test framework (`tests.h`), logging/assert helpers, `strv` utilities.
- **Integration role**:
  - Guards enum-to-path mapping integrity and suffix behavior regressions across the full table.
- **Risks / gaps**:
  - Primarily “does it return something” validation; limited assertions on exact ordering/content.
  - Environment-sensitive behavior can vary by runtime setup.
- **Study notes**:
  - Useful as a fast sanity net; not a full semantic spec for path precedence or policy details.

