# Research: sources/desktop/kwin/autotests/test_window_paint_data.cpp

Source group: `group-010884-54373ef26bb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/autotests/test_regionf.cpp`

- **Purpose**: Exhaustive property-style tests for `KWin::RegionF` and `RectF` behavior (set ops, geometry queries, conversions, transforms, rounding, growth).
- **Important symbols/config**
  - `enumerateRegions()`, `bitsToRegion()`: generate all region combinations on a grid from bitmasks.
  - `enumerateRects()`: maps bit patterns to axis-aligned rectangles using a summed-area-table variant.
  - `coalesce()`: merges vertically adjacent scanline rectangles to keep sorted canonical rect lists.
  - `KWIN_TEST_REGION_GRID_SIZE` env var controls combinatorial test grid (`default 3x3`).
- **Dependencies**
  - Qt Test (`QTest`, `QFETCH`, `QSignalSpy` style APIs), Qt containers/math types.
  - KWin core geometry types from `core/region.h` (`RegionF`, `Region`, `RectF`, `Rect`).
- **Integration role**: Acts as a semantic contract for `RegionF` API correctness and canonicalization assumptions used across compositor/geometry paths.
- **Risks**
  - `2^(w*h)` growth can explode runtime/memory if grid size is increased.
  - Uses `int` bitmask + `std::pow` conversions; guarded by `<= bitCount<int>()`, but still sensitive near limits.
  - Floating-point equality assumptions depend on exact construction paths.
- **Study notes**
  - Bitwise-to-region mapping is central: `OR/XOR/AND` on masks expected to mirror region ops.
  - Edge semantics are explicitly tested (`top/left inclusive`, `bottom/right exclusive`) via `containsPoint`.
  - `fromSortedRects`, `fromUnsortedRects`, `fromRectsSortedByY` tests reveal expected rect ordering/canonical input behavior.

## `sources/desktop/kwin/autotests/test_utils.cpp`

- **Purpose**: Verifies `KWin::RamFile` validity, readback, and sealing semantics.
- **Important symbols/config**
  - `RamFile("test", data, size, Flag::SealWrite)`.
  - `HAVE_MEMFD` compile-time gate for sealing test path.
- **Dependencies**
  - POSIX syscalls: `read`, `write`, `mmap`.
  - `utils/ramfile.h`, Qt Test.
- **Integration role**: Guards low-level shared-memory/file-descriptor behavior used by components needing anonymous in-memory files.
- **Risks**
  - Platform variance: sealing behavior only asserted when `memfd` exists.
  - `qstrcmp` against buffer containing embedded NUL in source payload means comparison only checks prefix up to first NUL.
- **Study notes**
  - `MAP_SHARED|PROT_WRITE` on sealed fd is expected to fail; `MAP_PRIVATE` remains allowed.
  - Good candidate for strengthening binary-content equality checks if needed.

## `sources/desktop/kwin/autotests/test_virtual_desktops.cpp`

- **Purpose**: Behavioral tests for `VirtualDesktopManager` and `VirtualDesktopGrid` (count limits, wrapping, layout/grid mapping, names, config load/save).
- **Important symbols/config**
  - Lifecycle: `VirtualDesktopManager::create()` / `delete VirtualDesktopManager::self()`.
  - Signals: `countChanged`, `desktopRemoved`, `navigationWrappingAroundChanged`, `layoutChanged`.
  - Config keys/group: `"Desktops"` / `"Number"` via `KSharedConfig`.
  - Local stub implementations of `InputRedirection` shortcut registration methods to satisfy linkage in test context.
- **Dependencies**
  - `virtualdesktops.h`, `input.h`, KDE config (`KConfigGroup`, `KSharedConfig`), Qt Test.
- **Integration role**: Encodes desktop topology rules and persistence expectations consumed by workspace/navigation logic.
- **Risks**
  - Tests assert exact signal emission counts/order; refactors may break tests without behavioral regressions.
  - Layout expectations are policy-coupled (e.g., width/height outcomes for counts 1..20).
