# Research: sources/gaming/wine/dlls/winedmo/unix_media_type.c

Source group: `group-019740-c38655bc2559`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/winedmo/Makefile.in`
- **Purpose:** Build definition for `winedmo` as a Wine PE/Unix split module (`winedmo.dll` + `winedmo.so`).
- **Important config:** `IMPORTS = mfuuid`; Unix side is compiled with `FFMPEG_CFLAGS` and linked with `FFMPEG_LIBS` plus `PTHREAD_LIBS`.
- **Dependencies:** FFmpeg toolchain presence at build time; Wine build system unixlib support.
- **Integration role:** Declares compilation units that map to bridge (`main.c`), demuxing (`unix_demuxer.c`), media type conversion (`unix_media_type.c`), and unix-call dispatch (`unixlib.c`).
- **Risks:** Hard dependency on FFmpeg flags/libs means feature availability is build-config dependent.

### FILE: `sources/gaming/wine/dlls/winedmo/main.c`
- **Purpose:** Windows-facing entrypoints and glue for demuxer operations; forwards heavy work to Unix side via `UNIX_CALL`.
- **Important symbols/config:** `DllMain`, stream callbacks (`seek_callback`, `read_callback`), exported `winedmo_demuxer_*` functions, `buffer_lock`/`buffer_unlock`, `get_media_type`.
- **Dependencies:** `IMediaBuffer`, optional `IMFSample` metadata APIs, Wine unixlib init (`__wine_init_unix_call`, `WINE_UNIX_CALL`), conversion APIs (`WideCharToMultiByte`, `MultiByteToWideChar`).
- **Integration role:** Owns stream-context lifecycle on Win side; marshals parameters/status between COM buffers and Unix demuxer.
- **Risks:**  
  - `winedmo_demuxer_stream_lang/name` write `buffer[len - 1]` without checking `len > 0` after `MultiByteToWideChar` failure.  
  - `buffer_lock` continues after COM failures, potentially propagating invalid sample pointers/sizes.  
  - `get_media_type` uses `HRESULT` signature but returns NTSTATUS values (type-semantics mismatch).
- **Study notes:** Trace the `STATUS_BUFFER_TOO_SMALL` flow with `media_type->format_size` and caller allocation ownership (`*format` free responsibility).

### FILE: `sources/gaming/wine/dlls/winedmo/unix_demuxer.c`
- **Purpose:** FFmpeg-backed demuxer implementation on Unix side.
- **Important symbols/config:** `struct demuxer`, `demuxer_create/destroy/read/seek`, `demuxer_filter_packet`, `demuxer_stream_*`, H.264 BSF setup (`h264_mp4toannexb`), MIME detection/mapping.
- **Dependencies:** `libavformat`, `libavcodec` bitstream filters, `media_type_from_codec_params`.
- **Integration role:** Converts custom stream callbacks into FFmpeg `AVIOContext` usage, exposes stream metadata/sample packets in Wine’s NTSTATUS contract.
- **Risks:**  
  - **Use-after-free bug pattern:** `demuxer_destroy()` and `demuxer_create()` failure path reference `demuxer->ctx->nb_streams` after freeing `demuxer->ctx`.  
  - MIME inference is heuristic (`strstr` + extension checks), may mislabel edge formats.  
  - Packet/filter state machine is complex; EOS/EAGAIN handling is fragile area.
- **Study notes:** Validate lifetime/order of freeing `ctx`, `streams`, and BSF state; this file is the highest-risk correctness hotspot.

### FILE: `sources/gaming/wine/dlls/winedmo/unix_media_type.c`
- **Purpose:** Translate FFmpeg codec parameters into Media Foundation-compatible audio/video format blobs.
- **Important symbols/config:** `media_type_from_codec_params`, audio helpers (`wave_format_*`, `heaac_wave_format_*`), video helpers (`mf_video_format_init`, `video_format_from_codec_params`), pixel/codec subtype mapping.
- **Dependencies:** FFmpeg codec/tag/pixel APIs, MF/D3D/WAVE format structs and GUIDs.
- **Integration role:** Supplies stream type data for `demuxer_stream_type` IPC path used by Windows-side callers.
- **Risks:**  
  - Format/tag mapping fallbacks may produce generic/unsupported subtype GUIDs for uncommon codecs.  
  - Channel layout behavior changes across `LIBAVUTIL_VERSION_MAJOR` branches can alter channel mask semantics.
- **Study notes:** Review unsupported pixel format/codec `FIXME` paths and downstream tolerance to `MFVideoFormat_Base`.

### FILE: `sources/gaming/wine/dlls/winedmo/unix_private.h`
- **Purpose:** Shared internal Unix-side declarations and FFmpeg-conditioned includes.
- **Important symbols/config:** Function prototypes for unix callbacks/demuxer/media-type helpers; `HAVE_FFMPEG` include gating.
- **Dependencies:** `config.h`, `unixlib.h`, Wine debug helpers, FFmpeg headers when enabled.
- **Integration role:** Contract header tying `unixlib.c`, `unix_demuxer.c`, and `unix_media_type.c` together.
- **Risks:** Minimal on its own; incorrect conditional types/prototypes here would cascade broadly.

### FILE: `sources/gaming/wine/dlls/winedmo/unixlib.c`
- **Purpose:** Unix-call entry table and callback bridge between FFmpeg IO and Windows-side stream handlers.
- **Important symbols/config:** `unix_seek_callback`, `unix_read_callback`, `process_attach`, `__wine_unix_call_funcs`, WOW64 shims.
- **Dependencies:** `KeUserDispatchCallback`, global callback addresses from `process_attach`, FFmpeg logging/demuxer enumeration.
- **Integration role:** Central RPC dispatcher for all `unix_*` opcodes; implements buffered seek/read semantics over user callbacks.
- **Risks:**  
  - Global callback pointers (`seek_callback`, `read_callback`) are process-global; correctness assumes single initialized callback set.  
  - WOW64 `wow64_demuxer_destroy` uses `struct demuxer_create_params` local type for destroy flow (works by overlap but brittle/confusing).
- **Study notes:** The buffered read/seek paging logic (`capacity` windows) is key to IO correctness and should be tested with non-linear seeks.

### FILE: `sources/gaming/wine/dlls/winedmo/unixlib.h`
- **Purpose:** Cross-boundary ABI contract for unixlib calls, shared structs, and function opcode enum.
- **Important symbols/config:** `stream_context`, `sample`, `media_type`, all `demuxer_*_params`, `enum unix_funcs`, `UNIX_CALL` macro.
- **Dependencies:** Wine NT/Win headers, `wine/unixlib.h`, `wine/winedmo.h`.
- **Integration role:** Defines exact marshaling layout for Win<->Unix calls and WOW64 compatibility expectations.
- **Risks:** ABI-sensitive structures (pointer-sized fields packed as `UINT64`) must stay stable; any layout drift breaks cross-module calls.
- **Study notes:** Verify ownership conventions not encoded in struct names (e.g., who frees `media_type.format`, returned `context` on destroy).

### FILE: `sources/gaming/wine/dlls/winedmo/winedmo.spec`
- **Purpose:** Export table for `winedmo.dll` cdecl APIs.
- **Important symbols/config:** Exports for demuxer check/create/destroy/read/seek/stream metadata/type.
- **Dependencies:** Must match function signatures/ABI in `main.c` and struct expectations in `unixlib.h`.
- **Integration role:** Public surface consumed by other Wine/Windows multimedia components.
- **Risks:** Signature drift between `.spec` and implementation would cause runtime stack/parameter corruption.

