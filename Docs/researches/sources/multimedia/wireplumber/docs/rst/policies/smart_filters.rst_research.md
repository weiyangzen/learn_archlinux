# Research: sources/multimedia/wireplumber/docs/rst/policies/smart_filters.rst

Source group: `group-026351-3d99dbdab98f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/wireplumber/docs/rst/policies/linking.rst`

- **Purpose:** Defines WirePlumber’s default stream-to-target linking policy (stream↔device by media class), plus stream-level overrides and fallback behavior.
- **Important symbols/configuration:**  
  `target.object`, `node.dont-reconnect`, `node.dont-move`, `node.dont-fallback`, `node.linger`; global settings prefixed with `linking.`.
- **Policy flow:**  
  Media-class mapping first (`Stream/Output/Audio -> Audio/Sink`, `Audio/Source -> Stream/Input/Audio`, `Video/Source -> Stream/Input/Video`), then target choice priority: defined target → default target → best target by priority/routes → error if none.
- **Implementation dependencies (called out in doc):**  
  Lua scripts: `linking/find-default-target.lua`, `linking/find-best-target.lua`, `linking/find-defined-target.lua`, `linking/prepare-link.lua`; user tools (`wpctl`, `pavucontrol`, `pw-play`, `pw-metadata`).
- **Integration role:** Core policy layer that all client streams depend on; also enables non-device links (stream-to-stream monitoring) when `target.object` points to stream nodes.
- **Risks / gotchas:**  
  Properties must be on **stream nodes** (not device nodes); `dont-fallback=true` can destroy stream on missing target unless `node.linger=true`; runtime move behavior depends on metadata and `node.dont-move`.
- **Study notes:** Track how metadata updates interact with reconnect/move logic and error propagation (“no target node available”, “defined target not found”).

## `sources/multimedia/wireplumber/docs/rst/policies/meson.build`

- **Purpose:** Registers policy RST docs for Sphinx build packaging.
- **Important symbols/configuration:**  
  `sphinx_files += files('linking.rst', 'smart_filters.rst', 'software_dsp.rst')`; comment indicates TOC sync requirement.
- **Dependencies:** Meson build system + Sphinx documentation pipeline.
- **Integration role:** Inclusion gate; missing entries here can silently exclude docs from built/manual outputs.
- **Risks / gotchas:** Drift between file additions and TOC/build list can produce incomplete published policy docs.
- **Study notes:** When adding new policy docs, verify both this list and corresponding TOC references.

## `sources/multimedia/wireplumber/docs/rst/policies/smart_filters.rst`

- **Purpose:** Describes automatic filter-chain linking policy that inserts/chains filter pairs transparently between streams and target devices.
- **Important symbols/configuration:**  
  `node.link-group` (pair identity), `filter.smart`, `filter.smart.name`, `filter.smart.disabled`, `filter.smart.targetable`, `filter.smart.target`, `filter.smart.before`, `filter.smart.after`; runtime overrides via `filters` metadata.
- **Model constraints:** Smart filters apply to **paired nodes** (main + stream) with matching link-group, not single-node filters.
- **Dependencies:** PipeWire filter modules (e.g., `libpipewire-module-loopback`, `filter-chain`), WirePlumber linking policy, `pw-metadata` for runtime mutation.
- **Integration role:** Extends base linking policy with ordered per-device processing chains without requiring clients to target virtual sinks/sources manually.
- **Risks / gotchas:**  
  Properties must be on filter **main** node; target matching excludes other filters as terminal targets; ordering ambiguity falls back to creation order; metadata changes trigger full unlink/relink of filters (possible disruption).
- **Study notes:** Validate chain direction semantics (input/output filter mapping by media classes) and behavior when multiple filters share/compete for targets.

## `sources/multimedia/wireplumber/docs/rst/policies/software_dsp.rst`

- **Purpose:** Documents automatic software DSP mechanism for hardware requiring userspace preprocessing/routing; hides physical node and exposes virtual processed node.
- **Important symbols/configuration:**  
  Feature gate `node.software-dsp` in profiles; matching rules in `node.software-dsp.rules`; action `create-filter` with `filter-graph`, `filter-path`, `hide-parent`.
- **Configuration precedence:** `filter-graph` and `filter-path` are mutually exclusive; `filter-graph` wins if both exist.
- **Dependencies:** WirePlumber rule engine, `libpipewire-module-filter-chain`, SPA-JSON config, client permission manipulation via `node/software-dsp.lua`.
- **Integration role:** Policy bridge for embedded/oddball devices, making custom DSP transparent to clients while preserving expected routing model.
- **Risks / gotchas:**  
  Virtual node should statically set `target.object` to matched parent; bad graph/path can break audio path; `hide-parent=true` blocks direct client access (debugging complexity, potential lockout if virtual path fails).
- **Study notes:** Test profile enablement + rule matching carefully (`node.name`, `alsa.id` wildcard cases), and confirm fail behavior when filter-chain load fails.

