# Research: sources/multimedia/wireplumber/src/scripts/linking/find-media-role-sink-target.lua

Source group: `group-026379-e058443793bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/README.rst`
- **Purpose:** Documents the linking pipeline: graph-change hooks schedule `rescan-for-linking`, which emits per-linkable `select-target` events, then target-selection + link-creation hooks run in order.
- **Important symbols/config:** Event names (`rescan-for-linking`, `select-target`), hook ordering (`after`/`before`), and `rescan_scheduled` flag behavior in `module-standard-event-source`.
- **Dependencies:** References C hook (`module-standard-event-source.c`) plus Lua scripts in this directory.
- **Integration role:** Serves as the execution contract for all linking scripts; ordering here explains why later hooks assume earlier flags/target decisions.
- **Risks:** Docs can drift from implementation (new hooks like audio-group/media-role-sink/rescan-on-linkable may not be fully represented).
- **Study notes:** Treat as the canonical event-flow map before reading individual scripts.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/find-audio-group-target.lua`
- **Purpose:** Early target picker that links streams to devices sharing the same `session.audio-group`.
- **Important symbols/config:** Hook `linking/find-audio-group-target` (`after = linking/find-defined-target`), `session.audio-group`, `item.node.type=device`, direction/media-type matching, `si_flags.can_passthrough`.
- **Dependencies:** `linking-utils`, `common-utils`, `audio-group-utils`; object-manager iteration over `SiLinkable`.
- **Integration role:** Runs before filter/default/best selection, so audio-group affinity can override generic routing.
- **Risks:** First-match selection (iteration-order dependent); assumes associated node exists; no explicit `local` for some loop vars could leak globals in Lua.
- **Study notes:** Compare with `get-filter-from-target.lua` which later may rewrite chosen targets to filters.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/find-best-target.lua`
- **Purpose:** Fallback chooser: picks best device target by `priority.session`, tie-broken by `item.plugged.usec`.
- **Important symbols/config:** Hook `linking/find-best-target`, skips smart filters, checks `canLink`, available routes, passthrough compatibility.
- **Dependencies:** `linking-utils`, `common-utils`, `filter-utils`.
- **Integration role:** Last major target resolver before prepare/link; catches cases not handled by explicit/default/role/filter rules.
- **Risks:** Determinism depends on property quality (`priority.session`, `item.plugged.usec`); stale/missing metadata can misroute.
- **Study notes:** Key policy point for “normal” automatic routing behavior.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/find-default-target.lua`
- **Purpose:** Selects system default source/sink target when no higher-priority hook chose one.
- **Important symbols/config:** Hook `linking/find-default-target`; `lutils.findDefaultLinkable(si)`; passthrough compatibility + `canLink`.
- **Dependencies:** `linking-utils`.
- **Integration role:** Mid-chain fallback before best-target heuristic.
- **Risks:** If defaults are stale/unavailable, silently falls through to later hooks.
- **Study notes:** Works with metadata-triggered rescans in `rescan.lua`.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/find-defined-target.lua`
- **Purpose:** Enforces explicit targets from node props or default metadata (`target.object` / `target.node`).
- **Important symbols/config:** `linking.allow-moving-streams`, `node.dont-fallback`, `node.dont-move`, `node.linger`; flags `has_defined_target`, `has_node_defined_target`.
- **Dependencies:** `linking-utils`, `common-utils`, default metadata object.
- **Integration role:** First authoritative selector in chain; can stop processing and destroy node if strict targeting fails.
- **Risks:** Strict mode (`dont-fallback`) may cause user-visible stream destruction; string vs numeric target interpretation paths are complex.
- **Study notes:** Central for “move stream” behavior and error semantics sent to clients.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/find-filter-target.lua`
- **Purpose:** For smart filter nodes, selects their filter-defined target directly.
- **Important symbols/config:** `findFilterTarget()`, `node.link-group`, smart-filter checks, `node.dont-fallback` + `node.linger` error/destroy behavior.
- **Dependencies:** `linking-utils`, `common-utils`, `filter-utils`.
- **Integration role:** Special-case routing for smart filters before generic hooks.
- **Risks:** If filter target missing and `dont-fallback` set, nodes can be destroyed; behavior sensitive to filter metadata correctness.
- **Study notes:** Pairs with `get-filter-from-target.lua` (which handles non-filter streams targeting via filters).

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/find-media-role-sink-target.lua`
- **Purpose:** For virtual role-based loopback output streams, picks preferred sink target from link-group peer metadata.
- **Important symbols/config:** Requires `media.class=Stream/Output/Audio`, virtual node, `node.link-group`; reads `policy.role-based.preferred-target`; looks up by `node.name` then `node.nick`.
- **Dependencies:** `linking-utils`, `common-utils`.
- **Integration role:** Role-policy-specific override between defined/media-role and generic fallback.
- **Risks:** Hard dependency on matching input node in same link group; target lookup is name/nick-based and may be ambiguous.
- **Study notes:** Complements media-role policy link management in `rescan-media-role-links.lua`.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/find-media-role-target.lua`
- **Purpose:** Routes streams by `media.role` to devices advertising matching `device.intended-roles`.
- **Important symbols/config:** Parses JSON in `device.intended-roles`; direction/media-type constrained iteration.
- **Dependencies:** `common-utils`, `linking-utils`, `Json.Raw(...):parse()`.
- **Integration role:** Role-aware selector before default/best fallback.
- **Risks:** Assumes valid JSON; no conflict resolution beyond first matching candidate.
- **Study notes:** Candidate ordering matters; verify object-manager order semantics when debugging role routing.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/find-user-target.lua.example`
- **Purpose:** Template for user-injectable pre-hook to implement custom target policy.
- **Important symbols/config:** Hook name `linking/sample-find-user-target`, `before = linking/find-defined-target`, writes `event:set_data("target", target)`.
- **Dependencies:** `linking-utils`.
- **Integration role:** Extension point for deployments to override stock policy without patching core scripts.
- **Risks:** Example is intentionally incomplete; careless custom logic can bypass compatibility checks.
- **Study notes:** Custom hooks should still honor `canLink`/passthrough checks for safety.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/get-filter-from-target.lua`
- **Purpose:** Post-processes selected target: rewrites to an appropriate filter target (specific or default) when applicable.
- **Important symbols/config:** Skips role-policy targets, smart-filter subjects, audio-group targets, and defined targetable smart filters; uses `futils.get_filter_from_target`.
- **Dependencies:** `linking-utils`, `common-utils`, `filter-utils`.
- **Integration role:** Bridge between plain target selection and filter graph insertion.
- **Risks:** `target_picked` is used without local initialization (global/nil behavior risk); multiple bypass branches make behavior subtle.
- **Study notes:** Important for understanding why final link endpoint may differ from earlier chosen device.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/link-target.lua`
- **Purpose:** Final async linker: creates and (usually) activates `si-standard-link` between subject and selected target.
- **Important symbols/config:** Failure retry guard (`failed_peer_id`, `failed_count > 5`), direction mapping (`out_item`/`in_item`), `exclusive`, `passthrough`, role-policy link properties.
- **Dependencies:** `linking-utils`, `common-utils`, `SessionItem("si-standard-link")`, async activation callbacks.
- **Integration role:** Terminal step of `select-target` chain; persists link state in per-stream flags and handles client errors.
- **Risks:** Flag bookkeeping is stateful and easy to desync on edge failures; role-policy links skip immediate activation path.
- **Study notes:** Read with `prepare-link.lua` and `rescan-media-role-links.lua` for full lifecycle.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/mpris-pause.lua`
- **Purpose:** On sink removal, pauses matched MPRIS media players and temporarily suppresses rescans to avoid rerouting race/noise.
- **Important symbols/config:** Setting `linking.pause-playback`; `RESCAN_DELAY_MSEC`; hooks for link tracking, pause on `session-item-removed`, and rescan suppression.
- **Dependencies:** `common-utils`, `linking-utils`, `mpris` plugin, `Core.sync`, `Core.timeout_add`, object managers (`node`, `link`, `client`).
- **Integration role:** Cross-policy safeguard coordinating link graph changes with app playback state.
- **Risks:** Matching heuristics (PID/app-id) can miss or misidentify players; asynchronous pause completion can delay rescans.
- **Study notes:** Stateful module (`pending_ops`, `need_rescan`, link maps) should be audited for lifecycle resets on enable/disable.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/prepare-link.lua`
- **Purpose:** Pre-link gatekeeper: handles relink/removal rules, availability/exclusive constraints, and client error behavior when no usable target.
- **Important symbols/config:** `node.dont-reconnect`, `node.exclusive`, `item.node.encoded-only`, `node.linger`; checks existing `peer_id`; updates `event target`.
- **Dependencies:** `linking-utils`, `common-utils`, link lookup/removal helpers.
- **Integration role:** Normalizes link state before `link-target` executes; enforces reconnect semantics.
- **Risks:** Complex branching around `was_handled`, reconnect, linger can produce non-obvious “wait” vs “destroy” outcomes.
- **Study notes:** Critical for understanding why a stream may remain unlinked without immediate hard failure.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/rescan-media-role-links.lua`
- **Purpose:** Re-evaluates and applies actions (`cork`/`mix`/`duck`) for role-policy links when such links or suspend metadata change.
- **Important symbols/config:** `is.role.policy.link`, `target.media.class`, metadata key `suspend.playback`, duck level `linking.role-based.duck-level`, priority link (`pmrl`).
- **Dependencies:** `linking-utils`, `common-utils`, async link activation/deactivation, node param `Props.volume`.
- **Integration role:** Runtime policy controller for coexistence/prioritization among role-based links.
- **Risks:** Volume restore/duck correctness depends on locating counterpart loopback node; async activations require careful pending-count handling.
- **Study notes:** This script owns policy-link activation, which is why `link-target.lua` skips immediate activation for them.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/rescan-on-linkable.lua`
- **Purpose:** Dedicated trigger to schedule full linking rescan whenever linkable items are added/removed.
- **Important symbols/config:** Hook `linking/rescan-trigger-on-linkable-added-removed`; can be disabled via profile (`hooks.linking.rescan-on-linkable = disabled`).
- **Dependencies:** Standard event source `schedule-rescan`.
- **Integration role:** Broad graph-change trigger complementing more specific triggers in `rescan.lua`.
- **Risks:** Potentially increases rescan frequency on churn-heavy graphs.
- **Study notes:** Newer (2026) behavior; verify interaction/duplication with `linking/linkable-added-immediate`.

### FILE: `sources/multimedia/wireplumber/src/scripts/linking/rescan.lua`
- **Purpose:** Core orchestration for rescans, linkable add/remove handling, cleanup, smart-filter disable behavior, and selected policy toggles.
- **Important symbols/config:** Hooks: `linkable-removed`, `linkable-added-immediate`, `rescan`, `rescan-trigger`, BlueZ delay logic, move-setting dynamic hook; state `handles.rescan_enabled`, `handles.timeout_source`.
- **Dependencies:** `linking-utils`, `common-utils`, `filter-utils`, settings (`linking.allow-moving-streams`), event source/object managers.
- **Integration role:** Main control plane tying graph events to `select-target` emission and stale-link cleanup.
- **Risks:** Many interacting triggers can cause ordering/race complexity; immediate-add fast path may diverge from full-rescan outcomes.
- **Study notes:** Start here for end-to-end behavior, then drill into selector hooks and `prepare/link` terminal stages.

