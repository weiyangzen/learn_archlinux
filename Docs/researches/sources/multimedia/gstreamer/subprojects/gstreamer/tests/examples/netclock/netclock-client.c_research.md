# Research: sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/netclock/netclock-client.c

Source group: `group-025305-1c93e21ba63b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/netclock/meson.build`
**Purpose**
- Defines two non-installed example test executables: `netclock-server` and `netclock-client`.

**Important symbols/configuration**
- `executable('netclock-server', 'netclock-server.c', ...)`
- `executable('netclock-client', 'netclock-client.c', ...)`
- Shared build inputs:
  - `dependencies: [gst_dep, gst_net_dep, gmodule_dep, mathlib]`
  - `c_args: gst_c_args`
  - `install: false` (example/test artifact, not packaged)

**Dependencies**
- Core GStreamer (`gst_dep`)
- GStreamer networking APIs (`gst_net_dep`)
- GLib module support (`gmodule_dep`)
- Math library (`mathlib`)

**Integration role**
- Wires the sample sources into the test/examples build graph so developers can run local net clock provider/client demos.

**Risks**
- If `gst_net_dep` or `gmodule_dep` is missing/misconfigured, examples won’t build.
- `install: false` means downstream users won’t get binaries unless built/run from source tree.

**Study notes**
- Useful reference for minimal Meson setup of GStreamer netclock examples with shared dependency/c_args patterns.

---

## `sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/netclock/netclock-client.c`
**Purpose**
- Example network clock consumer: connects to a remote clock server (`host`, `port`) via `GstNetClientClock` and runs a GLib main loop.

**Important symbols/configuration**
- `handle_bus_message(...)`: prints `GST_MESSAGE_ELEMENT` structures from bus messages.
- `gst_net_client_clock_new(NULL, host, port, 0)`: constructs client clock (base-time argument is `0`).
- `g_object_set(client_clock, "bus", bus, NULL)`: attaches a custom `GstBus` to receive clock element messages.
- CLI contract: `Usage: netclock-client <host> <port>`.

**Dependencies**
- GLib/GObject main loop and object model.
- GStreamer core (`gst/gst.h`) and net client clock API (`gst/net/gstnetclientclock.h`).

**Integration role**
- Demo/test-side consumer for validating network time publication and observing clock sync/status messages.

**Risks**
- `port = atoi(argv[2])` has no validation (non-numeric input becomes `0`).
- `bus` is created and watch is added, but explicit unref/removal is absent in cleanup path.
- Main loop runs indefinitely with no signal/EOS handling for graceful shutdown.

**Study notes**
- Shows how net clock status can be surfaced through bus element messages.
- Good minimal pattern for integrating `GstNetClientClock` with a GLib event loop.

---

## `sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/netclock/netclock-server.c`
**Purpose**
- Example network clock provider: exports system clock over network using `GstNetTimeProvider`.

**Important symbols/configuration**
- Optional CLI port: `clock_port = atoi(argv[1])` when provided; default `0` (ephemeral port).
- `gst_system_clock_obtain()` as source clock.
- `gst_net_time_provider_new(clock, NULL, clock_port)` publishes on all interfaces (`NULL` address).
- `g_object_get(net_clock, "port", &clock_port, NULL)` retrieves actual bound port, then prints it.

**Dependencies**
- GStreamer core and net time provider API (`gst/net/gstnettimeprovider.h`).
- GLib main loop.

**Integration role**
- Companion producer for the client example; provides a live reference clock endpoint for synchronization tests/demos.

**Risks**
- No teardown of `net_clock` shown; process-lifetime object cleanup is minimal.
- `atoi` input handling is unchecked.
- Runs forever (`g_main_loop_run`) without built-in termination handling.

**Study notes**
- Demonstrates standard sequence: obtain system clock -> wrap with net provider -> discover effective port.
- Helpful for understanding dynamic-port publication workflows (`port=0` then query property).

