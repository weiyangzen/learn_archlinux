# Research: sources/gaming/wine/dlls/winmm/tests/mcicda.c

Source group: `group-019785-11ebd914f03b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winmm/tests/mci.c`
- **Purpose:** Comprehensive conformance/regression test for WinMM MCI behavior across parser, waveaudio record/play, async notifications, auto-open semantics, MPEG/AVI digital video, windowing, scaling, threading, and boundary/range handling.
- **Important symbols/config:** `MCI_PARMS_UNION` (shared param storage), `dbg_mcierr()` (error decoding), `test_notification_dbg()` (MM_MCINOTIFY assertions with delayed-message tolerance), `ok_saved` (tracks whether generated `tempfile.wav` exists), `load_resource()` (extracts `test.mp3/.mpg/.avi` to temp dir), many `todo_wine` and `broken()` paths for version-specific behavior.
- **Dependencies:** Win32 APIs (`CreateWindowEx`, messages, file/resource APIs), WinMM/MCI command and string interfaces (`mciSendCommand*`, `mciSendStringA`), wave device enumeration (`waveInGetNumDevs`, `waveOutGetNumDevs`), Wine test harness (`ok`, `skip`, `todo_wine`, `trace`).
- **Integration role:** Acts as the central behavioral spec for Wine’s MCI implementation; downstream files reuse its helpers (notably `dbg_mcierr` pattern). Exercises both ANSI/Wide paths and mixes command-level and parser-level validation.
- **Risks/fragility:** Hardware/audio-driver dependence, locale-dependent strings, timing-sensitive async checks (`Sleep`, delayed notifications), and OS-specific divergences (Win9x/NT/Win7/Win10) make failures potentially environment-dependent.
- **Study notes:** Focus first on `START_TEST(mci)` flow, then parser tests (`test_mciParser`), then waveform lifecycle (`open/record/save/play/async/auto-open`), and finally digital video window/style/rect semantics (`test_video_window`, `test_scaling`, `test_avi_end_position`), which encode many subtle compatibility expectations.

## `sources/gaming/wine/dlls/winmm/tests/mcicda.c`
- **Purpose:** Tests MCI CD-audio (`cdaudio`) correctness: open/shareable behavior, capability/status/info semantics, track/time-format logic (MSF/TMSF/ms), play/pause/resume/seek/stop, notifications, and edge cases with mixed/data/audio discs.
- **Important symbols/config:** Local `MCI_PARMS_UNION`, `MSF_Add()` for CD frame arithmetic (`CDFRAMES_PERSEC=75`), `ok_open` baseline open result, `test_notification_dbg()` for MM_MCINOTIFY verification, heavy `todo_wine`/`broken` annotations for native divergence.
- **Dependencies:** WinMM MCI APIs, message queue handling, and `dbg_mcierr()` imported from `mci.c` (`extern`) to normalize diagnostics.
- **Integration role:** Complements `mci.c` by covering physical-media semantics not represented by wave/file-only tests; validates how Wine maps CD driver realities into MCI contracts.
- **Risks/fragility:** Highly hardware/media-dependent (no CD-ROM, blank disc, unreadable media, data-only discs, virtualization quirks), with timing sleeps and non-deterministic drive/head behavior that can cause flaky results.
- **Study notes:** Read `test_play()` as primary spec; it documents expected notification ordering and many historical Windows inconsistencies. `test_openclose()` encodes drive-letter/open-flag corner cases worth preserving during refactors.

## `sources/gaming/wine/dlls/winmm/tests/midi.c`
- **Purpose:** Broad validation of MIDI input/output/stream APIs plus MIDI-related MCI sequencer checks, including callbacks, header state transitions, SysEx handling, volume behavior, timing/position accounting, and edge parameter validation.
- **Important symbols/config:** Global callback capture state (`cbmsg/cbval1/cbval2/cbinst`), `callback_func`, `test_notification_dbg()` (window vs function callback modes), SysEx payloads (`SysEx_reset`, volume off/full), stream fixtures (`strmEvents`, `strmNops*`), `playStream()` wait logic, VMware detection helpers (`on_vmware`) for known driver issues.
- **Dependencies:** WinMM MIDI APIs (`midiIn*`, `midiOut*`, `midiStream*`), MCI string API for sequencer query, COM init (`CoInitialize` for Win10), registry APIs for VM detection, shared `mmsys_error()` from `wave.c`.
- **Integration role:** Defines expected WinMM MIDI semantics that Wine drivers/mappers/synth backends must match, including subtle message/callback ordering and `MIDIHDR` flag transitions.
- **Risks/fragility:** Real-device and synth backend variability (Timidity/FluidSynth/mapper), async timing sensitivity, VM-specific driver bugs, and callback-mode differences can produce intermittent outcomes.
- **Study notes:** Best read in layers: `test_midi_infns` (input basics), `test_midi_outfns` (output + MCI sequencer), then `test_midiStream` (most complex; encodes timing model, property rules, and event-packet invariants).

## `sources/gaming/wine/dlls/winmm/tests/mixer.c`
- **Purpose:** Exercises mixer API enumeration, line/control metadata retrieval, parameter validation, open/close callback modes, and optional interactive read/write verification of control values (volume/mute/boolean).
- **Important symbols/config:** Stringifier helpers (`line_flags`, `component_type`, `target_type`, `control_type`, `control_flags`), `compare_uint()` for tolerance, ANSI/Wide mirrored paths (`mixer_test_deviceA/W`, `mixer_test_controlA/W`), `winetest_interactive` gate for mutating hardware controls.
- **Dependencies:** WinMM mixer APIs (`mixerGetDevCaps*`, `mixerOpen`, `mixerGetLineInfo*`, `mixerGetLineControls*`, `mixerGet/SetControlDetails*`), shared `mmsys_error()` from `winmm_test.h`/test utilities.
- **Integration role:** Provides low-level contract coverage for mixer topology/control surfaces and argument validation, across both A and W entry points.
- **Risks/fragility:** Device-driver heterogeneity and legacy OS differences (`NOTSUPPORTED`, `INVALPARAM`, `NODRIVER`) can vary; interactive writes can alter live mixer state (tests attempt restore).
- **Study notes:** `test_mixerOpen()` captures callback/open flag semantics; `mixer_test_deviceA/W()` are topology walkers and the main source of expected line/control structure behavior.

