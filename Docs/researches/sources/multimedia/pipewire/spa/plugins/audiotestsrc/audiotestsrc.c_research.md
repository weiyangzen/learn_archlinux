# Research: sources/multimedia/pipewire/spa/plugins/audiotestsrc/audiotestsrc.c

Source group: `group-025581-880f29333d9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/audiotestsrc/audiotestsrc.c`

**Purpose**
Implements the SPA `Node` for an audio test source (`Audio/Source`) that produces synthetic raw PCM buffers on one output port, with runtime-configurable properties and timer/clock-driven scheduling.

**Important symbols/configuration**
- Core state: `struct impl`, `struct port`, `struct props`, `struct buffer`.
- Defaults: `DEFAULT_RATE=48000`, `DEFAULT_CHANNELS=2`, `DEFAULT_FREQ=440.0`, `DEFAULT_VOLUME=1.0`, `DEFAULT_WAVE=WAVE_SINE`.
- Params exposed:
  - Node-level: `SPA_PARAM_PropInfo`, `SPA_PARAM_Props`, `SPA_PARAM_IO` (`SPA_IO_Clock`, `SPA_IO_Position`).
  - Port-level: `SPA_PARAM_EnumFormat`, `SPA_PARAM_Format`, `SPA_PARAM_Buffers`, `SPA_PARAM_Meta`, `SPA_PARAM_IO` (`SPA_IO_Buffers`, `SPA_IO_Control`).
- Format negotiation: accepts raw audio `{S16,S32,F32,F64}` with arbitrary positive rate/channels; computes `bpf`.
- Processing path:
  - `impl_node_send_command(Start/Pause/Suspend)` toggles running.
  - `impl_node_process()` handles control updates, buffer reuse, and pull-mode generation when `following`.
  - Timer callback `on_output()` generates buffer and signals readiness.
- Timing/clock:
  - Uses `timerfd` via `spa_system_*`.
  - `following` mode is enabled when graph `position->clock.id != clock->id`.

**Dependencies**
- SPA core APIs: node, pod/param builders/parsers, IO structs, hook/event system.
- Loop/system support: `spa_loop`, `spa_system` for timerfd-based scheduling.
- Local dependency: `#include "render.c"` for sample rendering functions.

**Integration role**
- Main plugin implementation behind exported factory `spa_audiotestsrc_factory`.
- Acts as an RT-capable live source node (`SPA_NODE_FLAG_RT`, `SPA_PORT_FLAG_LIVE`) for PipeWire graphs requiring synthetic input.

**Risks / caveats**
- `wave` property is advertised (sine/square labels) but rendering path only assigns `sine_funcs`; square generation is not implemented.
- `process_control()` updates frequency/volume only; wave control is not handled there.
- Very large allowed frequency range (`0..50,000,000`) can alias heavily at typical sample rates.
- Output buffer handling is strict; exhaustion yields `-EPIPE` and timer disable until buffers are recycled.

**Study notes**
- Good reference for SPA node lifecycle: init, param enum/set, port format negotiation, buffer ownership, callbacks.
- Clear example of combining push (timer ready callback) and pull (`following`) behavior in one source node.

---

## `sources/multimedia/pipewire/spa/plugins/audiotestsrc/meson.build`

**Purpose**
Build script defining the `spa-audiotestsrc` shared library plugin.

**Important symbols/configuration**
- Sources: `['audiotestsrc.c', 'plugin.c']`.
- Build target: `shared_library('spa-audiotestsrc', ...)`.
- Install path: `spa_plugindir / 'audiotestsrc'`.

**Dependencies**
- `spa_dep` (SPA framework linkage).
- `mathlib` (needed by sine generation in `render.c` via `sin()`/`math.h`).

**Integration role**
- Produces installable SPA plugin artifact discoverable by PipeWire/SPA loader.

**Risks / caveats**
- `render.c` is not listed directly because it is textually included by `audiotestsrc.c`; this pattern can hide compile-unit boundaries for newcomers.

**Study notes**
- Minimal Meson definition; useful as template for small SPA plugin modules.

---

## `sources/multimedia/pipewire/spa/plugins/audiotestsrc/plugin.c`

**Purpose**
Exports the plugin entrypoint that enumerates available handle factories.

**Important symbols/configuration**
- `spa_handle_factory_enum(...)` returns `spa_audiotestsrc_factory` at index `0`.
- `SPA_EXPORT` marks symbol for dynamic loader visibility.
- `SPA_LOG_TOPIC_ENUM_DEFINE_REGISTERED` sets up log topic enum registration.

**Dependencies**
- SPA plugin/log headers.
- External factory symbol from `audiotestsrc.c`: `spa_audiotestsrc_factory`.

**Integration role**
- Loader-facing shim: without this file, the shared object would not expose the standard SPA factory enumeration API.

**Risks / caveats**
- Single-factory plugin; index protocol must remain consistent with SPA loader expectations.

**Study notes**
- Canonical SPA plugin boilerplate for factory enumeration.

---

## `sources/multimedia/pipewire/spa/plugins/audiotestsrc/render.c`

**Purpose**
Defines PCM rendering functions used by the source node to synthesize sine wave samples for multiple sample formats.

**Important symbols/configuration**
- Macro generator: `DEFINE_SINE(type, scale)` creates format-specific renderers.
- Constants: `M_PI_M2f = 2π`.
- Render table: `static const render_func_t sine_funcs[]` maps format index to function.
- Uses `this->props.freq`, `this->props.volume`, `this->port.current_format.info.raw.{rate,channels}`, and phase `this->port.accumulator`.

**Dependencies**
- `math.h` (`sin`).
- Type/context from `audiotestsrc.c` (`struct impl`, `render_func_t`) due to textual inclusion.

**Integration role**
- Called from `make_buffer()` through `port->render_func`, selected during format setup in `port_set_format()`.

**Risks / caveats**
- Only sine waveform implementation exists; no square function despite public wave type enum/labels.
- Phase accumulator wrap logic is simple and stable, but high frequencies still alias per Nyquist limits.

**Study notes**
- Efficient small-footprint pattern for multi-format DSP via macro-generated functions and dispatch table.

