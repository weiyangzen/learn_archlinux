# Research: sources/gaming/wine/dlls/win32u/freetype.c

Source group: `group-019634-b8f5fe1c5f71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/win32u/freetype.c`

- **Purpose:** Win32u font backend for Wine using FreeType; handles font discovery/loading, naming/localization, metrics, glyph rasterization (mono/gray/subpixel), outline conversion, kerning, and font table access.
- **Important symbols/configuration:**  
  - Dynamic FreeType dispatch via `pFT_*` function pointers loaded by `dlopen/dlsym` in `init_freetype()`.  
  - Optional Fontconfig path (`SONAME_LIBFONTCONFIG`) and platform-specific loaders (`__APPLE__`, `__ANDROID__`).  
  - Version gates: `FT_SimpleVersion`, `is_subpixel_rendering_enabled()`, pre-2.8.1 interpreter tweak.  
  - Core integration struct: `font_backend_funcs font_funcs` exported via `init_freetype_lib()`.  
  - Per-font state: `struct font_private_data` (`FT_Face`, mapped file), `struct unix_face` for metadata extraction.
- **Dependencies:** FreeType API, Wine nt/gdi internals (`ntgdi_private.h`), charset/codepage helpers (`get_cptable`, `win32u_mbtowc`), OpenType parsing helpers (`opentype_*`), optional Fontconfig/CoreText.
- **Integration role:** Implements the concrete backend used by higher-level GDI/font code for loading faces, choosing charmaps, computing text metrics (`OUTLINETEXTMETRICW`/`TEXTMETRICW`), and serving glyph bitmaps/outlines to rendering callers.
- **Risks/edge cases:**  
  - Heavy compatibility branching (SFNT vs bitmap FNT, TTC offsets, symbol cmap quirks, GASP/VDMX interpretation).  
  - Many manual buffer/offset paths (font tables, outline packing, kerning parsing) are sensitive to malformed fonts.  
  - Mixed fallback paths (OpenType parser first, then FreeType) can diverge in naming/metrics behavior.  
  - Global static caches/flags (`default_aa_flags`, cached patterns, mapping list) require lifecycle/thread-safety scrutiny.
- **Study notes:**  
  - Start with `init_freetype_lib()` → `font_funcs` map to understand call surface.  
  - Trace hot path: `freetype_load_font()` → `freetype_get_glyph_outline()` → bitmap/outline helpers.  
  - For metrics bugs, inspect `calc_ppem_for_height()`, `load_VDMX()`, and `freetype_set_outline_text_metrics()`.  
  - For fallback/font selection issues, inspect `fontconfig_add_font()` and `get_face_name()` language scoring.

## FILE: `sources/gaming/wine/dlls/win32u/gdiobj.c`

- **Purpose:** Core GDI object handle-table management in win32u: allocation/free, refcounting, deletion semantics, stock object initialization, and object-type dispatch helpers.
- **Important symbols/configuration:**  
  - Shared table globals: `gdi_shared`, `next_free`, `next_unused`; handle encoding via `entry_to_handle()` and `handle_entry()`.  
  - Global recursive lock: `gdi_lock` guards handle-table and object header mutations.  
  - Stock object setup in `init_stock_objects()` with strict slot ordering required by `GetStockObject()`.  
  - Deferred delete mechanism: `selcount` + `deleted` handled in `GDI_dec_ref_count()` / `NtGdiDeleteObjectApp()`.
- **Dependencies:** Wine NT/GDI internals (`ntgdi_private.h`), NT memory APIs (`NtAllocateVirtualMemory`), DC subsystem (`get_dc_ptr/release_dc_ptr`), font init path (`font_init()`), palette/brush/pen/font creators.
- **Integration role:** Provides shared object lifetime and identity layer used by all GDI object types (pens, brushes, fonts, bitmaps, DC-selected objects, client objects).
- **Risks/edge cases:**  
  - Handle validity depends on generation/type checks; stale handles can still be noisy if misuse bypasses lock discipline.  
  - Deletion semantics are two-phase when selected into DCs; callers must pair `GDI_GetObjPtr`/`GDI_ReleaseObj` correctly.  
  - Stock-object slot assumptions are brittle if init order changes.  
  - `NtGdiFlush` and color-adjustment APIs are stubs, so behavior gaps remain.
