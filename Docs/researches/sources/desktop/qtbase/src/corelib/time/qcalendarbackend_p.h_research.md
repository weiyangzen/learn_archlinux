# Research: sources/desktop/qtbase/src/corelib/time/qcalendarbackend_p.h

Source group: `group-014252-cb8bfcd3b58c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/corelib/time/qcalendar.cpp`

- **Purpose:** Implements Qt’s calendar runtime: backend registry, lazy backend instantiation, custom backend registration, and `QCalendar` method bodies delegating to `QCalendarBackend`.
- **Important symbols/configuration:**
  - `QtPrivate::QCalendarRegistry` singleton (`Q_GLOBAL_STATIC`) is the core registry.
  - `byId` stores backend pointers by `SystemId`; `byName` maps case-insensitive names to backends.
  - `status` (`Unpopulated/Populated/IsBeingDestroyed`) + `ensurePopulated()` drive one-time built-in registration.
  - `gregorianCalendar` (`QAtomicPointer`) provides lock-light fast path.
  - Feature/build gates: `QT_BOOTSTRAPPED`, `QT_CONFIG(jalalicalendar)`, `QT_CONFIG(islamiccivilcalendar)`.
  - `SAFE_D()` guards backend access during shutdown.
- **Dependencies:** `qcalendarbackend_p.h`, concrete backend classes (`qgregoriancalendar_p.h`, etc.), atomics/locks (`QAtomic*`, `QReadWriteLock`), `QFlatMap`, `QDate/QDateTime`, `qcalendarmath_p.h`.
- **Integration role:** Connects public `QCalendar` API to backend implementations and locale-driven naming/formatting (some virtuals implemented in `qlocale.cpp`).
- **Risks:**
  - Shutdown-phase access is delicate; logic relies on single-threaded destruction and `calendarRegistry.isDestroyed()` checks.
  - Custom name collisions are only warned and ignored (possible surprise for plugin/user code).
  - `matchCenturyToWeekday()` fallback is brute-force (bounded but potentially expensive).
  - Registry stores raw pointers; lifetime safety depends on registry ownership discipline.
- **Study notes:** Start from `QCalendar` constructors -> `QCalendarBackend::{gregorian/fromEnum/fromName/fromId}` -> `QCalendarRegistry` flow; then read concrete backend files for calendar-specific math.

---

### FILE: `sources/desktop/qtbase/src/corelib/time/qcalendar.h`

- **Purpose:** Public `QCalendar` API surface (value type wrapper around backend pointer).
- **Important symbols/configuration:**
  - `QCalendar::System` enum includes built-ins; numeric slots are intentionally sparse/stable (`Julian=8`, etc.), `Last=11`, `User=-1`.
  - `YearMonthDay` uses `Unspecified = INT_MIN`; `isValid()` checks month/day only.
  - `SystemId` is opaque backend identifier (`~0` invalid sentinel).
  - Constructors support default Gregorian, enum-based, name-based (`QAnyStringView`), and custom `SystemId`.
- **Dependencies:** `QLocale`, `QString`, `QStringView`, forward `QDate`.
- **Integration role:** Main API entry for date math, conversion, localization names, formatting, and discovery (`availableCalendars()`), all implemented via backend in `.cpp`.
- **Risks:**
  - `daysInYear(Unspecified)` documented undefined.
  - `System::Last` fixed even when some feature calendars are compiled out; callers must not assume contiguous available systems.
- **Study notes:** Pair header declarations with `.cpp` implementations to understand shutdown safety and backend dispatch semantics.

---

### FILE: `sources/desktop/qtbase/src/corelib/time/qcalendarbackend_p.h`

- **Purpose:** Private extension interface for calendar implementations (built-in and custom).
- **Important symbols/configuration:**
  - `QCalendarBackend` abstract contract: date validity/math, Julian day conversion, leap/proleptic semantics, localization hooks.
  - `QCalendarLocale` packs CLDR index/size ranges for month-name lookup variants.
  - Static registry accessors (`fromName/fromId/fromEnum/gregorian`) are private bridge points used by `QCalendar`.
  - `registerCustomBackend()` and internal `setIndex()` manage backend registration identity.
- **Dependencies:** Public `qcalendar.h`, private `qlocale_p.h`, `QAnyStringView`, Qt core types.
- **Integration role:** Defines what every backend must provide; enables shared default behavior implemented in `qcalendar.cpp` and locale text paths in `qlocale.cpp`.
- **Risks:**
  - Private header: source/binary instability across Qt versions is expected.
  - Thread-safety is required by contract but not mechanically enforced.
- **Study notes:** Use this as the checklist for auditing any concrete backend class implementation completeness.

---

### FILE: `sources/desktop/qtbase/src/corelib/time/qcalendarmath_p.h`

- **Purpose:** Internal constexpr math helpers for calendar arithmetic (especially floor-division semantics and Roman-calendar conversions).
- **Important symbols/configuration:**
  - `QRoundingDown::qDivMod/qDiv/qMod`: division/modulo that round down (not toward zero), with power-of-two optimization and signed-negative handling.
  - `QRomanCalendrical` constants/helpers:
    - `LeapDayGregorian1Bce`
    - `FourYears`, `FiveMonths`
    - `yearMonthToYearDays()` and `dayInYearToYmd()` normalization/conversion helpers.
  - MSVC-specific constexpr workaround (`QCALMATH_ISPOW2` macro path).
- **Dependencies:** `qglobal_p.h`, `QtAlgorithms` (`qCountTrailingZeroBits`), integer traits/templates.
- **Integration role:** Shared low-level arithmetic substrate for concrete calendar backends (notably Gregorian/Julian-family calculations).
- **Risks:**
  - Template misuse guarded by static_asserts, but call-site denominator assumptions remain critical.
  - Off-by-one/year-zero edge behavior is subtle; correctness depends on disciplined use in backend algorithms.
- **Study notes:** Validate negative-year and boundary behavior against backend tests/static asserts (notably in Gregorian implementation).

