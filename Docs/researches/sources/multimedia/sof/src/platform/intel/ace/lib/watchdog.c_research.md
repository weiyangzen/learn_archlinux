# Research: sources/multimedia/sof/src/platform/intel/ace/lib/watchdog.c

Source group: `group-026008-0e3044641140`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/intel/ace/lib/watchdog.c`

### Purpose
Implements Intel ACE platform watchdog handling in SOF, including:
- watchdog setup and per-core control (`init/enable/disable/feed`)
- timeout behavior split between primary and secondary cores
- propagation of timeout events to host (IPC4) and across cores (IDC)

Also provides no-op stubs when `adsp_watchdog` devicetree node is not enabled.

### Important symbols and configuration
- Compile gate: `#if DT_NODE_HAS_STATUS(DT_NODELABEL(adsp_watchdog), okay)`
- Device binding: `watchdog = DEVICE_DT_GET(DT_NODELABEL(adsp_watchdog))`
- Timeout config:
  - `wdt_timeout_cfg.window.max = LL_WATCHDOG_TIMEOUT_US / 1000` (us→ms conversion)
  - callback: `watchdog_timeout`
- Key functions:
  - `watchdog_init()`: installs timeout, pauses all cores, then `wdt_setup`
  - `watchdog_timeout(...)`: dispatches primary vs secondary behavior
  - `watchdog_primary_core_action_on_timeout()`: emergency IPC to host
  - `watchdog_secondary_core_action_on_timeout()`: IDC crash message to primary
  - `watchdog_secondary_core_timeout(core)`: primary core sends IPC4 notification for crashed secondary core
  - Runtime control: `watchdog_enable/disable/feed`
- IPC object reused for secondary notifications: `static struct ipc_msg secondary_timeout_ipc`

### Dependencies
- SOF/RTOS: UUID/logging, IDC, IPC messaging, LL schedule timeout macro
- IPC4 notification API: `ipc4_notification_watchdog_init`
- Zephyr watchdog API: `wdt_install_timeout`, `wdt_setup`, `wdt_feed`
- Intel ADSP platform APIs:
  - `intel_adsp_ipc_send_message_emergency`
  - `intel_adsp_watchdog_pause/resume`
  - platform IPC constants/devicetree helpers

### Integration role
- Sits at the platform layer bridging hardware watchdog events to SOF’s multi-core fault reporting path.
- Secondary-core timeout flow is two-stage:
  1. secondary core timeout callback sends IDC crash notification to primary
  2. primary IDC handler calls `watchdog_secondary_core_timeout(core)` to emit host IPC4 notification
- Primary-core timeout bypasses normal IPC queueing via emergency IPC send.

### Risks / caveats
- `watchdog_feed()` ignores return value from `wdt_feed`; feed failures are silent.
- `watchdog_init()` logs setup/install errors but does not escalate/fail-fast.
- Depends on external contract: IDC handler must call `watchdog_secondary_core_timeout()` on primary as noted in comment.
- Time base conversion (`/ 1000`) assumes `LL_WATCHDOG_TIMEOUT_US` and watchdog driver unit alignment.

### Study notes
- Verify where `LL_WATCHDOG_TIMEOUT_US` is defined and platform-specific values used.
- Trace IDC handling path for `IDC_MSG_SECONDARY_CORE_CRASHED` to confirm invocation timing and context safety.
- Compare emergency IPC path vs `ipc_msg_send(..., true)` semantics for ordering/reliability during crash conditions.


