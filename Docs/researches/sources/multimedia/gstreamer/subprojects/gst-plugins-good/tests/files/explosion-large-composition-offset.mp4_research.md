# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4`
Chunk count: 12

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00001-of-00012_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00002-of-00012_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00003-of-00012_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00004-of-00012_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00005-of-00012_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00006-of-00012_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00007-of-00012_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00008-of-00012_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00009-of-00012_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00010-of-00012_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00011-of-00012_research.md` |
| 12 | 2883584-2913363 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4/chunk-8057e5a3bfc4-00012-of-00012_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8057e5a3bfc4-00001-of-00012`

### CHUNK Notes — `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4` (bytes `0-262144`)

**Purpose**
- Binary MP4 test asset for GStreamer test suite (`gst-plugins-good/tests/files`).
- Filename and structure suggest it is meant to exercise **composition/timestamp offset** behavior (likely around demux/compositor timing).

**Important symbols / configuration seen in this chunk**
- MP4 box layout present: `ftyp` → `moov` → `trak`(video+audio) → `mdat`.
- `ftyp`: compatible brands include `isom`, `iso2`, `avc1`, `mp41`.
- Two tracks detected:
  - Video track (`hdlr` = `vide`, `VideoHandler`) with `avc1` sample entry and `avcC`.
  - Audio track (`hdlr` = `soun`, `SoundHandler`) with `mp4a` + `esds` (AAC-style signaling).
- Timing/index boxes include `stts`, `ctts`, `stss`, `stsc`, `stsz`, `stco` and `edts/elst` (edit list), which is central for offset semantics.
- Metadata shows muxer tag: `Lavf61.7.100`.
- `mdat` contains H.264 encoder signature string from `x264` with detailed encode options (CRF/VBV/ref/bframes/etc.), confirming fixture provenance.

**Dependencies**
- Depends on ISO BMFF/MP4 parser behavior (e.g., GStreamer `qtdemux` path).
- Video decode path depends on H.264/AVC support; audio path depends on MPEG-4 AAC support.
- Correct behavior depends on handling of `ctts` + `elst` + sample tables together.

**Integration role**
- Serves as a deterministic fixture for tests that verify timestamp mapping and A/V sync under composition offset/edit-list conditions.
- Likely used to catch regressions where decode order timestamps, composition timestamps, or initial stream offsets are mishandled.

**Risks / gotchas**
- Large dense sample tables (`ctts/stsz/stco`) make parser edge cases more likely.
- `elst` + `ctts` interactions are easy to regress (off-by-one frame, shifted start, A/V skew).
- Re-encoding/re-muxing this file would likely invalidate expected timing behavior in tests.
- Only first chunk is visible; full-file conclusions (exact duration/sample counts) should be verified with full parse.

**Study notes**
- If deeper validation is needed, inspect full file with `ffprobe -show_streams -show_frames` or an MP4 box dumper to confirm:
  - exact edit-list offsets,
  - composition-time deltas,
  - keyframe map (`stss`),
  - track timescales/durations.
- For GStreamer debugging, compare demuxed PTS/DTS against expected offset behavior at pipeline start.

### Chunk 2: `chunk-8057e5a3bfc4-00002-of-00012`

### Chunk Notes: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4` (bytes `262144-524288`)

- **Purpose (inferred from path/name):** This is test media data, likely used to validate handling of **large composition timestamp offsets** in MP4 streams.
- **What this chunk contains:** The slice is almost entirely high-entropy binary payload with no stable source-code symbols. It looks like encoded sample data (likely inside MP4 `mdat`), not container metadata/tables.
- **Notable observations:**
  - No clear human-readable MP4 box headers in this range.
  - A long repeated `Z` sequence appears, suggesting synthetic/padded/marker-like payload content in part of the stream.
- **Dependencies / consumers:**
  - Used by GStreamer test pipeline components that read MP4 fixtures (e.g., demux/parsing/decoder path).
  - Behavior depends on MP4 demux timing interpretation rather than this chunk being directly human-edited.
- **Integration role:** Contributes bulk encoded samples for a regression fixture; useful for reproducing timestamp/ordering behavior under larger sample data.
- **Risks:**
  - Binary fixture corruption is hard to review in diffs.
  - Any accidental byte change can invalidate timing behavior and cause hard-to-diagnose test failures.
  - Large binary fixtures can increase repo/test I/O cost.
