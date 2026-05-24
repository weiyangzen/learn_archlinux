# Research: sources/multimedia/sof/src/audio/pipeline/pipeline-schedule.c

Source group: `group-025788-ffa23fc08189`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/pipeline/CMakeLists.txt`
- Purpose: Registers the pipeline engine source set into the `sof` target.
- Important symbols/config: `add_local_sources(sof ...)` with `pipeline-graph.c`, `pipeline-stream.c`, `pipeline-params.c`, `pipeline-xrun.c`, `pipeline-schedule.c`.
- Dependencies: Build depends on these five translation units being present and compatible.
- Integration role: This is the compilation entrypoint for pipeline core logic.
- Risks: Missing/renamed files silently break pipeline feature linkage at build time.
- Study notes: Use this file as the canonical list of “core pipeline engine” implementation files.

## `sources/multimedia/sof/src/audio/pipeline/README.md`
- Purpose: High-level architecture guide for SOF pipeline graph, scheduling, trigger lifecycle, LL/DP execution domains, and XRUN handling.
- Important symbols/config: Describes `pipeline_new/connect/complete/prepare/free`, `pipeline_trigger`, `pipeline_copy`, `pipeline_xrun*`, `COMP_STATE_*`, `COMP_TRIGGER_*`, `CONFIG_ZEPHYR_DP_SCHEDULER`, `TASK_DP_STACK_SIZE`.
- Dependencies: Conceptually ties pipeline code to components, buffers, scheduler tasks, IPC3/IPC4 behavior, and Zephyr DP threads.
- Integration role: Documentation bridge between topology IPC flow and runtime graph execution.
- Risks: Some behavior in docs can drift from code (notably XRUN auto-recovery discussion vs compile-time flags).
- Study notes: Treat this as architecture intent; verify runtime details in `pipeline-stream.c`, `pipeline-schedule.c`, and `pipeline-xrun.c`.

## `sources/multimedia/sof/src/audio/pipeline/pipeline-graph.c`
- Purpose: Graph lifecycle and traversal primitives: creation, connection/disconnection, completion, reset, teardown, DAI endpoint lookup, and mailbox position-slot management.
- Important symbols/config:
  - `pipeline_posn_shared`, `pipeline_posn_offset_get/put`, `pipeline_posn_init` for mailbox position offset allocation under spinlock.
  - `pipeline_new()` allocates `struct pipeline`, trace context, IPC msg object for stream position notifications.
  - `pipeline_connect()/pipeline_disconnect()` attach/detach `comp_buffer` with IRQ/mutex guarded list ops.
  - `pipeline_complete()` assigns `current->pipeline`, propagates period/priority, transitions to `COMP_STATE_READY`.
  - `pipeline_reset()` + `pipeline_comp_reset()` handle cross-pipeline reset rules (IPC3/IPC4 and scheduler-direction conditions).
  - `pipeline_for_each_comp()` recursive walker with `audio_buffer.walking` cycle guard.
  - `pipeline_get_dai_comp()` and IPC4-only `pipeline_get_dai_comp_latency()` endpoint/latency traversal.
- Dependencies: `component_ext`, `buffer`, IPC registry helpers (`ipc_get_ppl_comp`, src/sink lookup), scheduler comparison helpers, spinlock/IRQ abstractions.
- Integration role: Foundational graph utility layer used by params/trigger/copy/xrun modules.
- Risks:
  - `pipeline_posn_offset_put()` trusts caller offset indexing.
  - Recursive walk correctness depends on buffer walking flags and proper skip conditions.
  - IPC4 latency path has same-core limitation workaround and may return incomplete data cross-core.
- Study notes: Understand `pipeline_for_each_comp()` first; most other modules build behavior by plugging different callbacks into this traversal.

## `sources/multimedia/sof/src/audio/pipeline/pipeline-params.c`
- Purpose: Parameter propagation/negotiation and prepare-phase execution across connected components and buffers.
- Important symbols/config:
  - `pipeline_params()` runs three passes: fetch DAI HW params, propagate HW params to buffers, then run component `.params()`.
  - `pipeline_comp_params_neg()` negotiates branch params and rejects active conflicts (`-EINVAL`) based on frame format/rate checks.
  - `pipeline_update_buffer_pcm_params()` snapshots effective buffer stream format back into host params.
  - `pipeline_prepare()` resets buffer positions and invokes `comp_prepare()` graph-wide.
  - `pipeline_comp_prepare()` initializes LL task (`pipeline_comp_ll_task_init`) for LL-domain components.
- Dependencies: Buffer param APIs (`buffer_set_params`, `buffer_params_match`), DAI hw-param access, component callbacks (`comp_params`, `comp_prepare`), IPC4 module ID routing rules.
- Integration role: Converts host PCM requests into internally consistent pipeline/runtime config before trigger/start.
- Risks:
  - Conflict checks in active pipelines are intentionally narrow; some mismatches may surface later.
  - Cross-pipeline propagation is direction- and IPC-version-sensitive; misconfiguration can be silent if branches are skipped.
- Study notes: Track the three-pass flow in `pipeline_params()` to understand why hw-derived values can override initial host values.

## `sources/multimedia/sof/src/audio/pipeline/pipeline-schedule.c`
- Purpose: Runtime scheduling control for LL pipeline tasks and optional DP per-component tasks.
- Important symbols/config:
  - `pipeline_task()` main scheduled loop: handles pending trigger commands, XRUN recovery checks, then `pipeline_copy()`.
  - `pipeline_task_cmd()` maps trigger command outcomes to scheduler states (`RUNNING`, `RESCHEDULE`, `COMPLETED`).
  - `pipeline_task_init()` allocates and initializes LL task metadata (`SOF_SCHEDULE_LL_TIMER` or `SOF_SCHEDULE_LL_DMA`).
  - `pipeline_schedule_triggered()` atomically starts/stops connected pipelines based on trigger type.
  - `pipeline_schedule_copy()` avoids duplicate scheduling and aligns against `sched_prev/sched_next`.
  - DP mode (`CONFIG_ZEPHYR_DP_SCHEDULER`): `pipeline_comp_dp_task_init()` and `dp_task_run()` for module_adapter processing threads.
- Dependencies: LL/DP scheduler APIs, task framework, system agent panic control, module adapter processing entrypoints.
- Integration role: Executes pipeline control-plane decisions in real-time tasking context.
- Risks:
  - Complex trigger state fields (`pending`, `aborted`, `delay`, `host`) are race-sensitive.
  - Incorrect connected-pipeline ordering can cause inconsistent startup/stop sequencing.
- Study notes: Read together with `pipeline_stream.c` trigger generation; this file is where trigger intents become scheduler behavior.

## `sources/multimedia/sof/src/audio/pipeline/pipeline-stream.c`
- Purpose: Stream-time data movement (`pipeline_copy`), trigger orchestration, cross-pipeline trigger propagation rules, and timestamp reporting.
- Important symbols/config:
  - `pipeline_copy()` direction logic: playback starts from sink upstream; capture from source downstream.
  - `pipeline_comp_copy()` enforces active/same-pipeline checks and performs `comp_copy()` pre/post traversal based on direction.
  - `pipeline_trigger()` (non-library path) offloads/prepares trigger handling, supports XRUN path, PRE_* two-stage trigger, and connected pipeline list triggering.
  - `pipeline_trigger_run()` executes per-component trigger walk, optional PRE delay handling (DAI init delay), then scheduling side effects.
  - IPC3-only heuristic `pipeline_should_report_enodata_on_trigger()` can return `-ENODATA` for blocked dailess capture starts.
  - Dynamic clock control (`CONFIG_KCPS_DYNAMIC_CLOCK_CONTROL`): `pipeline_cps_rebalance()` adjusts per-core KCPS budget based on active/prepared components.
  - `pipeline_get_timestamp()` combines host and DAI timestamps and sets resolution.
- Dependencies: Component trigger/copy interfaces, scheduler linkage from `pipeline-schedule.c`, IPC component registry, DAI/copier/module_adapter internals.
- Integration role: Core runtime control-plane/data-plane bridge for active streaming.
- Risks:
  - Trigger propagation differs sharply IPC3 vs IPC4; wrong assumptions can break multi-pipeline synchronization.
  - XRUN host-origin backtracking assumes reachable active linkage; failure path logs “should never occur”.
  - KCPS rebalance relies on state snapshots and can be sensitive around transition windows.
- Study notes: Most externally visible stream behavior (start/stop timing, no-data responses, copy ordering) is decided here.

## `sources/multimedia/sof/src/audio/pipeline/pipeline-xrun.c`
- Purpose: XRUN signaling, host notification (IPC3), trigger-time XRUN handling, and recovery policy.
- Important symbols/config:
  - `NO_XRUN_RECOVERY` is set to `1`, so `pipeline_xrun_recover()` currently resets pipeline and returns `-EINVAL` (firmware-side auto-recovery disabled).
  - `pipeline_xrun_handle_trigger()` special-cases START/STOP when pipeline is paused in XRUN state.
  - `pipeline_xrun()` debounces repeated XRUN, triggers `COMP_TRIGGER_XRUN`, and in IPC3 sends stream-posn XRUN notification via mailbox + IPC message.
  - `pipeline_xrun_set_limit()` stores usec limit only.
- Dependencies: Trigger path (`pipeline_trigger`), pipeline reset/prepare path, IPC3 stream position messaging.
- Integration role: Central XRUN policy gate; influences whether pipeline task can self-heal or must defer to host/external recovery.
- Risks:
  - With `NO_XRUN_RECOVERY=1`, automatic recovery is intentionally disabled; callers must handle failure path correctly.
  - IPC3/IPC4 behavior diverges significantly (position notification path is IPC3-specific).
- Study notes: Confirm product expectations for XRUN recovery mode before debugging “pipeline stopped after XRUN” cases.

