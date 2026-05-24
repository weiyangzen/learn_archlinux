# Research: sources/gaming/wine/dlls/quartz/tests/dsoundrender.c

Source group: `group-019357-414fbcf36f3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/quartz/tests/Makefile.in`
- **Purpose:** Defines the `quartz.dll` test module build for Wine’s quartz DirectShow tests.
- **Important config:** `TESTDLL=quartz.dll`, explicit `IMPORTS` list for multimedia/COM libs, and `EXTRADLLFLAGS=-Wl,--subsystem,console:5.2` (console subsystem target).
- **Scope of tests:** Registers a broad suite (`acmwrapper.c`, `avidec.c`, `avisplit.c`, `dsoundrender.c`, etc.) indicating coverage across parser/splitter/decoder/renderer behavior.
- **Dependencies:** Pulls in core graph infrastructure (`strmbase`, `ole32`, `uuid`, `user32`) plus media stacks (`d3d9`, `ddraw`, `dsound`, `msvfw32`, `winmm`).
- **Integration role:** Central manifest controlling which quartz unit tests are compiled and linked together.
- **Risk/study note:** Import list breadth means test runtime behavior can vary by subsystem availability (audio/video/backends), even when compilation succeeds.

### `sources/gaming/wine/dlls/quartz/tests/acmwrapper.c`
- **Purpose:** Contract tests for `CLSID_ACMWrapper` as a DirectShow transform filter.
- **Important symbols:** `create_acm_wrapper()`, `check_interface_()`, `test_outer` aggregation stub, `test_*` blocks for interfaces, aggregation, pin enumeration, pin metadata, and filter state.
- **Behavior asserted:** Exact COM semantics (QI success/failure, non-delegating/delegating behavior under aggregation), strict refcount transitions, fixed pin IDs (`In`/`Out`) and names (`Input`/`Output`), and stop/pause/run state transitions while unconnected.
- **Dependencies:** COM (`CoCreateInstance`, `IUnknown`), DirectShow interfaces (`IBaseFilter`, `IPin`, `IEnumPins`, `IMediaSeeking`), Wine test macros (`ok`, `todo_wine`).
- **Integration role:** Baseline regression suite for ACM wrapper object model and pin-level graph contract before any real media flow.
- **Risks/study notes:** Very brittle to implementation details (pin names/order/refcounts). Multiple `todo_wine` checks document known Wine-vs-native gaps (e.g., `IPersistPropertyBag`, pin QC/media-position support).

### `sources/gaming/wine/dlls/quartz/tests/avidec.c`
- **Purpose:** Deep behavioral tests for `CLSID_AVIDec` (AVI decompressor) including codec interaction, connection negotiation, allocator handling, sample/event semantics, and dynamic format updates.
- **Important symbols/config:** `vfw_driver_proc()` fake VfW codec handler, `testmode` state machine, `sink_bitmap_info`/`source_bitmap_info`, custom `testfilter` (`strmbase_source` + `strmbase_sink`), wrapped `IMemAllocator`/`IMediaSample` vtables for fault-injection and media-type mutation.
- **Key dependencies:** VfW (`ICInstall`, `ICM_DECOMPRESS*`, `ICM_DECOMPRESSEX*`), DirectShow graph/control/mempin APIs, Wine `strmbase` helpers, threading (`CreateThread`) for QC deadlock check.
- **Integration role:** Validates the decoder’s end-to-end participation in a filter graph: accepted/rejected media types, output type enumeration, allocator negotiation, processing flags (preroll/discontinuity/syncpoint), flush/new-segment/EOS handling, and reconnection behavior.
- **Behavior highlights:** Enumerates expected output subtype set and bitmask details (including RGB565 masks), tests wildcard connects (`GUID_NULL` cases), and verifies dynamic downstream format change propagation via sample media type.
- **Risks/study notes:** Heavy reliance on magic values and strict COM/media contracts can make failures noisy but precise. `todo_wine` markers flag current divergence (sample flags, allocator sizes, acceptance rules). Runtime depends on successful install/remove of fake codec driver and timing-sensitive QC thread checks.

### `sources/gaming/wine/dlls/quartz/tests/avisplit.c`
- **Purpose:** Tests `CLSID_AviSplitter` for pin lifecycle, media type exposure, connection semantics, seeking/time-format behavior, and streaming/EOS flow.
- **Important symbols/config:** `load_resource()` materializes embedded AVI samples to temp files; `connect_input()` wires `AsyncReader -> AviSplitter`; custom `testfilter` tracks `sample_count`, `eos_count`, `new_segment_count`, and observed seek/segment boundaries.
- **Dependencies:** DirectShow graph + seeking interfaces, Wine `strmbase`, embedded RCDATA assets (`test.avi`, `test_cinepak.avi`, `test_32bpp.avi`), async reader proxying through `IAsyncReader`.
- **Integration role:** Exercises splitter both pre-connection and post-connection (notably output pin availability), and validates downstream-facing stream behavior under pause/run/seek/stop cycles.
- **Behavior highlights:** Comprehensive `IMediaSeeking` capability/time-format/convert tests, plus file-driven streaming assertions for EOS/new-segment ordering and position updates. Includes 32bpp subtype ordering checks (`ARGB32`, then `RGB32`).
- **Risks/study notes:** Many `todo_wine`/`broken()` clauses show OS-version-sensitive expectations. File-backed tests are susceptible to timing and temp-file/resource issues. Splitter behavior is stateful with dynamic pin topology after input connection.

### `sources/gaming/wine/dlls/quartz/tests/dsoundrender.c`
- **Purpose:** Verifies `CLSID_DSoundRender` as an audio renderer across COM interfaces, allocator/pin behavior, media acceptance, runtime state machine, flush/EOS semantics, and event signaling.
- **Important symbols/config:** `sink_id` (`"Audio Input pin (rendered)"`), property bag stub returning `DSGuid`, custom source filter with `IMediaSeeking` stub (`GetCurrentPosition -> 0xdeadbeef`), `send_frame()` threaded sample submission with generated PCM sine data.
- **Dependencies:** DirectSound (`DirectSoundCreate`, buffer format probing), DirectShow (`IMediaControl`, `IMediaEvent`, `IMemInputPin`), `amaudio.h`, `mmreg.h`, Wine `strmbase`.
- **Integration role:** Confirms renderer behavior within graph control flow: paused intermediate states, commit/decommit and receive paths, flush rejection rules, EOS to `EC_COMPLETE` timing, and unconnected-renderer event behavior.
- **Behavior highlights:** `test_media_types()` cross-checks `IPin_QueryAccept()` against actual DirectSound format support for multiple sample rates, channel counts, PCM/float depths.
- **Risks/study notes:** Hardware-dependent (`VFW_E_NO_AUDIO_HARDWARE` skip path). Timing/wait-based tests can be flaky under load. Several `todo_wine` expectations reflect known compatibility gaps (property bag/interface coverage, EOS rejection edge cases).