- **Study notes / next checks:**
  - Inspect MP4 structure (`ctts`, `stts`, `stsz`, keyframe/sample maps) with `ffprobe`/`mp4dump`.
  - Map this byte range to sample indices to confirm whether it is strictly media payload vs. timing-related box data.
  - If test intent is composition-offset-specific, verify assertions are tied to timestamps, not decode-only success.

### Chunk 3: `chunk-8057e5a3bfc4-00003-of-00012`

### Chunk Notes: `explosion-large-composition-offset.mp4` (bytes `524288-786432`)

**Purpose**
- This chunk is part of a binary MP4 test asset under GStreamer’s `gst-plugins-good` test files.
- From filename context, the asset is likely used to validate composition-time offset handling (e.g., CTS/DTS timing behavior), not human-readable logic.

**Important symbols / configuration visible in this chunk**
- No source-code symbols, constants, or structured text fields are visible here.
- The data is mostly compressed media payload bytes (high-entropy stream-like content), with occasional repeated byte patterns (e.g., long `Z` runs) that may be encoder padding or synthetic test content.
- No reliably readable MP4 box headers (`ftyp/moov/moof/mdat`) are visible in this slice, so box-level config cannot be confirmed from this chunk alone.

**Dependencies**
- Depends on MP4/ISO BMFF demux/parsing behavior in GStreamer (typically `qtdemux` path).
- Downstream behavior depends on codec parser/decoder elements selected by caps negotiation during tests.

**Integration role**
- Acts as fixture input for automated multimedia tests.
- Likely exercises timestamp/composition-offset edge cases in demux/parser/decoder pipelines, helping catch regressions in timing logic.

**Risks / caveats**
- Binary fixture files are opaque in chunked text view; semantic meaning is limited without full container parsing.
- If this asset is modified/re-encoded, timing metadata can change silently and invalidate timing-sensitive tests.
- Chunk-local inspection cannot verify track layout, timescale, codec IDs, or exact CTS offset tables.

**Study notes**
- For deeper analysis, inspect full-file MP4 box structure (`moov/trak/mdia/minf/stbl`, especially `ctts`/`stts`) with a container parser.
- Correlate this fixture with the specific test case(s) that reference it to confirm what offset behavior is being asserted.

### Chunk 4: `chunk-8057e5a3bfc4-00004-of-00012`

## CHUNK `chunk-8057e5a3bfc4-00004-of-00012`  
**Source:** `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4`  
**Range:** bytes `786432-1048576` (mid-file payload slice)

- **Purpose (inferred):** This appears to be part of a binary MP4 test fixture used by GStreamer `gst-plugins-good` tests; the filename suggests it targets **large composition timestamp offset** behavior.
- **What’s in this chunk:** The data is high-entropy binary media payload, with no stable human-readable metadata in this slice. This is consistent with encoded sample data (likely `mdat` region), not structure tables.
- **Important symbols/config in this slice:** No explicit config atoms/keys are directly readable here. A few byte patterns like `00 00 03` appear, which are common in encoded video bitstreams, but this chunk alone is insufficient to identify codec/container internals confidently.
- **Dependencies:** Proper use depends on MP4/ISO-BMFF demux support and the matching decoder chain in the test environment (via GStreamer demux/decode elements).
- **Integration role:** Serves as a deterministic media input for regression tests around demux/decode timing, especially composition offset handling.
- **Risks:**  
  - Any byte-level modification corrupts fixture semantics.  
  - Text-mode tooling, newline normalization, or VCS mishandling can break the file silently.  
  - Chunk-only review cannot validate global timing tables (`ctts`, `stts`) or track headers; those likely live elsewhere in the file.
- **Study notes:**  
  - Inspect full-file MP4 atoms/timing tables (`ctts`, `stts`, `mdhd`, `trak`) with a container inspector.  
  - Record checksum and duration/frame-count for fixture integrity checks.  
  - Confirm this file’s expected behavior in the specific GStreamer test case that references it.

