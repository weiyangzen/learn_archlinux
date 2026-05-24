# Research: sources/multimedia/wireplumber/src/scripts/default-nodes/find-selected-default-node.lua

Source group: `group-026376-8f5ea9fba732`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/wireplumber/src/scripts/default-nodes/README.rst](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/default-nodes/README.rst)
- Purpose: documents the default-node selection pipeline (audio sink/source, video source), event flow, and hook ordering.
- Important symbols/configuration: `rescan-for-default-nodes`, `select-default-node`, metadata keys `default.*` and `default.configured.*`, event data keys `available-nodes`, `selected-node`, `selected-node-priority`.
- Dependencies: WirePlumber hook/event framework and `module-standard-event-source.c` behavior (`rescan_scheduled` reset).
- Integration role: authoritative map for how individual Lua hooks cooperate and in what sequence priority overrides are expected.
- Risks: docs and code can drift (especially hook ordering and trigger conditions), which would make debugging priority decisions harder.
- Study notes: use this as the execution contract; verify each Lua hook against listed order when tracing regressions.

## [sources/multimedia/wireplumber/src/scripts/default-nodes/apply-default-node.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/default-nodes/apply-default-node.lua)
- Purpose: finalizer hook that writes selected default node into `default` metadata.
- Important symbols/configuration: hook `default-nodes/apply-default-node`; event `select-default-node`; property `default-node.type`; key `default.<type>`.
- Dependencies: metadata object manager (`get-object-manager`, `"metadata"`), metadata name `"default"`, JSON serialization via `Json.Object`.
- Integration role: consumes upstream selection result (`selected-node`) after finder hooks and materializes it as active default state.
- Risks: clearing behavior (`metadata:set(..., nil, nil)`) removes default when no candidate exists; can cause transient “no default” windows if rescans race with device changes.
- Study notes: this file does not compute priority; it only commits outcome, so selection issues are upstream.

## [sources/multimedia/wireplumber/src/scripts/default-nodes/find-best-default-node.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/default-nodes/find-best-default-node.lua)
- Purpose: fallback selector choosing best available node by session and route priority.
- Important symbols/configuration: hook `default-nodes/find-best-default-node`; `selected-route-priority > 15000` short-circuit; tie-break on route priority.
- Dependencies: `node-utils` (`get_session_priority`, `get_route_priority`), parsed `available-nodes` JSON.
- Integration role: runs after user-current and stored-preference hooks; only overrides if it finds a higher-priority candidate.
- Risks: magic thresholds (`15000`) and boosted priority schemes can be fragile if priority scales change; special-case skip of `Audio/Sink` for `audio.source` can still be bypassed if earlier hooks pinned a sink.
- Study notes: this is the policy core for automatic choice; inspect here first for “wrong device auto-selected” reports.

## [sources/multimedia/wireplumber/src/scripts/default-nodes/find-selected-default-node.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/default-nodes/find-selected-default-node.lua)
- Purpose: gives strong preference to currently configured user choice (`default.configured.*`).
- Important symbols/configuration: hook `default-nodes/find-selected-default-node`; priority boost `30000 + session_priority`.
- Dependencies: `node-utils`, metadata lookup in `"default"` store, JSON parse of metadata value.
- Integration role: first-stage preference hook for `select-default-node`; intended to dominate automatic heuristics.
- Risks: no nil-check after metadata lookup (`metadata_om:lookup`), so missing metadata object could cause runtime error on `metadata:find`.
- Study notes: “current choice wins” behavior is implemented by additive boost, not absolute lock; another hook could still override with higher numeric priority.

## [sources/multimedia/wireplumber/src/scripts/default-nodes/rescan.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/default-nodes/rescan.lua)
- Purpose: triggers rescans on graph/metadata/device-route changes, then emits one `select-default-node` event per category.
- Important symbols/configuration: hooks `default-nodes/rescan-trigger` and `default-nodes/rescan`; categories `audio.sink`, `audio.source`, `video.source`; media-class filters and port directions.
- Dependencies: `linking-utils` (`haveAvailableRoutes`), session-item/device object managers, event dispatcher.
- Integration role: entry point that builds `available-nodes` candidate sets and starts the selection pipeline.
- Risks: candidate class list for `audio.source` includes `"Audio/Sink"`; correctness depends on later hook filtering. Frequent `device-params-changed` can increase rescan churn.
- Study notes: `collectAvailableNodes` is the eligibility gate (ports + route availability); missing candidates usually originate here.

## [sources/multimedia/wireplumber/src/scripts/default-nodes/state-default-nodes.lua](/home/sansha/Github/learn_archlinux/sources/multimedia/wireplumber/src/scripts/default-nodes/state-default-nodes.lua)
- Purpose: persists and restores user default-node history, and uses that history in selection.
- Important symbols/configuration: hooks `find-stored-default-node`, `store-configured-default-nodes`, `metadata-added`; setting `node.restore-default-targets`; stored key scheme `default.configured.<type>[.<index>]`.
- Dependencies: `State("default-nodes")` persistence API, `node-utils`, metadata events/objects, `Settings.subscribe`.
- Integration role: bridges runtime metadata and durable state, enabling preference continuity across restarts.
- Risks: ordering/shape of stored keys is subtle; bugs here can silently bias selection history. When setting disabled, all related hooks are removed, changing selection behavior significantly.
- Study notes: ranking uses recency via `20001 - i` boost; current configured value (other file) still has higher boost (`30000+`), defining precedence between “current” and “historical” preferences.

