# Research: sources/gaming/wine/dlls/comctl32/tests/monthcal.c

Source group: `group-018535-ba65f9de6b02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/comctl32/tests/misc.c`
- **Purpose:** Broad compatibility/regression suite for `comctl32` behavior across v5/v6, covering exported ordinals, class registration/styles, icon-loading helpers, theming paint paths, and message semantics (`WM_THEMECHANGED`, `WM_SYSCOLORCHANGE`, `WM_STYLECHANGED`, `WM_SETFONT`, `CCM_SETVERSION`).
- **Important symbols/configuration:** `InitFunctionPtrs()` / `init_functions_v6()` resolve ordinal-only APIs; `check_class()` validates class styles and `OBJID_QUERYCLASSNAMEIDX`; `test_themed_background()` and `test_WM_THEMECHANGED()` use subclass hooks plus message sequence assertions; `test_version()` checks v6-only exports; `START_TEST(misc)` runs v5, activates manifest (`load_v6_module`), runs v6, then verifies v5 availability again.
- **Dependencies:** Win32 windowing/messages, `uxtheme` (`SetWindowTheme`, theme activity), `v6util.h` activation-context helpers, and `msg.h` sequence capture/assertion helpers.
- **Integration role:** Acts as a high-surface contract test for Wine’s `comctl32` implementation, especially differences between legacy and themed control stacks.
- **Risks:** Timing-sensitive checks (`flush_events`), environment-sensitive behavior (theme active/inactive, DPI context, system metrics), locale/OS-version variance (`broken`, `todo_wine` paths), and brittle expectations around optional message ordering.
- **Study notes:** If a failure appears, first identify whether it is v5 vs v6 path, then isolate by class/message family; message-sequence failures often come from extra/omitted paint or DefWindowProc-originated messages.

## `sources/gaming/wine/dlls/comctl32/tests/monthcal.c`
- **Purpose:** Deep behavioral tests for Month Calendar control APIs/messages: range/selection semantics, hit testing, styles, notifications, colors, geometry, Unicode mode, day state, and v6-only extensions.
- **Important symbols/configuration:** `create_monthcal_control()` sets font and resizes for deterministic geometry; `parent_wnd_proc()` validates `MCN_*` notification payloads; many `monthcal_*_seq` arrays encode expected message traces; v6-specific checks include `MCM_HITTEST` extended fields, `MCM_GET/SETCALENDARBORDER`, `MCM_SIZERECTTOMIN`, `MCM_GETCALENDARCOUNT`.
- **Dependencies:** `msg.h` sequence framework, locale APIs (`GetLocaleInfoA`) for first-day/title logic, `v6util.h` for manifest activation, and standard control messages from `commctrl.h`.
- **Integration role:** Defines correctness envelope for month calendar edge cases (invalid dates, swapped ranges, max selection, immutable style bits) and parent-notify contracts.
- **Risks:** Locale/calendar-type sensitivity (Gregorian-only assumptions), legacy-version divergences (`broken`), pixel/rect heuristics in hit tests, and assumptions about non-client/style mutability behavior.
- **Study notes:** Keep mental split between logical APIs (`MCM_*`) and UI-driven behavior (hit tests/notifications); many assertions intentionally encode historical Windows quirks rather than strict spec text.

## `sources/gaming/wine/dlls/comctl32/tests/mru.c`
- **Purpose:** Tests undocumented comctl32 MRU list APIs (mostly ordinal exports), including registry persistence, enumeration, lazy creation, and ANSI/Wide variants.
- **Important symbols/configuration:** custom `MRUINFOA/MRUINFOW`; ordinal binding in `init_functions()` (`151`, `152`, `153`, etc.); registry fixture helpers (`create_reg_entries`, `delete_reg_entries`, `check_reg_entries`); core behavior in `test_MRUListA()`.
- **Dependencies:** Windows Registry APIs, ordinal exports from `comctl32`, and string-compare callback `cmp_mru_strA`.
- **Integration role:** Guards Wine compatibility for legacy apps relying on undocumented MRU internals and exact registry shape (`MRUList` ordering + value slots).
- **Risks:** Undocumented API behavior varies by Windows version (several tolerant assertions), tests touch `HKCU\Software\Wine\Test\MRUTest` so cleanup correctness is important, and ordinal/export drift can silently skip coverage.
- **Study notes:** Failures are often either persistence-format mismatches or input-validation mismatches (`cbSize`, null key/subkey). Verify whether function was missing or behavior differed.

