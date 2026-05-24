# Research: sources/multimedia/alsa-utils/alsactl/wait.c

Source group: `group-023217-13f2a308b501`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/alsactl/wait.c`

### Purpose
Implements `wait_for_card(long long timeout, int cardno)`, an event-driven wait loop for ALSA card readiness during boot/restore flow. It watches the card-level control element named `.Boot` and exits when restore is complete, timeout is reached, or waiting is unnecessary.

### Important symbols and configuration
- `wait_for_card(timeout, cardno)`: main entry point.
- ALSA control target: device string `hw:%d` (from `cardno`), opened read-only via `snd_ctl_open`.
- Boot metadata source: `.Boot` control element on `SND_CTL_ELEM_IFACE_CARD`.
- Expected element schema:
  - type: `SND_CTL_ELEM_TYPE_INTEGER64`
  - count: `>= 3`
- Internal helpers/macros (declared elsewhere):
  - `check_boot_params_validity(...)`: can supply `boot_synctime`, `valid`, `restored`.
  - `read_boot_params(...)`: reads boot/sync/restore timestamps.
  - `validate_boot_time(...)`: checks whether boot wait window is still valid.
  - `DEFAULT_SYNC_TIME`, `dbg(...)`, `error(...)`.
- Timing:
  - uses `CLOCK_MONOTONIC_RAW` for elapsed wait tracking.
  - compares some values against timestamp fields from `.Boot`, with a `+1s` safety allowance.

### Dependencies
- ALSA userspace API: `<alsa/asoundlib.h>` (`snd_ctl_*`, element info/value/event operations).
- Local headers: `aconfig.h`, `version.h`, `alsactl.h`.
- C/POSIX libs: `stdio.h`, `stdlib.h`, `errno.h`, `time.h`.

### Integration role
This is a synchronization gate in `alsactl` boot path: it delays subsequent restore-related actions until firmware/UCM boot state indicates readiness (or safe timeout fallback). It also short-circuits when:
- `.Boot` is absent,
- boot params are invalid/already restored,
- timeout elapses.

That behavior keeps boot robust across cards with and without boot-coordination support.

### Risks and edge cases
- Time-domain mismatch: loop uses monotonic clock, while `.Boot` fields may be wallclock-like; code acknowledges this with a safety second, but mismatch still risks early/late exit.
- Schema coupling: strict dependence on `.Boot` name/type/count; driver/UCM deviations skip wait or hard-fail (`-EINVAL`).
- Dynamic timeout mutation: `timeout` may shrink to element `sync_time`; safe but can alter operator expectations.
- Event handling is filtered correctly, but readiness still relies on periodic re-read, not event payload content.

### Study notes
- Compare semantics with referenced alsa-lib UCM `boot_wait()` for consistency guarantees.
- Verify how `read_boot_params` maps INTEGER64 slots (`boot_time`, `sync_time`, `restore_time`) to confirm assumptions.
- Check call sites to see whether non-fatal “skip wait” paths are expected for all hardware classes.

