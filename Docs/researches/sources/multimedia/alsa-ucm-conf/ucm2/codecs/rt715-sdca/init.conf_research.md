# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt715-sdca/init.conf

Source group: `group-023102-2b8a1cca1176`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt715-sdca/init.conf`

### Purpose
Initial ALSA UCM2 boot-time mixer setup for the RT715-SDCA codec path (noted here as RT714-compatible naming), focused on capture routing, capture enable state, gain, and mic LED linkage.

### Important symbols/configuration
- `BootSequence [...]`: Ordered mixer control writes via `cset`.
  - `rt714 FU0A Capture Switch = 0`: Disables one capture function unit path.
  - `rt714 ADC 22 Mux = 'DMIC3'`
  - `rt714 ADC 23 Mux = 'DMIC4'`
  - `rt714 FU02 Capture Switch = 1`: Enables the active capture path.
  - `rt714 FU02 Capture Volume = 47`: Sets initial capture gain level.
- `Macro [{ SetLED { ... } }]`:
  - `LED="mic"`, `Action="attach"`, `CtlId="rt714 FU02 Capture Switch"`.
  - Binds mic LED behavior to the FU02 capture switch control.

### Dependencies
- ALSA UCM2 parser and `cset` support.
- Matching kernel/ASoC control names exactly as referenced (`rt714 ...` controls must exist).
- LED integration support for UCM `SetLED` macro behavior.

### Integration role
- Acts as codec-specific initialization under `ucm2/codecs/rt715-sdca/`.
- Provides deterministic capture defaults before higher-level use-case profiles/devices are activated.
- Ensures UI/indicator alignment by attaching mic LED to the effective capture switch.

### Risks
- Control-name mismatch (driver/firmware naming drift) will break init steps silently or partially.
- Fixed volume `47` may be suboptimal across hardware variants/noise environments.
- Hard-coded DMIC mux selection (`DMIC3/DMIC4`) assumes platform wiring compatibility.
- LED attach to FU02 only reflects that control’s state, not necessarily all possible capture paths.

### Study notes
- Verify actual control availability with `amixer/snd_ctl` on target hardware.
- Confirm FU0A vs FU02 path intent in related profile files to understand why one path is forced off.
- Trace where this `init.conf` is included by higher-level UCM verb/device configs to map full startup behavior.

