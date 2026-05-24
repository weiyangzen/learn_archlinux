# Research: sources/gaming/wine/dlls/win32u/mapping.c

Source group: `group-019635-fbc5a0ab0993`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/win32u/input.c`

- **Purpose**: Core Win32u input layer for Wine: keyboard mapping/translation, mouse injection/positioning, queue/key state queries, focus/active/capture transitions, caret lifecycle, cursor clipping, and mouse tracking (`TrackMouseEvent` behavior).
- **Important symbols/config**:  
  `kbdus_tables` fallback keyboard layout tables; `kbd_tables_*` helpers (`vsc<->vk`, `vk<->char`, modifier mapping); globals `grab_pointer`, `grab_fullscreen`, `clipping_cursor`, `enable_mouse_in_pointer`; many `NtUser*` entrypoints (`NtUserSendInput`, `NtUserMapVirtualKeyEx`, `NtUserToUnicodeEx`, `NtUserSetFocus`, `NtUserClipCursor`, caret APIs).
- **Dependencies**:  
  Heavy use of Wine server RPC (`SERVER_START_REQ`), shared-memory snapshots (`get_shared_input/get_shared_desktop/get_shared_queue`), and driver callbacks (`user_driver->p*`) for platform/backend behavior. Also registry reads for keyboard layout and caret blink rate.
- **Integration role**:  
  This is the high-level policy/orchestration layer between app-facing `NtUser*` APIs, Wine server state, and backend driver implementations. It also contains fallback logic when backend keyboard APIs cannot resolve mappings.
- **Risks / edge cases**:  
  Multiple stubs (`NtUserEnableMouseInPointerForThread`, `NtUserGetPointerInfoList`, touchpad/touch injection paths) return unimplemented behavior; keyboard fallback to US tables may mismatch locale-specific expectations; focus/active/capture flows are message- and hook-heavy (reentrancy-sensitive); cursor clipping has global/thread counters and timing gates that can be fragile around fullscreen transitions.
- **Study notes**:  
  Follow these clusters first: keyboard conversion pipeline (`NtUserMapVirtualKeyEx`/`NtUserToUnicodeEx`), activation/focus path (`set_foreground_window` -> `set_active_window` -> `set_focus_window`), and clipping pipeline (`NtUserClipCursor` + `process_wine_clipcursor` + `clip_fullscreen_window`).

---

### `sources/gaming/wine/dlls/win32u/main.c`

- **Purpose**: Win32u syscall thunk layer. Exposes `NtGdi*`/`NtUser*` exports that dispatch into Wine syscall machinery.
- **Important symbols/config**:  
  `__wine_syscall_dispatcher`; macro-driven syscall generation via `ALL_SYSCALLS`/`ALL_SYSCALL_STUBS`; architecture split (`__arm64ec__` uses explicit C stubs with `__ASM_SYSCALL_FUNC`, others use macro-emitted asm wrappers).
- **Dependencies**:  
  `win32syscalls.h` syscall ID table, `wine/asm.h` syscall glue, `wine/unixlib.h` initialization, `ntdll` export lookup in `DllMain` (`__wine_syscall_dispatcher`), plus `__wine_init_unix_call()`.
- **Integration role**:  
  Canonical entry bridge between user-mode callers and Wine’s internal syscall dispatcher; all higher-level modules (including `input.c`/`mapping.c`) rely on these exports being ABI-correct.
- **Risks / edge cases**:  
  Signature/ID drift risk if syscall list/macros and implementation diverge; arch-specific calling convention issues (especially arm64ec hybrid stubs) can cause hard-to-debug crashes; minimal runtime checks in `DllMain` around dispatcher retrieval.
- **Study notes**:  
  Treat as generated/registry file: validate via macro sources (`ALL_SYSCALLS`) and ABI consistency, not by per-function manual logic review.

---

### `sources/gaming/wine/dlls/win32u/mapping.c`

- **Purpose**: GDI coordinate mapping and world/window/viewport transform logic for DCs (map modes, LP<->DP conversion, transform composition).
- **Important symbols/config**:  
  `set_map_mode`, `MAPPING_FixIsotropic`, `NtGdiTransformPoints`, `NtGdiScaleViewportExtEx`, `NtGdiScaleWindowExtEx`, `NtGdiModifyWorldTransform`, `NtGdiSetVirtualResolution`, `combine_transform`, plus local `muldiv()` overflow/rounding helper.
- **Dependencies**:  
  `DC` internals from `ntgdi_private.h` (`dc->attr`, transform matrices), `get_dc_ptr/release_dc_ptr`, `DC_UpdateXforms`, and `NtGdiGetDeviceCaps` for physical/virtual sizing defaults.
- **Integration role**:  
  Central math layer used by drawing operations to interpret logical coordinates under different mapping modes and graphics modes; affects rendering scale, direction, and precision across GDI calls.
- **Risks / edge cases**:  
  Integer scaling and `muldiv` overflow paths can return `-1`; isotropic fix enforces non-zero extents and may subtly alter requested ratios; `MWT_SET` only accepted in `GM_ADVANCED` and non-singular transforms; precision/rounding drift from repeated float/int conversions.
- **Study notes**:  
  For debugging rendering mismatches, inspect map mode + extents + `DC_UpdateXforms` sequence first, then verify `NtGdiTransformPoints` mode (`NtGdiLPtoDP` vs `NtGdiDPtoLP`) and `GM_ADVANCED` state for world transforms.

