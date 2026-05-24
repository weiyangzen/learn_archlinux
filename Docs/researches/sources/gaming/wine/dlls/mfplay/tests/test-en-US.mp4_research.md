# Research: sources/gaming/wine/dlls/mfplay/tests/test-en-US.mp4

Source group: `group-019020-f7bba899532c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/Makefile.in`
- **Purpose:** Declares the Wine test module for `mfplay` (`TESTDLL = mfplay.dll`) and the test source set.
- **Important symbols/config:** `IMPORTS` links MFPlay + Media Foundation + COM/UI dependencies (`mfplay`, `mfplat`, `mfuuid`, `ole32`, `user32`, `uuid`).
- **Dependencies:** Wine test build system and DLL import resolution.
- **Integration role:** Entry point for compiling and linking this test DLL into Wine’s test harness.
- **Risks:** Missing/incorrect imports can surface as link/runtime failures rather than compile errors.
- **Study notes:** Keep `IMPORTS` aligned with APIs exercised in `mfplay.c`; test media assets are brought in via `resource.rc`.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/mfplay.c`
- **Purpose:** Behavioral conformance tests for `IMFPMediaPlayer` and `IMFPMediaItem` in Wine’s MFPlay implementation.
- **Important symbols/config:**
- `check_interface_()` verifies COM `QueryInterface` support and expected `HRESULT`.
- `load_resource()` extracts embedded RCDATA media to a temp file for runtime playback/item creation.
- `test_callback_vtbl` provides minimal `IMFPMediaPlayerCallback` for API paths requiring callbacks.
- Test blocks: `test_create_player`, `test_shutdown`, `test_media_item`, `test_media_language`, `test_video_control`, `test_duration`, `test_playback_rate`.
- Uses `todo_wine_if()` / `broken()` for known Windows-version differences.
- **Dependencies:** Win32 (`CreateFileW`, `FindResourceW`, `CreateWindowA`, etc.), MFPlay/MF (`mfplay.h`, `mferror.h`), Wine test macros (`ok`, `START_TEST`), PROPVARIANT helpers.
- **Integration role:** Defines expected API contracts (argument validation, shutdown-state behavior, interface identity, language normalization, window/video control errors) that Wine MFPlay must match.
- **Risks:**
- Temp-file helper uses a static buffer and fixed names from resources; not thread-safe and collision-prone under parallel runs.
- Many assertions are strict `HRESULT` checks and may be sensitive to platform/version nuance.
- Binary fixture metadata is assumed stable; regenerating fixtures can silently shift expected outputs.
- **Study notes:**
- This file encodes a useful state machine: `EMPTY -> SHUTDOWN`, plus which calls remain valid post-shutdown (`GetState`, `GetVideoWindow`, pointer validation paths).
- Language tests imply MP4 normalization behavior differs from WMA handling.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/resource.rc`
- **Purpose:** Embeds all media fixtures as `RCDATA` resources.
- **Important symbols/config:** `@makedep` directives tie build dependencies to each binary media file.
- **Dependencies:** Resource compiler + Wine build dependency generation.
- **Integration role:** Enables tests to be self-contained (no external media files at runtime).
- **Risks:** Resource name strings must match `load_resource()` calls exactly.
- **Study notes:** Fixture naming encodes language variant intent (`eng`, `ang`, `und`, `en-US` across MP4/WMA).

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test-ang.mp4`
- **Purpose:** MP4 fixture for language-code handling (`ang` case).
- **Important symbols/config:** ISO BMFF atoms visible (`ftyp`, `mdat`, `moov`), encoded by FFmpeg (`Lavf/Lavc` strings).
- **Dependencies:** MF source reader/demux pipeline for MP4.
- **Integration role:** Used by `test_media_language`; expected result is **no exposed language** (`NULL`) in current assertions.
- **Risks:** If parser normalization rules change, expected language outcome may flip.
- **Study notes:** Compare its language atom fields against `test-eng.mp4`/`test-und.mp4` to understand MP4 mapping logic.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test-ang.wma`
- **Purpose:** WMA fixture carrying `ang` language metadata.
- **Important symbols/config:** ASF/WMA structure with UTF-16 metadata strings; FFmpeg encoder metadata present.
- **Dependencies:** ASF parser and WMA metadata extraction.
- **Integration role:** In `test_media_language`, expected stream language is `ang` (not normalized away).
- **Risks:** ASF metadata-field interpretation differences across implementations.
- **Study notes:** Contrasts with MP4 `ang` behavior; useful for container-specific language handling analysis.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test-en-US.mp4`
- **Purpose:** MP4 fixture for region-tagged language (`en-US`).
- **Important symbols/config:** Contains visible `elng` atom with `en-US`.
- **Dependencies:** MP4 parser support for extended language signaling.
- **Integration role:** `test_media_language` expects normalized value `en` from this file.
- **Risks:** Implementations that preserve full tag (`en-US`) may fail current expectation.
- **Study notes:** Key file for validating how MFPlay reduces locale tags to base language in MP4.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test-en-US.wma`
- **Purpose:** WMA fixture with `en-US` language string.
- **Important symbols/config:** UTF-16 `e n - U S` visible in metadata payload.
- **Dependencies:** ASF metadata extraction path.
- **Integration role:** `todo_check_media_language` marks expected `en-US` as currently todo in Wine.
- **Risks:** Known divergence area; behavior may vary by Windows/Wine version.
- **Study notes:** Primary regression target when implementing full locale-tag propagation for WMA.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test-en.wma`
- **Purpose:** WMA fixture with short language code `en`.
- **Important symbols/config:** UTF-16 `en` metadata visible.
- **Dependencies:** ASF parser.
- **Integration role:** Expected language result is `en`.
- **Risks:** Low, but sensitive to codepage/string parsing bugs.
- **Study notes:** Baseline WMA case for two-letter language extraction.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test-eng.mp4`
- **Purpose:** MP4 fixture for `eng` language metadata.
- **Important symbols/config:** Standard MP4 atom layout; FFmpeg metadata signatures.
- **Dependencies:** MP4 demux + MF metadata bridge.
- **Integration role:** `test_media_language` expects output `en` (three-letter to two-letter normalization).
- **Risks:** Mapping table changes (`eng` -> `en`) alter assertions.
- **Study notes:** Pair with `test-eng.wma` to observe container-dependent normalization differences.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test-eng.wma`
- **Purpose:** WMA fixture with `eng` metadata.
- **Important symbols/config:** UTF-16 `eng` present.
- **Dependencies:** ASF parser.
- **Integration role:** Expected output remains `eng` (no forced reduction to `en` in this test).
- **Risks:** If implementation normalizes WMA codes, this test will fail.
- **Study notes:** Explicitly documents current expectation that WMA preserves three-letter code.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test-und.mp4`
- **Purpose:** MP4 fixture for undefined language (`und`).
- **Important symbols/config:** MP4 atoms + FFmpeg metadata.
- **Dependencies:** MP4 language-field interpretation.
- **Integration role:** Expected language attribute is absent (`NULL`).
- **Risks:** Alternate implementations may expose literal `und`.
- **Study notes:** Important for “undefined language should not surface as concrete locale” policy.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test-und.wma`
- **Purpose:** WMA fixture with `und` metadata.
- **Important symbols/config:** UTF-16 `und` visible.
- **Dependencies:** ASF metadata extraction.
- **Integration role:** Expected result is literal `und`.
- **Risks:** Diverges from MP4 behavior by design; cross-container consistency may be questioned.
- **Study notes:** Useful for documenting that MFPlay behavior is container-path dependent, not globally normalized.

### FILE: `sources/gaming/wine/dlls/mfplay/tests/test.mp4`
- **Purpose:** General MP4 fixture used by media-item and stream-attribute tests.
- **Important symbols/config:** Rich MP4 structure (`ftyp`, `mdat`, `moov`, track/sample tables), visible metadata including `name=test` and FFmpeg tool tags.
- **Dependencies:** MP4 demux + MF stream/presentation attribute retrieval.
- **Integration role:** Backs checks for media-item creation, duration/streams, `MF_SD_LANGUAGE` (expected `en`), and optional `MF_SD_STREAM_NAME` (`test`, OS-version dependent).
- **Risks:** Binary regeneration can change duration/stream metadata and break strict assertions.
- **Study notes:** Core “happy-path” asset; if tests regress broadly, inspect this file first for fixture drift vs parser changes.

