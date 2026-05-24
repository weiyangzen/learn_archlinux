# Research: sources/gaming/wine/dlls/comctl32/tests/bmp1x1_32bpp.bmp

Source group: `group-018532-49046c370dfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/comctl32/tests/Makefile.in`
- **Purpose:** Build manifest for `comctl32` test DLL (`comctl32.dll`) in Wine’s test framework.
- **Important symbols/configuration:**  
  `TESTDLL`, `IMPORTS`, `EXTRADLLFLAGS` (`--subsystem,console:5.2`), and `SOURCES` list of per-control test units.
- **Dependencies:** Links against core Win32/UI libs (`user32`, `gdi32`, `ole32`, `uxtheme`, `oleacc`, etc.).
- **Integration role:** Central aggregator that decides which test translation units are compiled into the comctl32 test module.
- **Risks/study notes:** Import/order mismatches here can break link or runtime loading for all tests; source list is the canonical coverage map for this test suite slice.

### FILE: `sources/gaming/wine/dlls/comctl32/tests/animate.c`
- **Purpose:** Verifies Animate common control behavior (resource loading/open/play state transitions and error semantics).
- **Important symbols/configuration:**  
  `SEARCHING_AVI_INDEX` / `INVALID_AVI_INDEX`; `create_animate()`, `test_play()`, `flush_events()`, `START_TEST(animate)`.
- **Dependencies:** `commctrl.h` Animate messages (`ACM_OPENA`, `ACM_PLAY`), `Shell32.dll` resource handle, Wine test macros.
- **Integration role:** Regression coverage for Animate control API contract and edge conditions.
- **Risks/study notes:** Highly message-loop/timing dependent; tests assert exact `LastError` behavior and NULL-open semantics, so platform/version differences are sensitive.

### FILE: `sources/gaming/wine/dlls/comctl32/tests/bmp128x15.bmp`
- **Purpose:** Binary bitmap test fixture (128x15, 4bpp palette BMP).
- **Important symbols/configuration:** BMP header indicates low-bit-depth indexed image data.
- **Dependencies:** Consumed by tests that load bitmap resources/files (consumer not shown in this chunk).
- **Integration role:** Deterministic visual/image input for control rendering/image-list code paths.
- **Risks/study notes:** Binary fixture corruption silently invalidates downstream visual assertions.

### FILE: `sources/gaming/wine/dlls/comctl32/tests/bmp1x1_32bpp.bmp`
- **Purpose:** Minimal bitmap fixture (1x1, 32bpp) for edge-case image handling.
- **Important symbols/configuration:** Tiny size + true-color format makes it useful for precise pixel/size checks.
- **Dependencies:** Used by bitmap/image message-path tests (exact caller not shown here).
- **Integration role:** Exercises minimal-dimension image handling and type conversion behavior.
- **Risks/study notes:** Useful for isolating logic bugs from scaling/layout noise.

### FILE: `sources/gaming/wine/dlls/comctl32/tests/bmp80x15.bmp`
- **Purpose:** Binary bitmap fixture (80x15, 4bpp palette BMP).
- **Important symbols/configuration:** Alternate width fixture likely paired with other size cases.
- **Dependencies:** File-based bitmap consumers in this test directory (not visible in provided snippet).
- **Integration role:** Supports dimension-dependent rendering/layout validation.
- **Risks/study notes:** Size-specific regressions can hide if only one fixture size is exercised.

### FILE: `sources/gaming/wine/dlls/comctl32/tests/button.c`
- **Purpose:** Large conformance suite for Button control behavior across styles, notifications, focus/input, drawing, accessibility events, and newer BCM APIs.
- **Important symbols/configuration:**  
  Dynamic imports (`SetWindowSubclass`, `DefSubclassProc`, `ImageList_*`), message sequence tables, `test_button_messages()`, `test_note()`, `test_bm_get_set_image()`, `test_bcm_splitinfo()`, `test_bcm_get_ideal_size()`, `test_style()`, `test_visual()`.
- **Dependencies:** `windows.h`, `commctrl.h`, `uiautomationclient.h`, Wine `msg.h` sequence harness, v6 activation context utility.
- **Integration role:** High-value regression net for user-visible button semantics and Win-version compatibility (`broken`, `todo_wine`, pre-Vista guards).
- **Risks/study notes:**  
  Heavy reliance on exact message ordering and focus timing; many OS-version branches; broad surface area means failures may reflect harness timing as much as control logic.

### FILE: `sources/gaming/wine/dlls/comctl32/tests/combo.c`
- **Purpose:** Tests ComboBox and ComboBoxEx32 behavior: item CRUD, notifications, focus/edit selection, dropdown geometry, list styles, key navigation, owner-draw measurement, and callback-display info.
- **Important symbols/configuration:**  
  `createComboEx()`, `addItem()/setItem()/getItem()/delItem()`, subclassed edit proc, `ComboExTestOnNotify()`, tests for `CBEN_GETDISPINFO`, `CB_GETDROPPED*`, `CB_SETMINVISIBLE`, `WM_CTLCOLOR`, `WM_WINDOWPOSCHANGING`.
- **Dependencies:** `commctrl.h`, `msg.h`, `v6util.h`, subclass APIs loaded by ordinal.
- **Integration role:** Coverage of both legacy combo and extended combo control contracts under v5/v6 common controls.
- **Risks/study notes:**  
  Focus/keyboard/dropdown behavior is environment-sensitive; several `todo_wine` and `broken` checks mark known divergences from native Windows.

### FILE: `sources/gaming/wine/dlls/comctl32/tests/datetime.c`
- **Purpose:** Validates DateTimePicker messages and state handling: format, month-cal colors/fonts, range limits, system time validity, text APIs, style immutability, ideal size.
- **Important symbols/configuration:**  
  Extensive message expectation tables; helpers for SYSTEMTIME construction/comparison; `test_dtm_set_and_get_range()`, `test_dtm_set_and_get_system_time()`, `test_dtm_set_range_swap_min_max()`.
- **Dependencies:** `commctrl.h`, WinEvent hook capture, `msg.h` sequencing, `v6util.h`.
- **Integration role:** Ensures comctl32 DateTimePicker behavior matches Windows quirks, including undocumented min/max swap behavior.
- **Risks/study notes:**  
  Contains tests around historically inconsistent/underdocumented behavior; multiple `todo_wine` and optional event assertions indicate unstable cross-version expectations.

### FILE: `sources/gaming/wine/dlls/comctl32/tests/dpa.c`
- **Purpose:** Unit tests for Dynamic Pointer Array (DPA) APIs: create/grow/insert/search/sort/clone/delete/merge/enum/callback plus stream serialization.
- **Important symbols/configuration:**  
  Function pointers loaded by ordinal; comparator and merge callbacks (`CB_CmpLT/GT`, `CB_Merge*`); `CheckDPA()` nibble-encoding validator; COM stream tests (`DPA_SaveStream` / `DPA_LoadStream`).
- **Dependencies:** `commctrl.h` DPA ordinals, `objidl.h` COM `IStorage/IStream`, `v6util.h`.
- **Integration role:** Core non-UI data-structure correctness coverage for comctl32 internals and persisted-state interop.
- **Risks/study notes:**  
  Ordinal-based loading is version-sensitive; expected behavior varies across old comctl32 versions (`broken` paths); COM stream tests depend on precise stream-position semantics.

