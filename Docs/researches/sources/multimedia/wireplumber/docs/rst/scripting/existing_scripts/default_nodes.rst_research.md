# Research: sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts/default_nodes.rst

Source group: `group-026354-57842f1c9d6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts/default_nodes.rst](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts/default_nodes.rst)
- **Purpose:** Thin Sphinx wrapper for the `default-nodes` script docs; defines anchor `existing_scripts_default_nodes` and includes `src/scripts/default-nodes/README.rst`.
- **Important symbols/config:** Effective content (from included README) documents events/hook chain for default device selection: `rescan-for-default-nodes`, `select-default-node`, metadata keys `default.configured.*`, event property `default-node.type`, and event data `available-nodes`, `selected-node`, `selected-node-priority`.
- **Dependencies:** Depends on relative include path resolution plus script docs for `rescan.lua`, `state-default-nodes.lua`, `find-selected-default-node.lua`, `find-best-default-node.lua`, `apply-default-node.lua`, and `module-standard-event-source.c` behavior.
- **Integration role:** Serves as the docs entrypoint for default sink/source/video-source policy logic in the “existing scripts” documentation tree.
- **Risks:** If include path or source README moves, this page silently loses substantive content; hook ordering docs can drift from Lua implementation.
- **Study notes:** Read this wrapper with the included README as one unit; the wrapper itself has no logic beyond anchor + include.

### FILE: [sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts/device.rst](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts/device.rst)
- **Purpose:** Sphinx wrapper for device profile/route management docs; anchor `existing_scripts_device`, includes `src/scripts/device/README.rst`.
- **Important symbols/config:** Effective content defines high-priority events `select-profile` and `select-routes`; event props `profile.changed`, `profile.name`, `profile.active-device-ids`; exchanged data `selected-profile` (JSON object encoded as string) and `selected-routes` (map keyed by device IDs).
- **Dependencies:** Tied to device script pipeline (`select-profile.lua`, `state-profile.lua`, `find-best-profile.lua`, `select-routes.lua`, `state-routes.lua`, `find-best-routes.lua`, `apply-*.lua`) and persistent state handling for user selections.
- **Integration role:** Documents the policy stack that decides and applies device profiles/routes when graph or params change.
- **Risks:** State restore/store behavior is subtle (user intent vs automatic selection); JSON-in-string payload conventions can be error-prone if implementations diverge.
- **Study notes:** Validate hook order against script code when debugging profile/route anomalies; this doc is orchestration-focused, not implementation-deep.

### FILE: [sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts/linking.rst](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts/linking.rst)
- **Purpose:** Sphinx wrapper for link-creation policy docs; anchor `existing_scripts_linking`, includes `src/scripts/linking/README.rst`.
- **Important symbols/config:** Effective content covers `rescan-for-linking` scheduling and high-priority `select-target` flow; key target selection sources include explicit `target.object`/metadata, media-role/default/best-target heuristics, then `prepare-link` and `link-target`.
- **Dependencies:** Depends on linking scripts (`rescan.lua`, `find-*-target.lua`, `prepare-link.lua`, `link-target.lua`, `rescan-media-role-links.lua`) and event-source dedup behavior in `module-standard-event-source.c`.
- **Integration role:** Central docs entry for how linkable session items are matched to targets and turned into `si-standard-link` session items.
- **Risks:** Included README appears to reference `move-follow.lua`, but current directory listing does not contain that file (possible stale docs/rename drift); this can mislead maintainers during incident analysis.
- **Study notes:** Cross-check README tables with actual script filenames/hook registrations before relying on them for operational debugging.

### FILE: [sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/docs/rst/scripting/existing_scripts/meson.build)
- **Purpose:** Registers RST files for this docs subsection in Meson (`sphinx_files += files(...)`).
- **Important symbols/config:** Declares `default_nodes.rst`, `device.rst`, `linking.rst`; inline comment warns to also update TOC-related files when adding entries.
- **Dependencies:** Coupled to Sphinx build inputs and any parent TOC structure that expects synchronized file lists.
- **Integration role:** Build-time manifest gate; if a wrapper file is missing here, docs may not be built/published in this section.
- **Risks:** Easy maintenance footgun: adding a new wrapper without updating this list (and TOC) causes incomplete docs despite source files existing.
- **Study notes:** Treat this as the canonical inclusion list for this folder during doc additions/refactors.

