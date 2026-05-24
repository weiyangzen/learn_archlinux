# Research: sources/multimedia/pipewire/pipewire-jack/src/pipewire-jack-extensions.h

Source group: `group-025536-1b7a789d708f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/control.c`
- **Purpose:** JACK control/server API shim (`jackserver`) for PipeWire; mostly placeholder behavior.
- **Important symbols/config:** `jackctl_server`, `jackctl_driver`, global `sigmask`; `jackctl_server_create2()` allocates a server plus one dummy driver.
- **Dependencies:** JACK control/list APIs (`jack/control.h`, `jack/jslist.h`) and PipeWire logging (`pw_log_*`).
- **Integration role:** Lets software link against `libjackserver` symbols even though most control functionality is unimplemented.
- **Risks:** Most functions return success-like values despite being stubs; can mislead callers. Memory lifecycle is minimal (assumes one dummy driver node).
- **Study notes:** Treat this file as ABI coverage, not feature-complete control-plane logic.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/dummy.c`
- **Purpose:** Minimal constructor-only unit to initialize PipeWire runtime.
- **Important symbols/config:** `reg()` constructor calling `pw_init(NULL, NULL)`.
- **Dependencies:** PipeWire core init.
- **Integration role:** Ensures library initialization side effect when this object is loaded.
- **Risks:** Implicit global init at load time can surprise embedding environments.
- **Study notes:** No JACK logic here; just startup hook.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/export.c`
- **Purpose:** Exports JACK metadata URI constants.
- **Important symbols/config:** `JACK_METADATA_*` globals built from `http://jackaudio.org/metadata/`.
- **Dependencies:** SPA export macro definitions.
- **Integration role:** Provides canonical symbol definitions expected by JACK clients.
- **Risks:** Very low; constant-only translation unit.
- **Study notes:** Useful for ABI/compat checks.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/meson.build`
- **Purpose:** Build/install definition for `libjack`, `libjackserver`, `libjacknet`, helper script, pkg-config files, and sample binaries.
- **Important symbols/config:** `libjack-path` handling, `jack-devel` gating, `pipewire_jack_sources`, `pipewire_jackserver_sources`, `pw-jack` configure substitution.
- **Dependencies:** `pipewire_dep`, `mathlib`, optional `sdl_dep`, Meson version guard (`>=0.59` for correct pkg-config output).
- **Integration role:** Controls where JACK compatibility libs land and whether development metadata is generated.
- **Risks:** Install path misconfiguration can break runtime loader behavior; Meson version constraint hard-fails with `jack-devel`.
- **Study notes:** `libjackserver` differs mainly by adding `control.c` and `-DLIBJACKSERVER`.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/metadata.c`
- **Purpose:** Implements JACK metadata/property APIs backed by in-process cache plus PipeWire metadata proxy updates.
- **Important symbols/config:** Property cache ops (`find_description`, `add/remove_property`, `update_property`), public APIs like `jack_set_property`, `jack_get_property`, `jack_remove_*`.
- **Dependencies:** Global state from main implementation (`globals`, locks, `find_by_serial`, `do_sync`, `struct client`), JACK metadata/UUID types, PipeWire metadata extension.
- **Integration role:** Bridges JACK property semantics to PipeWire metadata while keeping local callback/cached behavior coherent.
- **Risks:** Locking complexity across `globals.lock` and thread-loop lock; partial-failure paths depend on careful memory cleanup.
- **Study notes:** Included directly from `pipewire-jack.c`, so it is tightly coupled to that file’s private internals.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/net.c`
- **Purpose:** Placeholder implementation for JACK net and adapter APIs.
- **Important symbols/config:** `jack_net_*` and `jack_adapter_*` functions mostly return `ENOTSUP`/`NULL`.
- **Dependencies:** JACK net headers; PipeWire only for build context.
- **Integration role:** ABI compatibility for applications expecting these symbols.
- **Risks:** Feature appears present at link time but is nonfunctional at runtime.
- **Study notes:** No transport/network DSP path implemented here.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/pipewire-jack-extensions.h`
- **Purpose:** PipeWire-specific JACK extension declarations.
- **Important symbols/config:** Extra port type strings (`JACK_DEFAULT_VIDEO_TYPE`, `JACK_DEFAULT_OSC_TYPE`, `JACK_DEFAULT_UMP_TYPE`), `jack_image_size_t`, APIs `jack_get_video_image_size()` and `jack_set_sample_rate()`.
- **Dependencies:** JACK client/frame types from included JACK headers in consumers.
- **Integration role:** Extends standard JACK API surface with PipeWire capabilities (video + UMP/OSC typing).
- **Risks:** Extensions are non-portable to non-PipeWire JACK implementations.
- **Study notes:** Header-only contract; behavior implemented in `pipewire-jack.c`.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/pipewire-jack.c`
- **Purpose:** Core JACK-on-PipeWire compatibility implementation (client lifecycle, ports, callbacks, transport, MIDI/event conversion, graph management, threading/RT behavior).
- **Important symbols/config:**  
  `struct client/context/object/port/mix/link`, notification ring (`NOTIFY_*`), env/config keys (`PIPEWIRE_*`, `jack.*` properties), callback registration APIs, connection APIs, transport/timebase APIs, MIDI buffer/event machinery.
- **Dependencies:** JACK public headers, PipeWire core/client-node/metadata APIs, SPA utilities/params/control helpers, pthread/data loop/thread-loop primitives.
- **Integration role:** Main `libjack.so` implementation translating JACK semantics into PipeWire node/port/link/metadata operations.
- **Risks:** High complexity in concurrency and RT paths (multiple locks/loops, async invokes, object recycling). Large API surface has mixed completeness (some stubs/deprecations).
- **Study notes:** Read in slices: `open/close+activation`, registry/object tracking, port/mix buffer path, notification/callback pipeline, then transport/time/MIDI utilities.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/pw-jack.in`
- **Purpose:** Launcher wrapper to run JACK apps against PipeWire libs.
- **Important symbols/config:** CLI options `-r/-v/-s/-p`; computes `PIPEWIRE_QUANTUM`; conditionally prepends `LD_LIBRARY_PATH` via Meson-substituted `@LIBJACK_PATH@`.
- **Dependencies:** POSIX shell, dynamic loader environment behavior.
- **Integration role:** User-facing entrypoint to force correct libjack resolution and optional runtime tuning.
- **Risks:** `LD_LIBRARY_PATH` manipulation can conflict with existing runtime setups.
- **Study notes:** Simple but operationally important for mixed JACK/PipeWire environments.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/ringbuffer.c`
- **Purpose:** JACK ringbuffer API implementation (create/read/write/peek/vectors/reset/mlock).
- **Important symbols/config:** Power-of-two sizing, `size_mask` wrap logic, split read/write vectors.
- **Dependencies:** JACK ringbuffer ABI and SPA memcpy helper.
- **Integration role:** Utility buffering primitive used by JACK-compatible clients/components.
- **Risks:** No explicit memory barriers/atomics in this file; correct lock-free behavior assumptions depend on caller model/platform expectations.
- **Study notes:** Straightforward circular-buffer math; good candidate for targeted boundary tests.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/statistics.c`
- **Purpose:** Implements JACK statistics APIs using PipeWire activation timing fields.
- **Important symbols/config:** `jack_get_max_delayed_usecs`, `jack_get_xrun_delayed_usecs`, `jack_reset_max_delayed_usecs`.
- **Dependencies:** `struct client` and `driver_activation` fields from core implementation.
- **Integration role:** Exposes runtime scheduling delay/xrun metrics to JACK clients.
- **Risks:** Returns zeros when driver activation is absent; caller may misinterpret as “healthy.”
- **Study notes:** Thin wrappers included from main file context.

### FILE: `sources/multimedia/pipewire/pipewire-jack/src/uuid.c`
- **Purpose:** JACK UUID helpers (generate, parse, compare, stringify, index mapping).
- **Important symbols/config:** Typed UUID encoding in high bits (`client` vs `port`), `jack_uuid_to_index()` low-bit extraction.
- **Dependencies:** JACK UUID API and PipeWire logging/macros.
- **Integration role:** Supplies stable-ish IDs used across port/client lookup and metadata mapping.
- **Risks:** `jack_client_uuid_generate()` uses process-local counter (not globally unique/persistent).
- **Study notes:** Important for understanding serial/UUID conversions used elsewhere (`jack_uuid_to_index`, `jack_port_uuid_generate`).

