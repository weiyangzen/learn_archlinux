# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstgl-public-headers.h

Source group: `group-024839-f00f8cac0407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/allocators.c`
- **Purpose:** Unit tests for low-level allocator-backed `GstMemory` types: dmabuf, fd memory, and shm allocator page alignment.
- **Important symbols/config:** `FILE_SIZE=4096`; tests `test_dmabuf`, `test_fdmem`, `test_fdmem_dont_close`, `test_shm_alloc_page_aligned`; flags `GST_FD_MEMORY_FLAG_KEEP_MAPPED`, `GST_FD_MEMORY_FLAG_DONT_CLOSE`.
- **Dependencies:** GLib temp-file APIs, POSIX `write/close/sysconf`, GStreamer allocators (`gstdmabuf.h`, `gstfdmemory.h`, `gstshmallocator.h`), `gstcheck`.
- **Integration role:** Guards allocator contract behavior (mapping flags/sizes, fd ownership semantics, page-size rounding), which downstream buffer users rely on.
- **Risks:** Platform sensitivity (dmabuf/shm availability, page size assumptions, fd behavior), minimal negative-path coverage.
- **Study notes:** Good reference for expected lifecycle and fd ownership semantics when wrapping file descriptors into `GstMemory`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/audio.c`
- **Purpose:** Broad conformance suite for audio utility APIs (`gst_audio_buffer_clip/truncate`, channel metadata, caps conversion, stream alignment, meta serialization).
- **Important symbols/config:** Helpers `make_buffer`, `setup_segment`; extensive `test_buffer_clip_*` matrix across `GST_FORMAT_TIME` and `GST_FORMAT_DEFAULT`; channel reorder structs; `test_stream_align(_reverse)` stress timing drift logic; `test_audio_meta_serialize(_65_chans)`.
- **Dependencies:** `gst/audio/audio.h`, buffer/meta APIs, tag/caps conversions, `gstcheck` assertion macros.
- **Integration role:** Defines expected behavior for many core audio helper functions used by elements and base classes.
- **Risks:** Very large behavioral surface; subtle timestamp/offset rounding semantics; relies on hardcoded expected values that can hide intentional algorithm changes.
- **Study notes:** Key file to understand mapping between timestamps, sample offsets, planar/interleaved layouts, and audio meta/caps invariants.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/audiocdsrc.c`
- **Purpose:** Tests `GstAudioCdSrc` base-class behaviors via a fake subclass (`GstCdFooSrc`) with synthetic track tables.
- **Important symbols/config:** Track datasets (`nh_cd2_tracks`, `offspring_tracks`, etc.); subclass virtuals `open/close/read_sector`; tests for discid tag presence, URI parsing (`cdda://...`), buffer timestamp continuity, property get/set.
- **Dependencies:** `gstaudiocdsrc.h`, pipeline/fakesink, `gstbufferstraw`, URI handler, tags/messages.
- **Integration role:** Verifies base-class tag emission, URI/property parsing, and timestamp progression independent of real CD hardware.
- **Risks:** Discid value comparisons are currently disabled (`GST_FIXME` blocks), so correctness of exact discid algorithms is not asserted here.
- **Study notes:** Useful template for building fake source subclasses to test base-source behavior deterministically.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/audiodecoder.c`
- **Purpose:** Validates `GstAudioDecoder` base-class event flow, negotiation, caps queries, flush/EOS handling, tag merge logic, and PLC gap behavior.
- **Important symbols/config:** Test subclass `GstAudioDecoderTester`; knobs `setoutputformat_on_decoding`, `output_too_many_frames`, `delay_decoding`; harness setup with custom pad templates; helper `create_test_buffer`.
- **Dependencies:** `gstharness`, `gst/audio/audio.h`, event/tag APIs, decoder base class methods.
- **Integration role:** Regression net for decoder subclass contracts: when to emit CAPS/SEGMENT, how sticky events survive flush, how PLC affects DISCONT/timestamps.
- **Risks:** Heavy reliance on queue/event ordering in harness; custom `getcaps` override mutates class vfunc at runtime (test-local but fragile if reused).
- **Study notes:** Strong reference for writing decoder subclasses and for expected base-class behavior under gap/discontinuity conditions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/audioencoder.c`
- **Purpose:** Equivalent harness-based conformance tests for `GstAudioEncoder` base class.
- **Important symbols/config:** Subclass `GstAudioEncoderTester`; constants `TEST_AUDIO_RATE=44100`, `TEST_AUDIO_CHANNELS=2`, `TEST_AUDIO_FORMAT=S16LE`; tests playback, flush semantics, tags/events just before EOS.
- **Dependencies:** `gstharness`, `gst/audio/audio.h`, encoder base-class APIs.
- **Integration role:** Ensures encoder subclasses preserve timing, push pending sticky/serialized events correctly, and maintain flush/EOS state semantics.
- **Risks:** Uses large fixed-size one-second buffers; mostly happy-path and event-order checks, limited error-path coverage.
- **Study notes:** Minimal working example for implementing `set_format` + `handle_frame` in an encoder subclass.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/audiosink.c`
- **Purpose:** Focused test for `GstAudioSink` class extension hook wiring (`clear_all`).
- **Important symbols/config:** Fake sink `GstAudioFooSink`; override `audiosink_class->extension->clear_all`; counter `num_clear_all_call`.
- **Dependencies:** `gstaudiosink.h`, ringbuffer internals via `GstAudioBaseSink`.
- **Integration role:** Verifies extension callback is invoked when ringbuffer clear-all is requested.
- **Risks:** Touches internals (`bsink->ringbuffer`), sensitive to base-class internals/extension struct evolution.
- **Study notes:** Compact check showing how extension vfuncs are expected to be connected and triggered.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/baseaudiovisualizer.c`
- **Purpose:** Tests `GstAudioVisualizer` frame production ratio using a dummy subclass.
- **Important symbols/config:** `GstTestScope`; fixed sink caps (44.1kHz stereo S16), output video caps (320x240@30fps); test `count_in_out`.
- **Dependencies:** `gstaudiovisualizer.h`, `gstcheck` pad setup helpers and global `buffers` capture list.
- **Integration role:** Confirms 1 second of input audio yields 30 output frames at 30 fps.
- **Risks:** Depends on global test harness buffer collection behavior; narrow scenario only.
- **Study notes:** Good entry point for expected audio-visualizer pacing and pad-test setup style.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/discoverer.c`
- **Purpose:** Tests `GstDiscoverer` sync/async behavior, reuse, timeout handling, missing-plugin reporting, and variant serialization round-trip.
- **Important symbols/config:** Plugin availability probes (`have_theora`, `have_ogg`); helpers `test_disco_sync_reuse`, `test_disco_async_with_context`; custom-thread context test.
- **Dependencies:** `gst/pbutils/pbutils.h`, GLib main loop/thread primitives, test media files via `GST_TEST_FILES_PATH`.
- **Integration role:** Guards API stability for discovery workflows and serializable discovery metadata.
- **Risks:** Environment-dependent results (installed plugins/codecs); timing sensitivity around async/main-context execution.
- **Study notes:** Valuable for understanding discoverer lifecycle (`start/stop`), async callback flow, and graceful missing-plugin expectations.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/dsd.c`
- **Purpose:** Validates DSD sample layout/format conversion and caps↔info translation.
- **Important symbols/config:** Pattern tables for interleaved/non-interleaved across `U8/U16LE/U16BE/U32LE/U32BE`; `gst_dsd_convert`; `dsd_plane_offsets={0,16}`; `gst_dsd_info_from_caps/to_caps`.
- **Dependencies:** `gstdsd.h`, `gstcheck`, memcmp-based byte-exact assertions.
- **Integration role:** Protects correctness of DSD packing/unpacking across formats/layouts used by DSD-capable elements.
- **Risks:** Byte-order assumptions are explicit and strict; tests cover deterministic patterns but not random/fuzzed inputs.
- **Study notes:** Clear reference for expected byte ordering and plane offset conventions in DSD processing.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/fft.c`
- **Purpose:** Numeric sanity tests for FFT helpers across integer and float implementations.
- **Important symbols/config:** `gst_fft_next_fast_length` checks; `s16/s32/f32/f64` test sets at 0 Hz, ~11025 Hz, ~22050 Hz equivalent patterns; Hamming window; dB thresholds.
- **Dependencies:** `gst/fft/*` APIs, math/log10, fixed-size 2048-point FFT.
- **Integration role:** Ensures spectral peaks/leakage remain within expected bounds after windowing and FFT.
- **Risks:** Threshold-based tests can be sensitive to implementation or precision changes; no performance tests.
- **Study notes:** Demonstrates practical FFT validation strategy using frequency-bin dominance plus leakage floor checks.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstgl-public-headers.h`
- **Purpose:** Aggregates public GL headers for inclusion/compile checks.
- **Important symbols/config:** Conditional includes gated by `GST_GL_HAVE_PLATFORM_EGL`, `GST_GL_HAVE_WINDOW_X11`, `GST_GL_HAVE_WINDOW_WAYLAND`.
- **Dependencies:** Core GL public headers plus platform-specific display/context/memory headers.
- **Integration role:** Serves as a smoke include surface to catch public-header breakage across build options.
- **Risks:** Build-config dependent visibility; includes one private EGL context header (`gstglcontext_egl_private.h`) which may indicate intentional internal exposure in test context.
- **Study notes:** Useful map of which GL headers are expected to be includable under each platform macro set.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglapi.c`
- **Purpose:** Tests string serialization/deserialization of GL API and GL platform enums.
- **Important symbols/config:** Tables `api_strings`, `platform_strings`, plus invalid/empty/null fallback tables.
- **Dependencies:** `gst/gl/gl.h` conversion helpers (`gst_gl_api_to_string`, `gst_gl_platform_from_string`, etc.).
- **Integration role:** Stabilizes textual config/environment interop where APIs/platforms are expressed as strings.
- **Risks:** Assumes specific fallback semantics (`""`/`NULL` => `ANY`).
- **Study notes:** Quick reference for accepted canonical strings (`opengl`, `gles2`, `egl`, `glx`, etc.).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglcolorconvert.c`
- **Purpose:** End-to-end validation of `GstGLColorConvert` pixel reordering, planar conversions, passthrough caps/features, and meta propagation behavior.
- **Important symbols/config:** `TestFrame` tables (`test_rgba_reorder`, `test_planar_rgb_reorder`), passthrough features (`memory:DMABuf`, overlay-composition meta feature), custom probes for overlay/custom-meta counts.
- **Dependencies:** GL context/window setup, `gst_gl_color_convert_*` APIs, GL memory allocator paths, optional `textoverlay`/`gloverlaycompositor` elements.
- **Integration role:** Critical regression coverage for GL color conversion correctness and metadata handling in real pipelines.
- **Risks:** GPU/driver/platform variability; relies on external plugin availability (`textoverlay`); GLES skips some RGB24 cases.
- **Study notes:** Strong practical guide for testing GL elements: caps features, memory types, pad probes, and meta integrity through transforms.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglcontext.c`
- **Purpose:** Verifies GL context sharing, wrapped-context behavior, current-context reporting, and display context registry/list semantics.
- **Important symbols/config:** Tests `test_share`, `test_wrapped_context`, `test_current_context`, `test_context_can_share`, `test_display_list*`; framebuffer/texture/shader draw paths for real shared-resource exercise.
- **Dependencies:** GL display/window/context APIs, shader/framebuffer/memory primitives, thread-affine `gst_gl_window_send_message`.
- **Integration role:** Ensures foundational GL context management contracts for multi-context/multi-thread pipelines.
- **Risks:** Highly platform/driver/thread timing sensitive; uses internal-ish assumptions (thread association, context list behavior).
- **Study notes:** Best reference in this set for cross-context resource sharing and wrapped-native-context lifecycle constraints.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglfeature.c`
- **Purpose:** Unit tests for GL version comparison macro and extension-string matching helper.
- **Important symbols/config:** `GST_GL_CHECK_GL_VERSION` combinations; `gst_gl_check_extension` against `"start middle end"` with boundary/negative cases.
- **Dependencies:** `gst/gl/gl.h` feature helpers.
- **Integration role:** Validates small but widely-used feature-gating utilities.
- **Risks:** Limited scope; string-based extension parsing tests only simple tokenization cases.
- **Study notes:** Good minimal examples for expected extension-match exactness (no substring false positives).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglformat.c`
- **Purpose:** Validates GL format/type mapping helpers and texture-target string/GL enum conversion.
- **Important symbols/config:** Static mapping tables for byte sizes, sized↔unsized format conversions, texture target arrays.
- **Dependencies:** `gstglformat` helpers, active GL context in fixture.
- **Integration role:** Protects correctness of memory sizing and format negotiation used across GL upload/convert/memory paths.
- **Risks:** Some mappings commented out or extension/version-dependent (`R8`/`RG8` cases), requiring synchronized maintenance with headers.
- **Study notes:** Handy for auditing format-table drift; comments explicitly note ambiguous mappings by capability.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglheaders.c`
- **Purpose:** Compile/runtime sanity check for public GL headers not leaking native GL/EGL headers (except intended funcs header path), plus constructor smoke tests.
- **Important symbols/config:** Preprocessor guards fail on `GLint/GLAPI/EGL*` type visibility; constructor checks for pool/convert/compositor/upload and context-activated constructors.
- **Dependencies:** Broad public `gst/gl/*` header surface, GL context fixture.
- **Integration role:** Enforces header hygiene and validates basic object construction APIs.
- **Risks:** Assumes strict non-leak behavior from transitive includes; may fail with platform/toolchain header quirks.
- **Study notes:** Useful when refactoring headers to ensure API cleanliness and activation requirements remain explicit.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglmatrix.c`
- **Purpose:** Tests matrix math utilities and affine transformation meta conversions for GL/NDC workflows.
- **Important symbols/config:** `gst_gl_multiply_matrix4`; affine meta getters/setters (`*_as_ndc`, `*_from_ndc`); helper vector-matrix multiplication and y-invert scenarios.
- **Dependencies:** `gst/gl/gl.h`, video affine transformation meta.
- **Integration role:** Guards correctness of transformations applied in GL video coordinate space conversions.
- **Risks:** Float epsilon-based comparisons (`EPSILON=1e-4`) can be precision-sensitive; helper math in test itself must stay correct.
- **Study notes:** Good conceptual bridge between stored affine matrix representation and NDC-space interpretation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/gstglmemory.c`
- **Purpose:** Exercises GL memory allocator behavior, wrapping/copying paths, map-transfer state transitions, and explicit PBO upload/download transfers.
- **Important symbols/config:** Fixture initializes GL context + `gst_gl_memory_init_once`; helpers `create_memory`, `wrap_raw_data`, `wrap_gl_memory`; flags `TRANSFER_NEED_UPLOAD/DOWNLOAD`.
- **Dependencies:** GL memory and PBO allocator APIs, video info/format helpers, mapping with `GST_MAP_GL`.
- **Integration role:** Core regression coverage for GPU memory lifecycle and CPU↔GPU data coherence semantics.
- **Risks:** Driver/backend differences can affect map/copy behavior; some tests narrowed (commented `FIXME` GLES2 format coverage).
- **Study notes:** High-value reference for understanding how GStreamer GL memory transfer flags evolve across read/write and GL/non-GL mappings.