- **Study notes:**  
  - Read lifecycle in order: `alloc_gdi_handle()` → use/refcount APIs → `NtGdiDeleteObjectApp()` → `free_gdi_handle()`.  
  - Validate lock boundaries around any future changes; this file is concurrency-critical.  
  - Cross-check stock font DPI remapping logic in `GetStockObject()` and `init_stock_objects()`.

## FILE: `sources/gaming/wine/dlls/win32u/hook.c`

- **Purpose:** Win32 hook management and dispatch (thread/global hooks and WinEvent hooks), including server coordination and user-mode callback execution.
- **Important symbols/configuration:**  
  - Hook ID naming table `hook_names[]` and fast presence test `is_hooked()`.  
  - Install/remove APIs: `NtUserSetWindowsHookEx`, `NtUserUnhookWindowsHookEx`, `NtUserSetWinEventHook`, `NtUserUnhookWinEvent`.  
  - Dispatch core: `call_hook()` handles cross-thread low-level hooks (message timeout) and in-thread callback path (`KeUserModeCallback`).  
  - Chain control via server requests: `start_hook_chain`, `get_hook_info`, `finish_hook_chain`.
- **Dependencies:** Wine server protocol (`wine/server.h` requests), user-thread state (`get_user_thread_info()`), internal message marshalling (`pack_user_message`, `user_message_size`), callback bridge (`KeUserModeCallback`).
- **Integration role:** Central bridge between win32u event generation and app hook procedures; enforces Windows-like policy constraints (global-only hooks, module requirements, recursion limits).
- **Risks/edge cases:**  
  - Complex lparam/message marshalling for `WH_CBT`, `WH_CALLWNDPROC`, `WH_CALLWNDPROCRET` can break ABI compatibility if struct assumptions drift.  
  - Recursion guard (`hook_call_depth >= 25`) may differ from specific Windows versions.  
  - Low-level hook timeout is hardcoded (`2000ms` placeholder), not registry-driven yet.
- **Study notes:**  
  - Follow one full path: `call_message_hooks()` → server `start_hook_chain` → `call_hook()` → `NtUserCallNextHookEx()`.  
  - Investigate hook behavior differences by focusing on `tid/proc` split in `call_hook()`.  
  - WinEvent flow is separate and iterative; review `NtUserNotifyWinEvent()` loop carefully.

## FILE: `sources/gaming/wine/dlls/win32u/imm.c`

- **Purpose:** IME/input-context object management and IME update plumbing in win32u, including per-thread default IME window tracking and composition/result string packaging.
- **Important symbols/configuration:**  
  - IMC handle object: `struct imc { thread_id, client_ptr }` with create/destroy/query/update NtUser APIs.  
  - Per-thread IMM state: `struct imm_thread_data` in global `thread_data_list`, guarded by `imm_mutex`.  
  - IME update queue: `struct ime_update`, global `ime_updates`; produced by `post_ime_update()` and consumed by `ime_to_tascii_ex()`.  
  - Global disable switches: process-wide `disable_ime` and per-thread `disable_ime`.
- **Dependencies:** User handle/window subsystems (`alloc_user_handle`, `get_win_ptr`, `win_set_flags`), driver callbacks (`user_driver->pImeToAsciiEx`, `pNotifyIMEStatus`), NtUser callbacks (`NtUserImmProcessKey`, `NtUserImmTranslateMessage`).
- **Integration role:** Connects low-level IME driver output to IMM-compatible composition structures (`COMPOSITIONSTRING`) and default IME window lifecycle expected by window threads.
- **Risks/edge cases:**  
  - Global list + mutex + per-thread pointers require strict cleanup (`cleanup_imm_thread`) to avoid leaks/stale entries.  
  - Composition buffer sizing/offset building is manual; malformed lengths or cursor ranges can corrupt semantics if unchecked elsewhere.  
  - `NtUserDisableThreadIme(-1)` sends async destroy notifications across threads; ordering/races can be subtle.
- **Study notes:**  
  - Core dataflow: IME driver call (`WINE_IME_TO_ASCII_EX`) → queued `ime_update` → `ime_to_tascii_ex()` marshals `COMPOSITIONSTRING`.  
  - For IME window issues, inspect `register_imm_window()` / `unregister_imm_window()` and default window ownership logic.  
  - For context binding bugs, trace `NtUserAssociateInputContext()` constraints (thread ownership + focus behavior).