### Chunk 5: `chunk-8057e5a3bfc4-00005-of-00012`

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4` (chunk `1048576-1310720`)
- **Purpose**
  - Binary test fixture media for `gst-plugins-good` test suite.
  - From filename, likely intended to exercise handling of **large composition timestamp offsets** in MP4 streams.

- **Important symbols/configuration in this chunk**
  - No source symbols/constants (this is compressed media data, not code).
  - This byte range is high-entropy binary with no readable MP4 box headers visible, so it is likely inside media payload (`mdat`) rather than metadata tables (`moov`/`ctts`/`stts`).

- **Dependencies**
  - Consumed by GStreamer test pipelines and MP4 demux/parser components.
  - Practical dependency is on container/timestamp correctness of this fixture, not compile-time linkage.

- **Integration role**
  - Acts as a deterministic regression input under `tests/files/`.
  - Enables automated validation of MP4 timestamp/composition-offset behavior across demux/decode paths.

- **Risks**
  - Opaque binary fixture: hard to review diffs manually.
  - If corrupted or re-encoded, tests may fail non-obviously or stop covering the intended edge case.
  - Large fixture files can increase repo/test I/O cost.

- **Study notes**
  - This chunk alone does not expose structural MP4 metadata, so offset semantics cannot be confirmed from it directly.
  - To verify intent, inspect full-file MP4 boxes (especially `ctts`/`stts`) with media tooling and correlate with the specific test case that references this file.

### Chunk 6: `chunk-8057e5a3bfc4-00006-of-00012`

### CHUNK Analysis — `explosion-large-composition-offset.mp4` (bytes `1310720-1572864`)

- **Purpose**
  - This chunk is raw binary media payload from a test asset in `gst-plugins-good/tests/files/`.
  - From the filename/path, the file is likely a fixture for validating MP4 timestamp/composition-offset handling in GStreamer tests.

- **Important symbols/configuration**
  - No source symbols, APIs, or config keys are present in this chunk (it is encoded binary data).
  - This byte range appears to be inside compressed stream data (likely `mdat` region), not metadata headers.

- **Dependencies**
  - Indirectly depends on GStreamer demux/parser/decoder components used by the tests that load this fixture.
  - Exact codec/container details are not reliably derivable from this chunk alone.

- **Integration role**
  - Acts as deterministic input for regression/integration tests under `gst-plugins-good`.
  - The “large-composition-offset” naming suggests it is used to exercise nontrivial PTS/DTS/composition timing behavior.

- **Risks**
  - Binary fixtures are opaque and hard to review; accidental corruption is difficult to spot in diffs.
  - Decoder/platform variance can make timing-sensitive media tests flaky if assertions are too strict.
  - Large fixtures increase repo size and CI I/O cost.

- **Study notes**
  - To fully characterize this asset, inspect full-file MP4 boxes and timing tables (`ctts`, `stts`, `stsz`, `stco/co64`) with `ffprobe`/`mp4dump`.
  - Cross-check which specific test references this filename to map expected behavior and assertions.

### Chunk 7: `chunk-8057e5a3bfc4-00007-of-00012`

## CHUNK Notes — `chunk-8057e5a3bfc4-00007-of-00012`
**Source file:** [explosion-large-composition-offset.mp4](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4)  
**Byte range analyzed:** `1572864–1835008` (middle/later segment)

- **Purpose (from observable context):**
  - This chunk is high-entropy binary media payload, consistent with compressed video/audio sample data inside MP4 (likely `mdat` region), not human-readable metadata.
  - From filename, this asset is likely used to test handling of large composition-time offsets (inference from name, not directly verifiable from this chunk alone).

- **Important symbols/configuration visible in this chunk:**
  - No clear MP4 box headers (`ftyp`, `moov`, `trak`, `ctts`, etc.) are readable in this slice.
  - No stable textual markers/config strings; content appears as codec bitstream bytes and packetized sample payload.

- **Dependencies:**
  - Requires an MP4 demuxer and relevant codec decoders to interpret (in repo context: GStreamer demux/decoder stack).
  - Any timestamp/offset semantics depend on container metadata likely located in other file regions (not this chunk).

- **Integration role:**
  - Functions as a test fixture asset, consumed by automated multimedia tests rather than source logic.
  - This chunk contributes raw frame/sample data that tests decode/sync paths under timing conditions defined elsewhere in the file.

- **Risks / failure modes:**
  - Byte corruption in this region would likely cause decode artifacts, frame drop, parser errors, or test instability.
  - Because this slice lacks structural headers, validating timing-offset intent from this chunk alone is not possible; conclusions about `ctts`/PTS behavior must come from `moov` metadata chunks.

- **Study notes / next verification steps:**
  - Inspect earlier/later chunks for MP4 atom tables (`moov`, `stbl`, `ctts`, `stts`, `stsz`, `stco/co64`) to confirm composition-offset test intent.
  - Use container tools (`ffprobe`, `mp4dump`, `gst-discoverer-1.0`) on the full file to map this byte range to sample indices and decode timestamps.

### Chunk 8: `chunk-8057e5a3bfc4-00008-of-00012`

### CHUNK: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4` (bytes `1835008-2097152`)

