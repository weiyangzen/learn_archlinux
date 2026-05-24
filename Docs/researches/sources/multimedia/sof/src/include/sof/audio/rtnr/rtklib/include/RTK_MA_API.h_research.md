# Research: sources/multimedia/sof/src/include/sof/audio/rtnr/rtklib/include/RTK_MA_API.h

Source group: `group-025889-b20aec55d05f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/sof/src/include/sof/audio/rtnr/rtklib/include/README.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/include/sof/audio/rtnr/rtklib/include/README.txt)
- **Purpose:** Placeholder instruction indicating `RTK_MA_API.h` is expected in this directory.
- **Important symbols/configuration:** None; only a placement note.
- **Dependencies:** Implicitly tied to build/include path expectations for RTK RTNR integration.
- **Integration role:** Documents repository layout contract for the Realtek MA API header.
- **Risks:** Easy to ignore; if header is missing/misplaced, include-path or build failures can occur without further guidance here.
- **Study notes:** Confirm whether build scripts still rely on this manual placement hint or now vendor the header directly.

### [sources/multimedia/sof/src/include/sof/audio/rtnr/rtklib/include/RTK_MA_API.h](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/include/sof/audio/rtnr/rtklib/include/RTK_MA_API.h)
- **Purpose:** Public C API surface for Realtek MA/RTNR processing integration in SOF.
- **Important symbols/configuration:**
  - Include guard: `_RTK_MA_API_H_`
  - C/C++ boundary: `extern "C"`
  - Core processing entrypoints:
    - `RTKMA_API_S16_Default`, `RTKMA_API_S24_Default`, `RTKMA_API_S32_Default` (format-specific stream processing)
    - `RTKMA_API_Process` (generic process control by `has_ref`, `SampleRate`, `MicCh`)
  - Lifecycle/config:
    - `RTKMA_API_Context_Create`, `RTKMA_API_Context_Free`, `RTKMA_API_Prepare`
    - `RTKMA_API_Set_Default_Parameter`, `RTKMA_API_Bypass`, `RTKMA_API_First_Copy`
  - Param/model/preset I/O:
    - `RTKMA_API_Parameter_Size`, `RTKMA_API_Set`, `RTKMA_API_Get`
    - `RTKMA_API_Set_Preset_Data`, `RTKMA_API_Set_Model_Data` (chunked payload via `msg_index/num_elms/elems_remaining`)
- **Dependencies:**
  - Direct include: `<sof/audio/rtnr/rtnr.h>`
  - Uses `struct audio_stream_rtnr` and C99 `_Bool`
- **Integration role:** Adapter boundary between SOF RTNR pipeline buffers and vendor Realtek processing context (`void *Context`), including runtime audio processing plus dynamic parameter/model upload.
- **Risks:**
  - Opaque `void *Context` and raw pointers (`sources`, `sink`) reduce type safety.
  - `int`-typed sizes/counts may allow invalid/negative values unless validated by implementation.
  - Thread-safety/reentrancy not declared.
  - `IDs` namespace and parameter buffer layouts are external/opaque; mismatch risk is high.
  - Reference-path controls (`ref_active`, `ref_idx`, `ref_shift`, `ref_32bits`) are error-prone if channel mapping is wrong.
- **Study notes:**
  - Locate implementation to confirm call ordering requirements (create/prepare/process/free).
  - Find definition of parameter `IDs` and expected structs for `Set/Get`.
  - Verify how model/preset chunk sequencing is validated and how partial transfers recover.


