# Research: sources/multimedia/pipewire/pipewire-jack/examples/video-dsp-play.c

Source group: `group-025534-ca5ff4d05eef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/pipewire-jack/examples/ump-source.c`

**Purpose**
- Minimal JACK/PipeWire example that emits periodic UMP (MIDI 2.0) events on an output port.
- Alternates Note On/Note Off for middle C at a fixed interval (2 events/second).

**Important symbols / configuration**
- `struct data`: runtime state for JACK client/port and timing (`position`, `next_sample`, `period`, `cycle`).
- `process(jack_nframes_t nframes, void *arg)`: real-time callback; writes MIDI2 UMP words into JACK MIDI buffer.
- `event[2]`: two 32-bit words representing one MIDI 2.0 UMP message.
- `JackPortIsOutput | JackPortIsMIDI2`: key port flags enabling UMP-capable output.
- `data.period = jack_get_sample_rate(...) / 2`: timing derived from engine sample rate.

**Dependencies**
- JACK APIs: `jack_client_open`, `jack_set_process_callback`, `jack_port_register`, `jack_midi_event_write`, `jack_activate`.
- PipeWire JACK extension header: `<pipewire-jack-extensions.h>` (for MIDI2 flag interoperability).
- Standard C/POSIX (`sleep`, `fprintf`, etc.).

**Integration role**
- Acts as a source/test client in PipeWire-JACK graphs for validating UMP/MIDI2 transport.
- Useful for connecting into synths/monitors that accept JACK MIDI with MIDI2 capability.

**Risks / caveats**
- `process` writes MIDI events in RT context; currently simple, but any added blocking/logging would violate RT safety.
- Infinite `while(1) sleep(1)` prevents graceful shutdown and leaves cleanup effectively unreachable.
- No argument parsing or dynamic tempo/note config; hardcoded behavior.
- `MAX_BUFFERS` and `path` fields are unused (example scaffolding noise).

**Study notes**
- Good reference for sample-accurate event scheduling using absolute frame counters.
- Demonstrates UMP encoding placement into JACK MIDI buffer without additional wrappers.
- Shows JACK status handling patterns (`JackServerStarted`, `JackNameNotUnique`).

---

## FILE: `sources/multimedia/pipewire/pipewire-jack/examples/video-dsp-play.c`

**Purpose**
- JACK/PipeWire + SDL2 example that receives float RGBA video frames from a JACK video port and displays them in a window.

**Important symbols / configuration**
- `JACK_DEFAULT_VIDEO_TYPE`: port type string (`"32 bit float RGBA video"`), must match producer.
- `jack_get_video_image_size(...)`: obtains negotiated width/height/stride metadata.
- `process(...)`: callback pulls JACK frame buffer, converts float channels `[0..1]` to `uint8_t` RGBA via `CLAMP(lrintf(...))`, uploads to SDL texture, renders.
- `CLAMP` macro: bounds channel values to byte range.
- SDL setup: `SDL_CreateWindowAndRenderer`, streaming texture (`SDL_TEXTUREACCESS_STREAMING`).

**Dependencies**
- JACK + PipeWire JACK extensions (`jack_get_video_image_size`).
- SDL2 for display and event loop.
- Math functions (`lrintf`) and C/POSIX runtime.

**Integration role**
- Sink/visualizer endpoint for JACK video processing pipelines; verifies video stream output from DSP/producer nodes.
- Bridges JACK media graph data to desktop rendering for manual inspection/debug.

**Risks / caveats**
- Calls `SDL_PollEvent`, texture lock/unlock, and rendering inside JACK `process` callback; these are not real-time safe and may cause timing glitches in strict RT environments.
- Main thread just sleeps; lifecycle/events are effectively driven from RT callback, which is atypical architecture.
- No handling for texture creation failure (`data.texture` unchecked).
- Cleanup after infinite loop is unreachable; abrupt `exit(0)` on window close.

**Study notes**
- Clear example of frame format conversion path (float RGBA planar-per-pixel struct to SDL RGBA8 texture).
- Highlights JACK video port registration and size negotiation workflow.
- Useful as a functional prototype, but production code should split RT buffer ingestion from UI/render thread.

