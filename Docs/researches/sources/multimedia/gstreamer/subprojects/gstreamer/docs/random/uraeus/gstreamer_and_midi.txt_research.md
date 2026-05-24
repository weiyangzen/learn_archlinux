# Research: sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/uraeus/gstreamer_and_midi.txt

Source group: `group-025226-4608ba2296f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/uraeus/gstreamer_and_midi.txt`

**Purpose**
- Historical design note (compiled from emails/IRC) describing how MIDI could be modeled and integrated into GStreamer.
- Focuses on architecture ideas, element taxonomy, timing semantics, and future expansion (MIDI→PCM, control mapping).

**Important symbols / configuration**
- Proposed media types:
  - `audio/midi` for file payloads (`.mid`, `.midi`)
  - `audio/x-gst-midi` for in-pipeline MIDI representation
- Proposed element/property model:
  - `midiparse`: `audio/midi -> audio/x-gst-midi`
  - `ossmidisink`, `alsamidisink`: pipeline MIDI to hardware
  - `ossmidisrc`, `alsamidisrc`: hardware MIDI to pipeline
  - Timing properties: `tick rate` (PPQN, e.g. default `96.0`), `tempo` (BPM or MPQ; discussion unresolved)
- Proposed class/interface abstractions:
  - `GstMidiElement` base + `GstMidiSource/Filter/Sink`
  - `GstSequencer` interface for sequencing-capable elements
  - Possible future `GstControlPad` concept for low-rate control streams
- Example pipelines:
  - `filesrc ! midiparse ! amSynth ! osssink`
  - `alsamidisrc ! amSynth ! alsasink`

**Dependencies and external systems**
- Linux MIDI stacks discussed:
  - ALSA `rawmidi` API (preferred for stream-like behavior)
  - ALSA sequencer API (event/timestamp-oriented)
  - OSS `/dev/sequencer` and `/dev/midi*`
- Softsynth / routing ecosystem mentions:
  - TiMidity, amSynth, AlsaModularSynth, SpiralSynth
  - JACK for audio return-path interop
- File formats:
  - Standard MIDI files (timed events)
  - KAR karaoke extension via MIDI text meta events

**Integration role in repo/system**
- Serves as architectural rationale/background for MIDI-related plugin/library design in GStreamer.
- Suggests placement in plugin libs (sequencer interfaces + MIDI utility code), guiding how MIDI control data could coexist with audio pipelines and scheduling.

**Risks / caveats**
- Explicitly brainstorming-level; not a spec and likely outdated.
- Major open design tension: sparse MIDI event flow vs GStreamer’s steady-buffer assumptions (filler events vs new pad/scheduler model).
- Timestamp/clocking strategy and real-time behavior are underspecified for low-latency cases.
- API direction ambiguity (`rawmidi` vs sequencer API).
- Several referenced URLs are old and may be dead; treat links as historical pointers only.

**Study notes**
- Read as design intent and problem framing, not implementation truth.
- Key themes worth carrying forward:
  - Timestamp-first MIDI handling in buffers/events
  - Conversion boundary between symbolic control (MIDI) and sample audio (synth)
  - Need for generic control-stream abstractions (`dparams`/control pads) to avoid MIDI-only coupling
- If validating against current code, check whether:
  - `audio/x-gst-midi` or equivalent caps/event types exist now
  - any proposed element names/interfaces were implemented or superseded
  - control-rate handling moved to other modern GStreamer mechanisms

