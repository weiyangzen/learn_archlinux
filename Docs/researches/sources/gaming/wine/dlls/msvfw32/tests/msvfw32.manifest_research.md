# Research: sources/gaming/wine/dlls/msvfw32/tests/msvfw32.manifest

Source group: `group-019191-72c40fc222e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msvfw32/tests/Makefile.in`
- **Purpose:** Declares the `msvfw32.dll` Wine test module build inputs.
- **Important symbols/config:** `TESTDLL = msvfw32.dll`; `IMPORTS = msvfw32 advapi32 gdi32 user32`; `SOURCES = drawdib.c mciwnd.c msvfw.c msvfw32.rc`.
- **Dependencies:** Links test code against VfW + core Win32/user/graphics/crypto-supporting DLL imports.
- **Integration role:** Entry point wiring for this test suite; controls which test translation units/resources are compiled.
- **Risks:** Missing/changed import list can cause link/runtime failures in tests that use hooks, windows, crypto, or codec APIs.
- **Study notes:** This file is the authoritative composition list for the suite.

### FILE: `sources/gaming/wine/dlls/msvfw32/tests/drawdib.c`
- **Purpose:** Verifies `DrawDibDraw()` behavior, especially `BITMAPINFOHEADER.biSizeImage` handling and invalid geometry rejection.
- **Important symbols/config:** `get_stride()`, `get_dib_size()`, `hash_dib()` (SHA-1 via CryptoAPI), `init_bmi()`, `test_DrawDib_sizeimage()`, `START_TEST(drawdib)`.
- **Dependencies:** `vfw.h` DrawDib APIs, GDI DIB section APIs, CryptoAPI (`CryptAcquireContext`, hashing), Wine test macros.
- **Integration role:** Pixel-output regression test using fixed expected hashes across multiple input size/shape cases.
- **Risks:** Hash check is skipped when SHA-1 provider is unavailable; strict expected hashes may be sensitive to backend pixel differences; some API failures only short-circuit test branches.
- **Study notes:** Key behavioral assertion: valid draw output is accepted even with `biSizeImage` set to 0/too small/too large in certain cases, while invalid dimensions should fail.

### FILE: `sources/gaming/wine/dlls/msvfw32/tests/mciwnd.c`
- **Purpose:** Tests MCIWnd creation semantics (ANSI/Unicode path passing, open message type, style defaults) and basic audio open/playback path.
- **Important symbols/config:** `create_avi_file()` (handcrafted AVI fixture), CBT hook `hook_proc()`, `proxy_MCIWndProc()`, `test_window_create()`, `test_MCIWndCreate()`, `load_resource()`, `test_audio_playback()`.
- **Dependencies:** User32 windowing/hooks/messages, VfW MCIWnd APIs, file/resource APIs, embedded `test.mp3`.
- **Integration role:** Validates wrapper behavior around `MCIWndCreateA/W` and direct `CreateWindowExA/W("MCIWndClass")`, including message contract (`MCIWNDM_OPENA/W`) and style/id behavior.
- **Risks:** Hook/message-pump timing sensitivity; handcrafted AVI layout assumptions; environment-specific divergences noted by `todo_wine`/`broken(...)`; temp-file/resource IO failure paths.
- **Study notes:** Strong focus on pointer-vs-content matching of create params and ANSI/Unicode dispatch correctness, not deep decode fidelity.

### FILE: `sources/gaming/wine/dlls/msvfw32/tests/msvfw.c`
- **Purpose:** Broad VfW codec-manager regression suite: codec open/locate/query, sequential compression, codec enumeration/install/remove, display-format negotiation.
- **Important symbols/config:** `test_OpenCase()`, `test_Locate()`, `test_ICSeqCompress()`, `test_ICInfo()`, `test_ICGetDisplayFormat()`, callback drivers `enum_driver_proc()` and `gdf_driver_proc()`, helper `get_stride()`, `get_size_image()`.
- **Dependencies:** `vfw.h` IC* APIs, codec availability (e.g., `MSVC`, `cvid`, `mrle`), registry/system.ini write capability for install tests, Wine test framework.
- **Integration role:** Encodes Windows-compatible edge behavior for VfW internals, including case sensitivity quirks, format fallback order, and runtime-installed driver visibility rules.
- **Risks:** Highly environment-dependent (codec presence, permissions); includes `todo_wine` expectations; touches registry/INI state (with cleanup); behavior may vary across Windows versions/backends.
- **Study notes:** Valuable for understanding real-world VfW compatibility traps: `ICOpen` vs `ICLocate` case behavior differences, and `ICGetDisplayFormat()` fallback/probing contract.

### FILE: `sources/gaming/wine/dlls/msvfw32/tests/msvfw32.manifest`
- **Purpose:** Test executable manifest.
- **Important symbols/config:** `assemblyIdentity` (`Wine.msvfw32.Test`, version `1.0.0.0`), `requestedExecutionLevel level="asInvoker"`.
- **Dependencies:** Used by resource script as `RT_MANIFEST`.
- **Integration role:** Stabilizes runtime privilege context for tests without elevation.
- **Risks:** Privilege-sensitive tests (e.g., registry writes) may still fail under restricted tokens; manifest does not request elevation.
- **Study notes:** Consistent with test intent: run under caller context and adapt with skips/todo where permissions differ.

### FILE: `sources/gaming/wine/dlls/msvfw32/tests/msvfw32.rc`
- **Purpose:** Binds runtime resources for tests.
- **Important symbols/config:** Manifest resource (`1 RT_MANIFEST msvfw32.manifest`), audio fixture resource (`test.mp3 RCDATA "test.mp3"`), `@makedep` hints.
- **Dependencies:** `winuser.h`, `msvfw32.manifest`, binary `test.mp3`.
- **Integration role:** Supplies embedded assets consumed by `mciwnd.c` (`load_resource()` and playback/open test).
- **Risks:** Missing/changed resource names break `FindResourceW` lookups; binary fixture corruption invalidates playback test path.
- **Study notes:** Resource naming is contractually significant (`L"test.mp3"` literal lookup in code).

### FILE: `sources/gaming/wine/dlls/msvfw32/tests/test.mp3`
- **Purpose:** Embedded MP3 fixture used by audio-path tests.
- **Important symbols/config:** Binary asset with ID3/LAME-like metadata; referenced as `RCDATA` resource name `test.mp3`.
- **Dependencies:** Loaded through Win32 resource APIs and written to temp file before `MCIWNDM_OPENW`.
- **Integration role:** Provides deterministic local media input so tests do not rely on external files/network.
- **Risks:** Binary/non-text file is hard to diff-review; accidental re-encode may alter behavior/headers; decoder availability still affects open/play outcome.
- **Study notes:** Treat as opaque test data; provenance comment in `.rc` documents ffmpeg generation command.