## `sources/gaming/wine/dlls/comctl32/tests/msg.h`
- **Purpose:** Shared message-sequence capture and assertion utility used across control tests.
- **Important symbols/configuration:** `msg_flags_t` encodes expectations (`sent`, `posted`, `defwinproc`, `optional`, `winevent_hook`, etc.); `struct message` and `struct msg_sequence`; `add_message`, `flush_sequences`, `ok_sequence_`, `dump_sequence`, and macro `ok_sequence`.
- **Dependencies:** `wine/test.h` assertion/trace APIs and optional global `hwineventhook` behavior.
- **Integration role:** Core test infrastructure for deterministic behavioral contracts around Win32 message order/metadata.
- **Risks:** Matching algorithm is strict and mostly linear; optional messages can hide/shift mismatches; globally shared hook state can affect expected optional paths.
- **Study notes:** Understanding `ok_sequence_` matching rules is essential before changing expected traces; many apparent control regressions are actually expectation-model mismatches.

## `sources/gaming/wine/dlls/comctl32/tests/pager.c`
- **Purpose:** Validates pager control behavior for child management, scrolling position updates, resize behavior, `WM_NOTIFYFORMAT`, and Unicode/ANSI notification payload conversion.
- **Important symbols/configuration:** `test_pager()` checks `PGM_SETCHILD`/`PGM_SETPOS` message choreography and child visibility semantics; `test_wm_notifyformat()` verifies pager’s parent/child notify format negotiation; `test_wm_notify()` plus helpers (`send_notify`, `test_notify_generic_text_helper`) stress conversion across many notification structs.
- **Dependencies:** `msg.h` sequence assertions, `InitCommonControlsEx(ICC_PAGESCROLLER_CLASS)`, many control notification structs (`NM*`, `TVN_*`, `LVN_*`, `TBN_*`, etc.).
- **Integration role:** Ensures pager is a correct notification bridge and preserves expected text-pointer semantics during ANSI/Wide translation.
- **Risks:** High complexity in conversion matrix can obscure root cause; pointer ownership edge cases (explicit leak note for one Windows behavior); optional message ordering around window-pos events can be flaky.
- **Study notes:** When debugging failures, first identify which notification family failed, then whether failure is send-side conversion, receive-side writeback, mask handling, or null/empty normalization.

## `sources/gaming/wine/dlls/comctl32/tests/progress.c`
- **Purpose:** Tests progress bar repaint behavior, range/position stepping logic, color setters, state transitions, and accessibility/event signaling.
- **Important symbols/configuration:** `test_redraw()` checks immediate repaint and erase semantics for `PBM_SETPOS`/`PBM_DELTAPOS`/`PBM_STEPIT`; `test_PBM_STEPIT()` validates wrap/clamp behavior across varied ranges and step signs; v6 path adds winevent hook checks in `test_bar_states()` and `test_step_messages()`.
- **Dependencies:** `v6util.h` for v6 activation, `msg.h` for message/event sequence checks, WinEvent hook API (`SetWinEventHook`) for `EVENT_OBJECT_*` verification.
- **Integration role:** Provides correctness checks for both visual update semantics and accessibility-side event contracts in progress controls.
- **Risks:** Timing/event-queue sensitivity (`flush_events`, UpdateWindow), dependence on WinEvent availability, and divergence across legacy `comctl32` versions (some tests skipped/conditional).
- **Study notes:** Separate visual-invalid-region failures from logical position/state failures; event-hook sequence mismatches may indicate accessibility signal regressions rather than paint logic issues.

