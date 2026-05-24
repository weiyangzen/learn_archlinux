# Research: sources/multimedia/pipewire/spa/plugins/videotestsrc/videotestsrc.c

Source group: `group-025602-f38ee88bf3ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/plugins/videotestsrc/draw.c`

- **Purpose:** Pixel-generation backend for test patterns; writes frame data for supported raw formats.
- **Important symbols/configuration:**
  - `Color` enum + static `colors[]` palette for SMPTE-style bars and PLUGE shades.
  - `Pixel {R,G,B,Y,U,V}` with lazy YUV precompute via `init_colors()` and `update_yuv()`.
  - `DrawingData` carries line pointer, dimensions, stride, and a format-specific `draw_pixel` function.
  - Format writers: `draw_pixel_rgb()` and packed `draw_pixel_uyvy()` (Y shared per pair, chroma on even pixel).
  - Pattern entrypoints: `draw_smpte_snow()` and `draw_snow()`, dispatched by `draw()`.
- **Dependencies:** Uses `struct impl`, `struct port`, SPA video format constants, and `this->props.pattern` from `videotestsrc.c`; uses `rand()` for noise.
- **Integration role:** Included directly by `videotestsrc.c` (`#include "draw.c"`), then called through `fill_buffer() -> draw()`.
- **Risks:**
  - Lazy init sentinel `if (colors[WHITE].Y != 0)` is non-thread-safe if multiple instances initialize concurrently.
  - Strong reliance on correct negotiated stride/width and format assumptions (only RGB/UYVY paths).
  - `rand()` noise is global-state PRNG and non-deterministic unless externally seeded.
- **Study notes:** Good place to inspect exact pattern geometry (2/3, 3/4 splits; 7-bar sections; PLUGE blocks) and packed UYVY write semantics.

---

## FILE: `sources/multimedia/pipewire/spa/plugins/videotestsrc/meson.build`

- **Purpose:** Build/install definition for the SPA videotestsrc plugin shared object.
- **Important symbols/configuration:**
  - Sources: `videotestsrc.c`, `plugin.c`.
  - Output library: `spa-videotestsrc`.
  - Install path: `${spa_plugindir}/videotestsrc`.
  - Dependencies: `spa_dep`, `pthread_lib`.
- **Dependencies:** Meson project-level variables (`spa_dep`, `spa_plugindir`, `pthread_lib`) must be provided by parent build.
- **Integration role:** Produces loadable SPA plugin artifact discovered by PipeWire/SPA plugin loader.
- **Risks:** `draw.c` is not listed because it is textually included; refactors that stop including it must update build sources.
- **Study notes:** Confirms plugin boundary: one shared library exporting factory enumeration.

---

## FILE: `sources/multimedia/pipewire/spa/plugins/videotestsrc/plugin.c`

- **Purpose:** Minimal SPA plugin entry file exposing handle factories.
- **Important symbols/configuration:**
  - `extern const struct spa_handle_factory spa_videotestsrc_factory;`
  - `spa_handle_factory_enum(...)` returns exactly one factory at index `0`.
  - `SPA_EXPORT` marks symbol for dynamic loading.
- **Dependencies:** SPA plugin/log support headers and factory definition from `videotestsrc.c`.
- **Integration role:** Dynamic loader calls `spa_handle_factory_enum`, then instantiates `videotestsrc` via returned factory.
- **Risks:** None significant; straightforward single-factory enumerator.
- **Study notes:** Canonical SPA plugin pattern; useful baseline for adding more factories (increment switch cases).

---

## FILE: `sources/multimedia/pipewire/spa/plugins/videotestsrc/videotestsrc.c`

- **Purpose:** Full SPA node implementation for a live video source generating synthetic patterns.
- **Important symbols/configuration:**
  - `enum pattern { PATTERN_SMPTE_SNOW, PATTERN_SNOW }`, default `PATTERN_SMPTE_SNOW`.
  - `struct impl`: node state, hooks/callbacks, clock/position IO, timer source, timing counters.
  - `struct port`: single output port, negotiated format (`RGB`/`UYVY`), stride/bpp, buffer pool.
  - `FRAMES_TO_TIME(...)` drives PTS scheduling from negotiated framerate.
  - Node methods table `impl_node` implements enum/set params, format negotiation, buffer use/reuse, process loop, start/pause commands.
- **Dependencies:**
  - SPA core APIs: node, params/pods, format-utils, loop/timer utils, logging, metadata.
  - Includes `draw.c` for frame rendering.
- **Integration role:**
  - Lifecycle: `impl_init` sets node/port metadata -> client negotiates format (`port_set_format`) -> client provides buffers (`port_use_buffers`) and IO -> `Start` enables timer -> timer callback `on_output` fills next buffer and signals ready -> downstream reuses buffers through `port_reuse_buffer`/`process`.
- **Risks:**
  - Validation bug risk in `port_set_format`: media type/subtype check uses `&&`:
    - `if (info.media_type != ... && info.media_subtype != ...)`
    - This only rejects when both are wrong; likely intended `||` to reject either mismatch.
  - Backpressure behavior: if no empty buffers, returns `-EPIPE` and disables timer; recovery depends on reuse path correctness.
  - Only two pixel formats supported; unsupported formats fail with `-EINVAL`/`-ENOTSUP`.
- **Study notes:** Best file for understanding SPA node contract: param negotiation, IO wiring, timer-driven live scheduling, and buffer ownership transitions.

