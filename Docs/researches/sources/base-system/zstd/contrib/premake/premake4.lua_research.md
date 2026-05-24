# Research: sources/base-system/zstd/contrib/premake/premake4.lua

Source group: `group-009568-4cc26325e4f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/contrib/premake/premake4.lua`

### Purpose
Minimal example entrypoint showing how to integrate Zstandard’s premake helper into a GENie/premake4 build. It demonstrates loading `zstd.lua`, declaring a solution, and invoking `project_zstd()`.

### Important symbols / configuration
- `dofile('zstd.lua')`: imports helper that defines `project_zstd`.
- `solution 'example'`: creates a top-level premake solution.
- `configurations { 'Debug', 'Release' }`: standard two-config build matrix.
- `project_zstd('../../lib/')`: points helper at zstd library source root (`lib/`).

### Dependencies
- Requires premake4/GENie runtime with Lua DSL support.
- Hard dependency on sibling file `zstd.lua`.
- Assumes Zstandard sources exist at `../../lib/` relative to this script.

### Integration role
Acts as a template for consumers embedding zstd as a static library project in larger premake-based builds. It delegates all source-selection logic to `project_zstd()`.

### Risks
- Relative path fragility (`../../lib/`) if directory layout differs.
- Uses `dofile('zstd.lua')` without path guarding; can fail if script is run from unexpected working directory.
- No explicit platform/compiler flags here; downstream projects must add them separately.

### Study notes
- This file is intentionally thin; real behavior is in `zstd.lua`.
- Useful as a canonical invocation pattern for reuse.

---

## FILE: `sources/base-system/zstd/contrib/premake/zstd.lua`

### Purpose
Defines `project_zstd(...)`, a configurable premake function that mirrors the `lib/` Makefile feature toggles and constructs a `zstd` static library target.

### Important symbols / configuration
- Function signature:
  - `project_zstd(dir, compression, decompression, deprecated, dictbuilder, legacy)`
- Defaulting and normalization:
  - Ensures `dir` ends with `/`.
  - Defaults: `compression=true`, `decompression=true`, `deprecated=false`, `dictbuilder=false`, `legacy=0`.
- Feature coupling rules:
  - If `compression=false`, forcibly disables `dictbuilder` and `deprecated`.
  - If `decompression=false`, forces `legacy=0` and `deprecated=false`.
- Project declaration:
  - `project 'zstd'`, `kind 'StaticLib'`, `language 'C'`.
- Source inclusion by feature:
  - Always: `zstd.h`, `common/**`.
  - Optional: `compress/**`, `decompress/**`, `dictBuilder/**`, `deprecated/**`.
  - Legacy support: `legacy/zstd_v0X.*` when `legacy >= 8`; include dir `legacy`.
- Include paths:
  - `dir`, `dir .. 'common'`, optional `dir .. 'legacy'`.
- Defines:
  - `XXH_NAMESPACE=ZSTD_` (namespacing xxHash symbols).
  - `ZSTD_LEGACY_SUPPORT=<legacy>`.

### Dependencies
- Premake/GENie Lua APIs: `project`, `kind`, `language`, `files`, `includedirs`, `defines`.
- Source tree contract for zstd layout (`common/`, `compress/`, `decompress/`, `dictBuilder/`, `deprecated/`, `legacy/`).
- C toolchain for static library compilation.

### Integration role
Core build adapter for non-Makefile ecosystems using premake. It centralizes zstd feature slicing so consumers can tune binary surface (compression/decompression/legacy/etc.) through function arguments.

### Risks
- Legacy file glob logic only adds specific legacy files when `legacy >= 8`; behavior for lower positive values may be non-obvious.
- Wildcard globs (`**.c`, `**.h`, `.*`) may behave differently across premake versions/generators.
- Hardcoded project name `zstd` can collide if multiple variants are needed in one solution.
- Feature dependency rules are implicit; callers may pass conflicting toggles and get silently overridden settings.

### Study notes
- This script encodes build-policy decisions, not just file lists; keep it aligned with upstream `lib/Makefile`.
- `XXH_NAMESPACE` define is important when integrating with projects that also embed xxHash.
- For multi-target setups, consider wrapper scripts that call `project_zstd` with explicit, documented toggle sets.