- **Purpose (inferred from path/name):** Binary test fixture for GStreamer `gst-plugins-good` tests, likely exercising **large composition timestamp offset** behavior in MP4 playback/demux/timestamp handling.
- **What this chunk contains:** This slice is high-entropy binary media payload; no human-readable source or metadata fields are visible here.  
  - Likely inside compressed sample data (commonly MP4 `mdat`) rather than header/box definitions.
- **Important symbols/configuration in this chunk:** None directly observable in this window.  
  - No parseable identifiers, constants, or structured test params appear in the provided bytes.
- **Dependencies:** Consumed indirectly by test code via MP4 parsing/decoding stack (demux, timestamp/composition offset logic, and codec pipeline used by the relevant test).
- **Integration role:** Acts as a regression/behavior fixture; correctness depends on exact byte stability so tests can validate timing/composition behavior against expected outcomes.
- **Risks:**
  - Silent corruption or re-encoding of fixture can invalidate timing semantics while still producing a playable file.
  - Binary diffs are hard to review; accidental edits are easy to miss.
  - Large fixture size increases repo/test I/O cost.
- **Study notes:**
  - To understand semantics, inspect MP4 box/timing metadata from file start (e.g., `moov`, `stts`, `ctts`, `stss`) using tooling like `ffprobe`/`mp4dump`.
  - Track checksum in tests/docs to detect unintended fixture drift.
  - Correlate with the specific test case that references this filename to confirm expected composition-offset assertions.

### Chunk 9: `chunk-8057e5a3bfc4-00009-of-00012`

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4` (CHUNK `00009/00012`)

- **Purpose**
  - This chunk is raw binary media payload from an MP4 test fixture, not source code.
  - From the filename/path (**inference**), it is likely used to test handling of **large composition timestamp offsets** in MP4 demux/decode paths.

- **Important symbols/configuration**
  - No readable symbols, structs, or config values are extractable from this binary slice alone.
  - Any relevant MP4 box metadata (`moov`, `stts`, `ctts`, etc.) cannot be reliably identified from this excerpt without container parsing tools.

- **Dependencies**
  - Consumed by GStreamer test code under `gst-plugins-good/tests`.
  - Runtime dependency is on components that parse/decode MP4 (demuxer/parser/decoder pipeline), but exact element usage is outside this chunk.

- **Integration role**
  - Acts as a fixed regression/behavior fixture in test data.
  - Filename suggests it targets timestamp/order correctness rather than API-level logic.

- **Risks**
  - Binary fixtures are opaque in reviews; intent can drift from actual coverage.
  - Large binary test assets increase repo size and CI I/O cost.
  - If referenced tests are weak, this file may become “present but not asserting” meaningful behavior.

- **Study notes**
  - Confirm actual use sites with grep over tests for `explosion-large-composition-offset.mp4`.
  - Inspect full file metadata via `ffprobe`/`mp4dump` to verify codec, timebase, and `ctts` characteristics.
  - Cross-check assertions: ensure tests validate timestamp behavior (PTS/DTS/composition offsets), not just successful playback/parsing.

### Chunk 10: `chunk-8057e5a3bfc4-00010-of-00012`

### CHUNK Notes — `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4` (bytes `2359296-2621440`)

- **Purpose (inferred from path/name):**
  - This is a binary segment of a test media fixture used by `gst-plugins-good` tests, likely for validating handling of **large composition timestamp offsets** in MP4 streams.

- **What this chunk contains:**
  - The chunk is high-entropy binary data (no readable structure in this slice), consistent with **encoded media sample payload** rather than MP4 box headers/metadata.
  - Size of this slice is `262,144` bytes, and it appears to be mid-file payload.

- **Important symbols/configuration visible in this chunk:**
  - No reliable textual symbols, config keys, or box labels are visible in this partial binary view.
  - Any meaningful MP4 structure (`moov`, `trak`, `ctts`, etc.) is likely outside this byte range or not recoverable from this rendering.

- **Dependencies:**
  - Consumed by GStreamer test pipelines and MP4 parsing/demux components (notably `qtdemux`-related behavior), plus whichever decoder is needed by the stream codec.
  - Depends on test harness behavior that loads fixture files from `tests/files/`.

- **Integration role:**
  - Acts as a **golden input artifact** for regression/behavior tests.
  - Not source code; correctness is in how parsers/timestamp logic interpret it during automated tests.

- **Risks / maintenance concerns:**
  - Opaque fixture: hard to review manually; accidental replacement can silently alter test intent.
  - Large binary assets increase repo weight and can complicate diffs/reviews.
  - If test expectations rely on precise timing/sample layout, re-encoding this file could invalidate tests even if playback still “works.”

- **Study notes / next verification steps:**
  - For actionable analysis, inspect full-file MP4 box/timing metadata with tools like `ffprobe`/`mp4dump` (especially `ctts`, `stts`, sample tables).
  - Correlate this fixture with the exact test case(s) referencing `explosion-large-composition-offset.mp4` to confirm expected timestamp behavior.

### Chunk 11: `chunk-8057e5a3bfc4-00011-of-00012`

### CHUNK Analysis: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4` (bytes `2621440-2883584`)

