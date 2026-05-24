# Research: sources/gaming/wine/libs/fluidsynth/src/bindings/fluid_ladspa.h

Source group: `group-020048-b0ef738189fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/fluidsynth/src/bindings/fluid_ladspa.h`

### Purpose
Public/internal header declaring the LADSPA effect host interface used by FluidSynth. It defines lifecycle, runtime, and host-port wiring APIs for a `fluid_ladspa_fx_t` processing object.

### Important symbols / configuration
- `fluid_ladspa_fx_t *new_fluid_ladspa_fx(fluid_real_t sample_rate, int buffer_size);`
  - Constructor for an effect host instance with initial DSP timing/buffer config.
- `void delete_fluid_ladspa_fx(fluid_ladspa_fx_t *fx);`
  - Destructor.
- `int fluid_ladspa_set_sample_rate(fluid_ladspa_fx_t *fx, fluid_real_t sample_rate);`
  - Runtime sample-rate reconfiguration.
- `void fluid_ladspa_run(fluid_ladspa_fx_t *fx, int block_count, int block_size);`
  - Main processing entry; executes DSP over blocks.
- `int fluid_ladspa_add_host_ports(...);`
  - Binds host audio/control buffers into LADSPA host ports:
  - `prefix` likely used for naming/port namespace.
  - `num_buffers`, `buffers[]`, `buf_stride` define host buffer layout.

### Dependencies
- Includes `fluid_sys.h`, which likely provides:
  - `fluid_real_t`
  - forward/type definition of `fluid_ladspa_fx_t`
  - platform/system macros.
- No direct LADSPA headers here; this file is an API boundary and keeps dependencies minimal.

### Integration role
- Sits between FluidSynth core audio path and LADSPA plugin processing.
- Expected call flow in host code:
  1. `new_fluid_ladspa_fx(...)`
  2. `fluid_ladspa_add_host_ports(...)` (and/or other setup in implementation)
  3. repeated `fluid_ladspa_run(...)`
  4. optional `fluid_ladspa_set_sample_rate(...)` on reconfigure
  5. `delete_fluid_ladspa_fx(...)`.

### Risks / caveats
- Raw pointer lifecycle: no ownership safety; misuse can leak or UAF.
- Buffer contract is implicit (`num_buffers`, `buf_stride`, `block_size`): mismatch risks OOB access or channel misrouting.
- `int` return codes are undocumented here; callers must inspect implementation for error semantics.
- Reconfiguration timing (`set_sample_rate` vs active `run`) may have thread-safety/state-transition hazards.

### Study notes
- Next file to inspect for concrete behavior: corresponding implementation (`fluid_ladspa.c`/similar) to confirm:
  - error code meanings,
  - expected buffer interleaving/stride rules,
  - thread-safety guarantees,
  - when/why `prefix` is required.

