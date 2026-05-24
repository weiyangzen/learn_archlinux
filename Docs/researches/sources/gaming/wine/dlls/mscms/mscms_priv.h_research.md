# Research: sources/gaming/wine/dlls/mscms/mscms_priv.h

Source group: `group-019056-70484e2776d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mscms/Makefile.in`
- **Purpose:** Build definition for Wine’s `mscms.dll` (Color Management System shim).
- **Important symbols/configuration:** `MODULE=mscms.dll`, `IMPORTLIB=mscms`, `IMPORTS=$(LCMS2_PE_LIBS) shlwapi advapi32`, `EXTRAINCL=$(LCMS2_PE_CFLAGS)`, source list includes profile/transform/ICC parsing plus stubs and resources.
- **Dependencies:** LittleCMS2 (via PE import/cflags), Win32 helper libs (`shlwapi`, `advapi32`).
- **Integration role:** Wires the full DLL from core logic (`profile.c`, `transform.c`, `icc.c`) and fallback behavior (`stub.c`) with packaged ICC resource.
- **Risks/study notes:** Build/runtime behavior depends heavily on LCMS2 ABI and flags supplied by Wine’s build system.

### `sources/gaming/wine/dlls/mscms/handle.c`
- **Purpose:** Internal handle manager for profile/transform objects with refcounting.
- **Important symbols/configuration:** `struct object **handle_table`, `next_handle`, `max_handles`, `mscms_handle_cs`; APIs `alloc_handle`, `free_handle`, `grab_object`, `release_object`.
- **Dependencies:** Win32 sync/interlocked APIs (`CRITICAL_SECTION`, `InterlockedIncrement/Decrement`), object layout from `mscms_priv.h`.
- **Integration role:** Central lifetime/ownership layer used by profile and transform APIs.
- **Risks:** 1-based pseudo-handles are predictable; no generation counter (stale-handle reuse possible after close/reopen cycles). Split locking in `free_handle` is subtle and worth concurrency review.
- **Study notes:** Table doubles size dynamically; object finalizer callback (`obj->close`) is invoked exactly at refcount zero.

### `sources/gaming/wine/dlls/mscms/icc.c`
- **Purpose:** ICC profile binary parsing/edit helpers (header, tag table, tag payload).
- **Important symbols/configuration:** `adjust_endianness32`, `first_tag`, `get_tag_count`, `get_tag_entry`, `get_adjusted_tag`, `get_tag_data`, `set_tag_data`, `get_profile_header`, `set_profile_header`.
- **Dependencies:** ICC/Win types (`PROFILEHEADER`, `TAGTYPE`) and profile buffer from `struct profile`.
- **Integration role:** Backend for public APIs like `GetColorProfileHeader`, `GetColorProfileElement`, `SetColorProfileElement`.
- **Risks:** Relies on caller-side validation/locking; many failures return `FALSE` without richer diagnostics. Bounds checks are present but only for table/tag ranges, not semantic ICC correctness.
- **Study notes:** Endianness conversion is explicit because ICC data is big-endian; linked-tag detection is by equal `(offset,size)` with different signatures.

### `sources/gaming/wine/dlls/mscms/mscms.spec`
- **Purpose:** Export table/ABI contract for `mscms.dll`.
- **Important symbols/configuration:** Mix of implemented `stdcall` exports and many `@ stub` placeholders; includes WCS-family exports and `-private DllCanUnloadNow`.
- **Dependencies:** Wine loader/spec tooling and matching C symbol implementations.
- **Integration role:** Defines what Windows apps can import from this DLL in Wine.
- **Risks:** Large stub surface means API presence without full behavior; app compatibility can vary by call path.
- **Study notes:** Good map for implementation coverage gaps (cross-check against `stub.c` and FIXME paths in other files).

### `sources/gaming/wine/dlls/mscms/mscms_main.c`
- **Purpose:** DLL entry and LCMS2 logging hookup.
- **Important symbols/configuration:** `DllMain`, `lcms_error_handler`, `DisableThreadLibraryCalls`, `cmsSetLogErrorHandler`.
- **Dependencies:** LCMS2 context/error callback API, Wine debug channel.
- **Integration role:** Initializes process-level behavior for all color-management calls.
- **Risks:** Global error handler is process-wide for this module path; callback currently only traces.
- **Study notes:** No heavy init/teardown logic beyond error handler registration.

