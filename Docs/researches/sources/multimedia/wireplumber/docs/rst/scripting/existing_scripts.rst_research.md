# Research: sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts.rst

Source group: `group-026353-18419efcb7fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/docs/rst/scripting/custom_scripts.rst`

**Purpose**
- Explains how to run user-provided Lua scripts in WirePlumber via config-driven component/profile wiring.
- Clarifies that script file presence alone is insufficient; explicit registration is required.

**Important symbols / configuration**
- Cross-refs: `config_locations_scripts`, `config_components_and_profiles`.
- Example script path: `~/.local/share/wireplumber/scripts/90-hello-world.lua`.
- Lua example symbols: `Log.open_topic("hello-world")`, `log.info("Hello world")`.
- Config keys:
  - `wireplumber.components` entry with `name`, `type = script/lua`, `provides`.
  - `wireplumber.profiles.main` requiring provided feature (`hello-world = required`).

**Dependencies**
- Depends on WirePlumber config schema for components/profiles.
- Depends on Lua runtime integration and WirePlumber logging API.
- Documentation dependency on referenced config-location docs.

**Integration role**
- Serves as the practical bridge between scripting docs and runtime activation model.
- Teaches minimal end-to-end flow: script file -> component definition -> profile inclusion.

**Risks / pitfalls**
- Easy user failure mode: script not loaded because component/profile not configured.
- Naming mismatch risk between component `provides` token and profile requirement key.
- Minor doc quality issue: typo “component muse be defined” (should be “must”).

**Study notes**
- Treat this as canonical “activation recipe” for custom Lua logic.
- When debugging non-running scripts, verify all three layers in order: file location, component registration, profile requirement.

---

## FILE: `sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts.rst`

**Purpose**
- Index page for built-in WirePlumber Lua scripts and extension points.

**Important symbols / configuration**
- `.. toctree::` with `:maxdepth: 1`.
- Child docs:
  - `existing_scripts/default_nodes.rst`
  - `existing_scripts/device.rst`
  - `existing_scripts/linking.rst`

**Dependencies**
- Depends on those three child pages being present and maintained.
- Depends on Sphinx to render navigation and hierarchy.

**Integration role**
- Entry point for understanding shipped script behavior before customizing/overriding.
- Connects “what exists by default” with hook-based extensibility narrative.

**Risks / pitfalls**
- If child docs drift from actual shipped scripts, users may customize based on stale assumptions.
- Limited depth (`maxdepth: 1`) keeps index concise but may hide deeper relationships unless child pages are read.

**Study notes**
- Read this before writing custom hooks to avoid duplicating or conflicting with default logic.
- Use as map to inspect script domains: node selection, device handling, and linking policy.

---

## FILE: `sources/multimedia/wireplumber/docs/rst/scripting/lua_api.rst`

**Purpose**
- Top-level table of contents for Lua API reference docs used by WirePlumber scripts.

**Important symbols / configuration**
- `.. toctree::` with `:maxdepth: 1`, caption `Contents:`.
- API sections listed:
  - `lua_introduction`, `lua_gobject`, `lua_core_api`, `lua_log_api`
  - `lua_object_api`, `lua_object_manager_api`, `lua_object_interest_api`
  - `lua_proxies_api`, `lua_session_item_api`, `lua_spa_device_api`
  - `lua_spa_pod`, `lua_local_module_api`

**Dependencies**
- Depends on all listed `lua_api/*.rst` files.
- Conceptually depends on WirePlumber’s Lua bindings over core, object model, and SPA/GObject layers.

**Integration role**
- Central API navigation hub supporting both built-in script comprehension and custom script authoring.
- Complements `custom_scripts.rst` by documenting available primitives.

**Risks / pitfalls**
- Broken or missing child references will degrade API discoverability.
- Broad surface area can overwhelm newcomers without a guided reading path.

**Study notes**
- Suggested learning order from this index alone: introduction -> logging/core -> object/object-manager -> session/proxies -> SPA pod/device -> local modules.
- Use alongside built-in script docs to connect abstract APIs to real usage patterns.

---

## FILE: `sources/multimedia/wireplumber/docs/rst/scripting/meson.build`

**Purpose**
- Registers scripting documentation pages into the Sphinx build and includes subdirectories.

**Important symbols / configuration**
- `sphinx_files += files(...)` includes:
  - `lua_api.rst`
  - `existing_scripts.rst`
  - `custom_scripts.rst`
- `subdir('lua_api')`
- `subdir('existing_scripts')`
- Maintainer note: add new TOC files here as well.

**Dependencies**
- Meson build system and Sphinx docs pipeline.
- Directory-level `meson.build` files under `lua_api/` and `existing_scripts/`.

**Integration role**
- Build-time glue ensuring scripting docs are packaged/generated.
- Keeps top-level scripting index pages and nested sections wired into documentation output.

**Risks / pitfalls**
- Adding a new `.rst` without updating this file can silently exclude docs from builds/distribution.
- Comment implies manual synchronization burden between TOC content and Meson file lists.

**Study notes**
- For doc additions, update both relevant `.rst` toctrees and this Meson manifest path.
- Useful checkpoint when “file exists but not in rendered docs” issues appear.