- **Study notes**
  - `updateLayout()` is expected to emit `layoutChanged` even on repeated call with same resulting size (as asserted).
  - `rows` clamping behavior depends on current desktop count.

## `sources/desktop/kwin/autotests/test_window_paint_data.cpp`

- **Purpose**: Verifies `WindowPaintData` defaults, copy semantics, scaling/translation operators, and multiplicative color/opacity channels.
- **Important symbols/config**
  - Operators: `*= double/QVector2D/QVector3D`, `+= QPoint/QPointF/QVector2D/QVector3D`.
  - Mutators/accessors for scale, translation, rotation, opacity, brightness, saturation.
- **Dependencies**
  - `effect/effecthandler.h` (for `WindowPaintData`), Qt math/graphics types, Qt Test.
- **Integration role**: Protects rendering-effect parameter composition semantics used by effect pipeline.
- **Risks**
  - No boundary tests (negative scale, very large values, NaN/Inf).
  - Multiplication semantics assume no clamping in tested path.
- **Study notes**
  - Tests ensure channel isolation: e.g., modifying brightness must not affect opacity/saturation.
  - Copy constructor is treated as deep state copy of all transform/appearance fields.

## `sources/desktop/kwin/autotests/test_xcb_size_hints.cpp`

- **Purpose**: Validates translation between ICCCM `WM_NORMAL_HINTS` (`xcb_size_hints_t`) and KWin `Xcb::GeometryHints`.
- **Important symbols/config**
  - X11 setup in `initTestCase`: app properties `x11RootWindow`, `x11Connection`.
  - Data-driven matrix in `testSizeHints_data()` covers each hints bit and combined case.
  - `geometryHintsBeforeInit/BeforeRead` enforce safe defaults before initialization/read.
- **Dependencies**
  - XCB + xcb-icccm, Qt X11 internals (`qtx11extras_p.h`), `utils/xcbutils.h`, Qt Test.
- **Integration role**: Ensures window geometry constraint parsing is correct for X11 clients.
- **Risks**
  - X11-only assumptions; requires xcb platform.
  - Tight coupling to exact default fallback values (`INT_MAX`, increments `(1,1)`, gravity NW).
- **Study notes**
  - Explicitly checks raw internal `m_sizeHints` fields plus high-level accessors.
  - Includes copy test of `GeometryHints::NormalHints` payload to validate struct integrity.

## `sources/desktop/kwin/autotests/test_xcb_window.cpp`

- **Purpose**: Tests RAII and behavior of `Xcb::Window` wrapper (creation, mapping, geometry mutation, destruction ownership semantics).
- **Important symbols/config**
  - `create(...)`, `reset()`, conversion to `xcb_window_t`.
  - Constructors with class (`XCB_WINDOW_CLASS_INPUT_ONLY`) and attribute masks.
  - Error-path validation using `xcb_get_window_attributes_reply` after destruction.
- **Dependencies**
  - `utils/xcbutils.h`, test helpers from `testutils.h`, Qt/X11 context via `QX11Info`, raw xcb APIs.
- **Integration role**: Verifies safety of core X window wrapper used throughout X11 backend/utilities.
- **Risks**
  - Relies on X server error code `3` (`BadWindow`) specifics.
  - Behavior differs for managed vs unmanaged handles (`reset(createWindow(), false)`).
- **Study notes**
  - Confirms wrapper ignores operations on invalid windows (`map/unmap/setGeometry`) rather than crashing.
  - Destructor ownership behavior is explicitly tested.

## `sources/desktop/kwin/autotests/test_xcb_wrapper.cpp`

- **Purpose**: Broad tests for xcb helper wrappers: lazy reply objects, copy/assignment semantics, tree/focus/property/atom/motif hint handling.
- **Important symbols/config**
  - `Xcb::WindowGeometry` retrieval lifecycle (`isRetrieved`, `data`, bool conversion).
  - `Xcb::Tree`, `Xcb::CurrentInput`, `Xcb::TransientFor`, `Xcb::Property`, `Xcb::Atom`, `Xcb::MotifHints`.
  - Motif matrix (`flags/functions/decorations`) with expected capability booleans.
