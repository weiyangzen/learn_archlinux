# Research: sources/multimedia/wireplumber/subprojects/lua.wrap

Source group: `group-026389-e6afc069d77e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/subprojects/lua.wrap`

### Purpose
Defines a Meson Wrap dependency for vendoring Lua into the WirePlumber build as a subproject, including canonical/fallback source and patch locations plus integrity hashes.

### Important Symbols / Configuration
- `[wrap-file]`
- `directory = lua-5.5.0`: extracted subproject directory name expected by Meson.
- `source_url` / `source_fallback_url`: primary upstream tarball and WrapDB fallback mirror.
- `source_filename = lua-5.5.0.tar.gz`
- `source_hash = 57ccc32...68b3d`: checksum pin for source integrity.
- `patch_url` / `patch_fallback_url`: WrapDB patch artifact and GitHub release fallback.
- `patch_filename = lua_5.5.0-1_patch.zip`
- `patch_hash = 69ec4a2...e5cca`: checksum pin for patch integrity.
- `wrapdb_version = 5.5.0-1`: WrapDB package revision.
- `[provide] dependency_names = lua, lua-5.5`: exported dependency aliases consumable by Meson `dependency()` lookups.

### Dependencies
- Meson wrap mechanism (`subprojects/*.wrap` resolution).
- External hosts:
- `lua.org` for upstream source.
- `wrapdb.mesonbuild.com` and GitHub releases for fallback source/patch retrieval.
- Hash verification support in Meson for reproducible fetch validation.

### Integration Role
- Enables WirePlumber to build against a controlled Lua version even when system Lua is unavailable or unsuitable.
- Standardizes dependency naming (`lua`, `lua-5.5`) so other Meson build definitions can resolve this subproject consistently.

### Risks
- Network/availability risk across three artifact hosts.
- Version drift risk if project code assumes different Lua ABI/API than `5.5.0`.
- Supply-chain risk mitigated by pinned hashes, but only if hash checking is enforced in CI/builds.
- Patch compatibility risk: WrapDB patch may become stale against upstream tarball changes (if URL content ever changes unexpectedly).

### Study Notes
- Confirm where this provided dependency is consumed (search for `dependency('lua'` / `dependency('lua-5.5'`).
- Verify whether WirePlumber runtime/plugins explicitly require Lua 5.5 features.
- Check project policy for preferring system Lua vs bundled subproject in packaging builds.