### `sources/gaming/wine/dlls/mscms/mscms_priv.h`
- **Purpose:** Internal shared types/prototypes for the module.
- **Important symbols/configuration:** `enum object_type`, `struct object` refcount/finalizer, `struct profile` (file/access/raw data/cms handle), `struct transform`, `struct tag_entry`, helper prototypes.
- **Dependencies:** `lcms2.h`, Win ICM types.
- **Integration role:** Contract binding handle manager, ICC helpers, profile APIs, and transform APIs.
- **Risks:** Thread-safety discipline is external; mutable raw profile buffer is shared through object handles.
- **Study notes:** Clear separation between generic object lifetime and concrete profile/transform resources.

### `sources/gaming/wine/dlls/mscms/profile.c`
- **Purpose:** Main implementation of profile-management APIs (open/close/read/write/install/enumerate/associate).
- **Important symbols/configuration:** A/W wrappers, `GetColorDirectory*`, `OpenColorProfile*`, `CloseColorProfile`, tag/header APIs, `EnumColorProfiles*`, install/uninstall, partial WCS entry points.
- **Dependencies:** Win32 file/registry/path APIs (`CreateFileW`, `RegCreateKeyExW`, `PathIsRelativeW`, etc.), LCMS2 `cmsOpenProfileFromMem`.
- **Integration role:** Core user-facing MSCMS behavior and bridge from handles to ICC binary operations.
- **Risks:**  
  - Remote `machine` arguments are mostly unsupported (`ERROR_NOT_SUPPORTED` paths).  
  - Registry association writes under HKLM ICM keys and ignores real per-device linkage detail (dummy value).  
  - Some filter fields in profile matching are only `FIXME`-logged, so enumeration criteria are partial.  
  - WCS APIs are largely unimplemented or pass-through.
- **Study notes:** File-backed profiles are copied to memory and optionally flushed on close for read/write mode; relative file names are resolved against color directory.

### `sources/gaming/wine/dlls/mscms/rsrc.rc`
- **Purpose:** Resource script embedding default ICC data.
- **Important symbols/configuration:** `1 WINE_DATA_FILE srgb2014.icc`; `@makedep` tracks the ICC file.
- **Dependencies:** Wine resource build pipeline.
- **Integration role:** Ships an ICC asset with the DLL package.
- **Risks/study notes:** Resource presence does not by itself guarantee all APIs reference this embedded asset directly.

### `sources/gaming/wine/dlls/mscms/srgb2014.icc`
- **Purpose:** Binary ICC profile payload (sRGB profile data).
- **Important symbols/configuration:** Raw ICC header/tag table; visible strings indicate `sRGB2014` / IEC 61966-2-1 context and ICC copyright text.
- **Dependencies:** Consumed as ICC data by profile/LCMS paths.
- **Integration role:** Packaged color profile asset for standard sRGB workflows/resources.
- **Risks:** Binary blob integrity is critical; corruption would surface as profile-open/parse failures.
- **Study notes:** Not source code; analysis should focus on metadata/tags and where it is referenced (`rsrc.rc`, profile lookup behavior).

### `sources/gaming/wine/dlls/mscms/stub.c`
- **Purpose:** Placeholder implementations for unsupported MSCMS/WCS functions.
- **Important symbols/configuration:** Many `FIXME`-logging APIs returning default `FALSE`/`TRUE`/`0` values (e.g., `CheckColors`, `CreateDeviceLinkProfile`, CMM register/select helpers).
- **Dependencies:** Wine debug logging, ICM types.
- **Integration role:** Keeps export surface callable while marking unimplemented behavior.
- **Risks:** Return-value choices may cause apps to assume success where behavior is missing (`RegisterCMM*`, `SelectCMM`, etc.).
- **Study notes:** High-value compatibility targets are visible here by frequency/importance of stubs.

### `sources/gaming/wine/dlls/mscms/transform.c`
- **Purpose:** Color transform creation/deletion and per-pixel/per-color translation using LCMS2.
- **Important symbols/configuration:** `from_bmformat`, `from_type`, `CreateColorTransform*`, `CreateMultiProfileTransform`, `TranslateBitmapBits`, `TranslateColors`, `DeleteColorTransform`.
- **Dependencies:** LCMS2 transform APIs (`cmsCreateProofingTransform`, `cmsCreateMultiprofileTransform`, `cmsDoTransform`), object handle manager.
- **Integration role:** Execution path for actual color conversion after profiles are opened.
- **Risks:**  
  - `CreateColorTransformW` currently hardcodes input profile to sRGB (`FIXME` noted), ignoring full `LOGCOLORSPACE` semantics.  
  - `CreateMultiProfileTransform` only supports up to 2 profiles and still dereferences `profiles[1]` logic path, so edge-case handling deserves review.  
  - `TranslateBitmapBits` ignores stride/callback arguments and assumes contiguous `width*height` transform count.
- **Study notes:** Format mapping between Win32 BM/COLOR types and LCMS pixel formats is central for correctness and likely source of subtle channel-order bugs.