- **Dependencies**
  - `utils/xcbutils.h`, `netwm.h`, XCB, Qt/X11 internals, Qt Test.
- **Integration role**: Regression net for xcb abstraction layer used by window-management policy code.
- **Risks**
  - Some tests intentionally validate move-like “consume-on-copy” behavior for reply wrappers; non-obvious semantics can surprise maintainers.
  - Property format/type checks rely on runtime paths where stronger compile-time typing is noted as desirable in comments.
- **Study notes**
  - Good map of default behavior when properties are absent/empty/malformed.
  - `testCurrentInput` depends on real focus change timing and flush behavior.

## `sources/desktop/kwin/autotests/test_xkb.cpp`

- **Purpose**: Data-driven mapping verification between XKB keysyms and Qt key representations.
- **Important symbols/config**
  - `TransKey` table `g_rgQtToSymX[]` is the core corpus (function keys, XF86 media/system keys, Latin-1, keypad, etc.).
  - Tests both directions: `Xkb::toQtKey()` and `Xkb::keysymsFromQtKey()`.
  - Known expected gaps marked via `QEXPECT_FAIL` for Super/Hyper to Meta reverse mapping.
- **Dependencies**
  - `xkb.h`, `xkbcommon-keysyms.h`, Qt Test.
- **Integration role**: Guards keyboard translation correctness for shortcut/event handling.
- **Risks**
  - Large static mapping can drift from upstream key definitions or include duplicates/typos (e.g., repeated entries like `XF86Calculater`).
  - Reverse mapping is non-bijective; tests only assert containment, not uniqueness.
- **Study notes**
  - Row names use hex keysym IDs, useful for debugging failures.
  - This file effectively documents supported key translation surface.

## `sources/desktop/kwin/autotests/testutils.h`

- **Purpose**: Shared X11 test helpers for autotests.
- **Important symbols/config**
  - `forceXcb()` sets `QT_QPA_PLATFORM=xcb` (used via `Q_CONSTRUCTOR_FUNCTION` in tests).
  - `createWindow()` creates small override-redirect input-only test window.
  - `noneWindow()` helper returns `XCB_WINDOW_NONE` as `uint32_t` for `QCOMPARE` compatibility.
- **Dependencies**
  - KWin globals/xcb headers (`effect/globals.h`, `effect/xcb.h`), xcb connection/root accessors.
- **Integration role**: Standardizes test bootstrap and tiny window creation across xcb-related test files.
- **Risks**
  - Anonymous-namespace `static` functions in header create per-TU copies (intentional but easy to overlook).
  - Guard macros `NO_NONE_WINDOW` alter available helpers.
- **Study notes**
  - Minimal but central for keeping xcb tests deterministic and platform-selected.

## `sources/desktop/kwin/autotests/xcb_scaling_mock.cpp`

- **Purpose**: Test mock implementations for xcb scaling conversion helpers plus debug stream operators for `Rect`/`RectF`.
- **Important symbols/config**
  - `Xcb::toXNative(qreal/RectF)` and `Xcb::fromXNative(int/QSize)` return identity-ish conversions.
  - Global `operator<<` overloads produce readable `KWin::Rect(...)` / `RectF(...)`.
- **Dependencies**
  - `utils/xcbutils.h`, Qt debug stream utilities.
- **Integration role**: Isolates tests from real scaling logic so xcb utility tests can run with predictable conversions.
- **Risks**
  - Mock may hide bugs in production scaling paths if reused outside intended tests.
  - `RectF::toRect()` rounding/truncation behavior can differ from exact float semantics.
- **Study notes**
  - Primarily infrastructure for test-linking and assertion readability rather than feature logic.

