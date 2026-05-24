# Research: sources/multimedia/gstreamer/subprojects/gst-python/examples/plugins/python/exampleTransform.py

Source group: `group-025130-9b103fdb5a91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [audioplot.py](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-python/examples/plugins/python/audioplot.py)
- **Purpose:** `GstBase.BaseTransform` element (`audioplot`) converting audio into ARGB waveform video frames using a sliding window.
- **Important symbols/config:** `ICAPS` accepts broad `audio/x-raw`; `OCAPS` outputs `video/x-raw,format=ARGB`; property `window-duration`; defaults `640x480@25fps`; core flow in `do_generate_output()` + `do_transform()`.
- **Dependencies:** `numpy`, `matplotlib` (Agg backend), `numpy_ringbuffer`, `GstAudio/GstVideo` converters and caps APIs.
- **Integration role:** Bridges audio to visualization in pipelines; negotiates caps, converts input to `S32`, downsamples with `thinning_factor`, and emits time-stamped video frames.
- **Risks:** CPU-heavy Python plotting path; assumes compatible memory layout (`memoryview(...).cast('i')`); latency/visual accuracy sensitive to `window-duration`, framerate, channel count; no explicit handling for live timing drift.
- **Study notes:** Good example of combining `AudioConverter`, ring buffer windowing, and incremental Agg redraw (`restore_region`/`blit`) for per-frame rendering.

### [exampleTransform.py](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-python/examples/plugins/python/exampleTransform.py)
- **Purpose:** Minimal in-place video transform (`ExampleTransform`) that inverts GRAY8 pixels.
- **Important symbols/config:** Fixed caps `video/x-raw,format=GRAY8`; `do_set_caps()` caches width/height; `do_transform_ip()` maps buffer RW and applies `np.invert`.
- **Dependencies:** `numpy`, `GstBase.BaseTransform`, `GstVideo` types.
- **Integration role:** Demonstrates a simple Python filter usable directly in `gst-launch`.
- **Risks:** Assumes tightly packed frame data (`height x width`) with no stride/padding handling; limited to GRAY8.
- **Study notes:** Clear template for safe map/unmap via context manager and fast ndarray-backed in-place mutation.

### [filesrc.py](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-python/examples/plugins/python/filesrc.py)
- **Purpose:** Python `BaseSrc` (`filesrc_py`) reading file bytes and producing source buffers; includes standalone copy pipeline demo.
- **Important symbols/config:** `blocksize=4096`; `do_create()` seeks on offset mismatch and wraps read bytes via `Gst.Buffer.new_wrapped`; EOS when read returns empty.
- **Dependencies:** `GstBase.BaseSrc`, `GLib.MainLoop`, `filesink` element for demo pipeline.
- **Integration role:** Educational custom source showing pull-style production and bus-driven pipeline lifecycle.
- **Risks:** `location` is handled via custom `set_property` without declared `__gproperties__`; no close/error handling for file descriptor lifecycle; ignores requested `size`.
- **Study notes:** Useful for understanding `do_create(offset, size, ...)` semantics and manual source element wiring in Python.

### [identity.py](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-python/examples/plugins/python/identity.py)
- **Purpose:** Trivial pass-through `BaseTransform` (`identity_py`) that logs buffer PTS.
- **Important symbols/config:** Any-to-any caps; only implements `do_transform_ip()` returning `OK`.
- **Dependencies:** Core `Gst`, `GstBase`, `GObject`.
- **Integration role:** Debug/teaching element for observing timestamps without altering payload.
- **Risks:** Logging on every buffer can be noisy and costly at high rates.
- **Study notes:** Minimal reference for custom transform registration and in-place vfunc override.

### [mixer.py](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-python/examples/plugins/python/mixer.py)
- **Purpose:** Python `GstBase.Aggregator` (`py_videomixer`) blending multiple RGBA streams into one frame.
- **Important symbols/config:** Request sink pads `sink_%u`; fixed caps `320x240 RGBA 30fps`; `do_aggregate()` creates blank image then `foreach_sink_pad()` blends each input at `alpha=0.5`.
- **Dependencies:** `PIL.Image`, `GstBase.Aggregator/AggregatorPad`.
- **Integration role:** Demonstrates multi-input aggregation and output buffer finalization (`finish_buffer`).
- **Risks:** Entirely fixed format/resolution/fps; per-frame PIL conversions/blends are CPU-heavy; EOS logic (`no pad ready => EOS`) unsuitable for many live/mixed-rate scenarios.
- **Study notes:** Highlights pad iteration pattern and memoryview lifetime caution (`del img` before unmap).

### [py_audiotestsrc.py](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-python/examples/plugins/python/py_audiotestsrc.py)
- **Purpose:** Custom audio generator source (`py_audiotestsrc`) producing stereo `F32LE` sine wave.
- **Important symbols/config:** Output caps fixed at `44100 Hz, 2ch`; properties `freq`, `volume`, `mute`, `is-live`; `SAMPLESPERBUFFER=1024`; synthesis in `do_fill()` using NumPy sine.
- **Dependencies:** `numpy`, `GstBase.BaseSrc`, `GstAudio.AudioInfo`.
- **Integration role:** Source element example covering timing, offsets, latency query handling, and live/non-live scheduling.
- **Risks:** Property handling around `is-live` depends on base-class behavior (`self.is_live` access); phase accumulator uses floating modulo (`self.info.rate / self.freq`) which may introduce precision artifacts; fixed caps reduce interoperability.
- **Study notes:** Strong reference for timestamp/duration bookkeeping (`next_sample`, `next_time`) and blocksize driven by `AudioInfo.bpf`.

### [sinkelement.py](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-python/examples/plugins/python/sinkelement.py)
- **Purpose:** Minimal custom sink (`mysink`) plus URI handler for `pymysink://`.
- **Important symbols/config:** Inherits `GstBase.BaseSink` and `Gst.URIHandler`; `__protocols__=("pymysink",)`; `do_render()` logs PTS; URI getter/setter stubbed.
- **Dependencies:** Core `Gst`, `GObject`, `GstBase`.
- **Integration role:** Demonstrates sink registration and protocol-based autoplug/`parse_launch` integration.
- **Risks:** URI methods do not validate or persist state; workaround self-reference (`__dontkillme`) indicates binding/lifetime fragility.
- **Study notes:** Compact example of combining element + URI handler interfaces in gst-python.