- **Purpose (inferred from path/name):** Test media fixture for GStreamer `gst-plugins-good` focused on **large composition offset** behavior (likely CTS/DTS offset handling in demux/decode pipelines).
- **What this chunk contains:** High-entropy binary payload consistent with compressed MP4 sample data, likely mid-`mdat` region. No reliable human-readable MP4 box headers or structured text are visible in this slice.
- **Important symbols/configuration visible in chunk:** None directly parseable from raw bytes. Any key timing metadata (`ctts`, `stts`, edit lists, track timescale) is likely outside this chunk or not text-visible here.
- **Dependencies:** Consumed at runtime by GStreamer test code through MP4 demuxing/parsing and codec decode elements. Not a build-time/source dependency; it is a binary test asset dependency.
- **Integration role:** Provides deterministic real-media input to validate timestamp/composition-offset correctness and regressions in parser/demux timing logic.
- **Risks:**
  - Silent binary corruption in this region can cause decode failures or timing assertion regressions.
  - Difficult to review in diffs; accidental replacement may not be obvious.
  - Asset licensing/provenance must remain documented since it is committed test media.
- **Study notes / next checks:** To extract actionable structure, inspect full file with `ffprobe`/`mp4dump` (track metadata, `ctts`/`stts`, sample tables, keyframe layout) and correlate with the specific test expectations using this fixture.

### Chunk 12: `chunk-8057e5a3bfc4-00012-of-00012`

## Chunk Research Notes: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/explosion-large-composition-offset.mp4` (chunk `00012/00012`)

- **Purpose**
  - This is a binary media test asset (`.mp4`) under GStreamer `gst-plugins-good/tests/files`, likely used as fixture input for automated media pipeline/tests.
  - The chunk content is raw binary payload, not source code.

- **Important symbols/configuration**
  - No readable symbols, function names, or config keys appear in this chunk.
  - This byte range (`2883584-2913363`) is near file end and looks like encoded stream/container data rather than metadata in plain text.

- **Dependencies**
  - Indirect dependency on GStreamer test harnesses that load fixture files from `tests/files/`.
  - Runtime dependency is media demux/decoder behavior in GStreamer (not visible in this chunk itself).

- **Integration role**
  - Serves as deterministic input data for regression or behavior tests (especially timing/composition-offset scenarios suggested by filename).
  - Not executed directly; consumed by test code elsewhere in the repo.

- **Risks**
  - Binary fixtures are opaque in review; corruption or replacement can be hard to detect without checksums/metadata checks.
  - Large binary fixtures increase repo size and test I/O cost.
  - Without accompanying documentation, intent of this specific fixture is inferred mainly from filename.

- **Study notes**
  - This chunk alone is insufficient to extract codec/container structure or timing tables safely.
  - For deeper analysis, inspect full-file MP4 atoms (e.g., `moov`, `trak`, `ctts`) with media tools and correlate with tests that reference this exact filename.
