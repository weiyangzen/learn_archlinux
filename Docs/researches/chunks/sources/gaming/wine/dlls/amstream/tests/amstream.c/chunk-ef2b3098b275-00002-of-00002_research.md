### `sources/gaming/wine/dlls/amstream/tests/amstream.c` (chunk 2/2)

**Purpose**
- This chunk is a dense conformance/regression suite for Wine’s `amstream` behavior, mainly around `IMediaStreamFilter`, `IAMMultiMediaStream`, DirectDraw media streams/samples, allocator semantics, seeking/time conversion, EOS handling, and async completion.
- It codifies many native-Windows quirks (including expected crashes, TODOs, and odd return codes) so Wine can match observed behavior.

**Important symbols and configuration**
- Core test groups:
  - `test_mediastreamfilter_*` (`get_state`, `stop_pause_run`, `support_seeking`, `seeking`, `get_current_stream_time`, `reference_time_to_stream_time`, `wait_until`, `end_of_stream`)
  - `test_ddrawstream_*` (`getsetdirectdraw`, `create_sample`, `qc`, `mem_allocator`, `set_format_dynamic`)
  - `test_ddrawstreamsample_*` (`get_media_stream`, `update`, `completion_status`, `get_sample_times`)
  - audio sample checks (`test_audiostreamsample_get_media_stream`, `test_audiostreamsample_get_audio_data`)
- Key helper/check patterns:
  - `check_mediastreamfilter_*()` parameterized validators for seeking methods and state transitions.
  - `get_ddrawstream_create_sample_desc_()` probes resulting surface descriptors after format/media-type negotiation.
- Key flags/codes exercised:
  - stream/sample flags: `SSUPDATE_ASYNC`, `SSUPDATE_CONTINUOUS`, `COMPSTAT_WAIT`, `COMPSTAT_NOUPDATEOK`, `COMPSTAT_ABORT`
  - state and EOS transitions: `STREAMSTATE_RUN/STOP`, `IPin_EndOfStream()`, `IMediaStreamFilter_Flush(cancel_eos)`
  - many HRESULT edge cases: `S_OK`, `S_FALSE`, `MS_S_PENDING`, `MS_S_ENDOFSTREAM`, `MS_S_NOUPDATE`, `MS_E_BUSY`, `MS_E_SAMPLEALLOC`, `E_NOINTERFACE`, `HRESULT_FROM_WIN32(ERROR_ALREADY_INITIALIZED)`, etc.
- `START_TEST(amstream)` provides full execution order and shows this chunk is part of a larger end-to-end AMStream test matrix.

**Dependencies**
- COM/DirectShow/AMStream interfaces (`IAMMultiMediaStream`, `IMediaStreamFilter`, `IMediaSeeking`, `IGraphBuilder`, `IMediaControl`, `IMemInputPin`, etc.).
- DirectDraw objects and pixel/surface descriptors (`IDirectDraw*`, `DDSURFACEDESC`, `DDPIXELFORMAT`, palettes).
- Test scaffolding from same file/adjacent helpers (`testfilter`, `testclock`, `graph`, async receive helpers, refcount helpers).
- Win32 threading/sync primitives (`CreateThread`, events, waits), used heavily for async timing and queue semantics.

**Integration role**
- Acts as behavioral contract tests for Wine’s AMStream stack, especially cross-component interactions:
  - graph state machine ↔ stream filter ↔ input pins
  - sample queueing/completion ↔ allocator behavior
  - reference clock scheduling ↔ sample timing and QC notifications
  - dynamic format requests ↔ pin reconnection/query-accept behavior
- The `START_TEST` order indicates these tests are intended to run as one cohesive compatibility suite, including loading a test AVI resource earlier in the run.

**Risks and fragile areas highlighted by tests**
- Timing/race sensitivity: many checks depend on thread scheduling and event timing; flaky behavior is possible.
- Known hangs are documented (e.g., `GetBuffer()` comments), indicating deadlock-prone paths.
- Native oddities are preserved (`if (0)` crash guards, TODO_WINE sections), so behavior may be intentionally non-intuitive.
- Reference-count correctness is critical; tests frequently assert exact outstanding refs and ownership transitions.
- Continuous-update queue semantics are subtle and easy to regress (status transitions, cancellation behavior, EOS/flush interactions).

**Study notes**
- `SupportSeeking(TRUE)` is a major gate: it controls seeking interface exposure and affects EC_COMPLETE notification behavior.
- EOS counting is stateful and nuanced:
  - reset/decrement behavior differs across `Stop`, `Pause->Run`, and `Flush(cancel_eos)` modes.
- DirectDraw sample/allocator behavior is highly state-dependent:
  - format changes while samples are live can fail (`MS_E_SAMPLEALLOC`);
  - sample media type propagation and reuse semantics are nontrivial.
- `CompletionStatus()` semantics are central:
  - queue order preservation, pending/no-update/end-of-stream transitions, and interaction with continuous mode are extensively specified.
- Dynamic `SetFormat()` during run emphasizes desired-vs-current format split and reconnection/query-accept constraints.
