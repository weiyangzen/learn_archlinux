# Research: sources/gaming/wine/dlls/avifil32/icmstream.c

Source group: `group-018491-27d2e44882d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/avifil32/icmstream.c`

- **Purpose:** Implements an `IAVIStream` wrapper that transparently compresses/decompresses video frames using Video for Windows ICM (`HIC`) around an underlying stream (`pStream`).
- **Important symbols/configuration:**  
  - `IAVIStreamImpl`: core state (underlying stream, codec handle, frame caches, quality/rate-control state).  
  - `AVIFILE_CreateICMStream`: factory for this wrapper stream.  
  - `ICMStream_fnSetFormat` + `AVIFILE_OpenGetFrame`: codec initialization path (input/output formats, `ICCompressBegin`, optional `ICDecompressBegin` for temporal codecs).  
  - `AVIFILE_EncodeFrame`: keyframe scheduling + quality/datarate adaptation (`dwBytesPerFrame`, `dwUnusedBytes`, `ICCOMPRESS_KEYFRAME`).
  - Constants: `MAX_FRAMESIZE`, `MAX_FRAMESIZE_DIFF`.
- **Dependencies:** VFW APIs (`IAVIStream_*`, `AVIStreamGetFrame*`, `IC*` codec APIs), Win32 types, `avifile_private.h`.
- **Integration role:** Sits between AVI client code and raw video stream, enabling `AVIMakeCompressedStream`-style behavior in Wine’s `avifil32`.
- **Risks / correctness concerns:**  
  - Compressed write path appears to pass `byteswritten`/`sampwritten` in swapped order to `IAVIStream_Write`, which can corrupt caller-observed results.  
  - `AddRef`/`Release` also ref/unref nested `pStream` on every call; unusual lifetime coupling can complicate ownership behavior.  
  - Several early-return error paths after partial allocations/codec init rely on final object teardown; transient leaks/state skew are possible until release.
  - `ICMStream_fnSetInfo` is stubbed (`E_FAIL`), so metadata mutation support is incomplete.
- **Study notes:** Focus on the lifecycle transitions (`Create` → `SetFormat`/`OpenGetFrame` → `Read/Write` → `Release`) and how temporal compression uses `lpbiPrev/lpPrev` to feed prior-frame context.

## FILE: `sources/gaming/wine/dlls/avifil32/tmpfile.c`

- **Purpose:** Implements a lightweight in-memory `IAVIFile` aggregator over existing `PAVISTREAM` objects (a temporary virtual AVI file view).
- **Important symbols/configuration:**  
  - `ITmpFileImpl`: stores `AVIFILEINFOW` + stream pointer array.  
  - `AVIFILE_CreateAVITempFile`: constructor that imports streams, computes aggregate length/size/dimensions.  
  - `ITmpFile_fnGetStream`: resolves by `fccType` + index.
- **Dependencies:** VFW stream/file interfaces, `AVIStreamInfoW`, `AVIStreamSampleToTime`, shared headers (`avifile_private.h`, `extrachunk.h` included but not used here materially).
- **Integration role:** Helper object for APIs needing an `IAVIFile` from already-open streams without full container parsing/writing.
- **Risks / correctness concerns:**  
  - Destructor releases contained streams but does not free `ppStreams` array before `free(This)` (leak).  
  - Constructor accepts `int nStreams` with minimal validation; negative/invalid values could lead to bad allocation math.  
  - Most mutating file operations are unsupported stubs; read-only behavior is intentional but limited.
- **Study notes:** This is primarily an adapter object; behavior quality depends on correctness of upstream stream objects it wraps.

## FILE: `sources/gaming/wine/dlls/avifil32/wavfile.c`

- **Purpose:** Implements WAV/Sun AU-backed `IAVIFile` + single audio `IAVIStream` + `IPersistFile` in one COM object, including load/save and chunk-level metadata handling.
- **Important symbols/configuration:**  
  - `IAVIFileImpl`: shared object for `IUnknown`, `IAVIFile`, `IPersistFile`, `IAVIStream`.  
  - `AVIFILE_LoadFile`: parses RIFF/WAVE (`fmt `, `data`, preserves extras).  
  - `AVIFILE_LoadSunFile`: fallback parser for `.au/.snd` with endian handling and encoding mapping.  
  - `AVIFILE_SaveFile`: rewrites RIFF structure, optional `fact`, `JUNK`, `data`, extras.  
  - Stream ops: `IAVIStream_fnRead/Write/Delete/SetFormat`.
- **Dependencies:** MMIO (`mmio*`), VFW (`IAVIFile/IAVIStream`), ACM (`acmFormatSuggest`, `acmStream*`) for non-PCM fact info, `extrachunk` helpers.
- **Integration role:** Provides audio-container support inside Wine `avifil32`, including persistence and compatibility with AVI-style stream APIs.
- **Risks / correctness concerns:**  
  - `IAVIStream_fnWrite` buffer-size alignment check appears wrong (`buffersize & ~(sampleSize-1)`), likely rejecting many valid writes.  
  - In `AVIFILE_SaveFile`, `acmFormatSuggest` success/failure handling appears inverted, so `fact` chunk generation path may be incorrect.  
  - COM aggregation note explicitly says refcount rule violation in `IUnknown_fnQueryInterface`; intentional compatibility hack but fragile.  
  - `IAVIStream_fnDelete` supports only boundary deletions; mid-stream deletion is unimplemented (`AVIERR_UNSUPPORTED`).
- **Study notes:** Track object as a combined file+stream façade: many `IAVIFile` calls mutate stream state directly. The extra-chunk preservation path (`FindChunkAndKeepExtras` / `ReadExtraChunk` / `WriteExtraChunk`) is central for non-core RIFF data retention.

