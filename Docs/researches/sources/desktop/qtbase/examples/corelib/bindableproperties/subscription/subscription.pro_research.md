# Research: sources/desktop/qtbase/examples/corelib/bindableproperties/subscription/subscription.pro

Source group: `group-013434-46395ddc204d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/corelib/bindableproperties/subscription/CMakeLists.txt`
- Purpose: Defines the CMake build target for the `subscription` Qt example executable.
- Important symbols/configuration: `qt_add_executable(subscription ...)` includes `main.cpp`, `subscription.*`, `user.*`; `target_link_libraries(... bindableproperties_shared)` links shared example UI/helpers.
- Dependencies: Qt CMake API (`qt_add_executable`), and an internal target `bindableproperties_shared`.
- Integration role: CMake-side entrypoint for building this example in the qtbase examples tree.
- Risks: If `bindableproperties_shared` is unavailable/renamed, link will fail; shared UI code location is implicit.
- Study notes: Compare with `.pro` to understand dual build-system maintenance (CMake + qmake).

### FILE: `sources/desktop/qtbase/examples/corelib/bindableproperties/subscription/main.cpp`
- Purpose: Wires UI controls to `User` and `Subscription` domain objects and updates displayed price/validity reactively.
- Important symbols/configuration: `User`, `Subscription`, `SubscriptionWindow`, signal-slot connections for duration buttons, country buttons, age spinbox, `priceChanged`, `isValidChanged`, and user change signals.
- Dependencies: Qt Widgets (`QApplication`, `QLabel`, `QPushButton`, `QRadioButton`, `QSpinBox`), `QLocale`, shared UI class `subscriptionwindow.h`.
- Integration role: Runtime orchestration layer; manual reactive graph where user input drives model state and model signals drive UI updates.
- Risks: `findChild` results are not null-checked; invalid object names in `.ui` can cause null dereference. Price display initialization (`QString::number(subscription.price())`) is not currency-formatted until change signal path runs.
- Study notes: Good example of explicit signal choreography; not using `Q_PROPERTY` binding directly despite folder theme (`bindableproperties`).

### FILE: `sources/desktop/qtbase/examples/corelib/bindableproperties/subscription/subscription.cpp`
- Purpose: Implements pricing and validity logic for a subscription tied to a `User`.
- Important symbols/configuration: `calculatePrice()`, `setDuration()`, `calculateDiscount()`, `basePrice()`, `updateValidity()`, signals `priceChanged` and `isValidChanged`.
- Dependencies: `User` API (`country()`, `age()`), Qt helpers (`qRound`, `Q_ASSERT`).
- Integration role: Core business logic object; main.cpp triggers recomputation on user changes and duration changes.
- Risks: `m_user` is `QPointer`; if `User` is destroyed unexpectedly, dereferencing in `basePrice()/updateValidity()` would crash (no null guards). `calculateDiscount()` relies on exhaustive enum handling with assert fallback only.
- Study notes: Pricing formula is `round(discount * months * basePrice)`; validity is independent of duration and price.

### FILE: `sources/desktop/qtbase/examples/corelib/bindableproperties/subscription/subscription.h`
- Purpose: Declares `Subscription` QObject API and state.
- Important symbols/configuration: `enum Duration { Monthly=1, Quarterly=3, Yearly=12 }`, mutators `setDuration`, `calculatePrice`, `updateValidity`, signals `priceChanged/durationChanged/isValidChanged`, internal `QPointer<User>`.
- Dependencies: `QObject`, `QPointer`, forward-declared `User`.
- Integration role: Defines contract consumed by UI/controller code (`main.cpp`).
- Risks: Constructor is not `explicit`; accidental implicit conversion from `User*` is possible in theory. No ownership semantics beyond `QPointer` observation.
- Study notes: Enum values directly encode month multiplier, simplifying price math.

### FILE: `sources/desktop/qtbase/examples/corelib/bindableproperties/subscription/subscription.pro`
- Purpose: qmake project definition for the same example.
- Important symbols/configuration: `QT += widgets`, `TARGET = subscription`, source/header/form/resource lists, install path `$$[QT_INSTALL_EXAMPLES]/corelib/bindableproperties/subscription`.
- Dependencies: qmake toolchain, shared files under `../shared/` (`subscriptionwindow.*`, `.ui`, `countries.qrc`).
- Integration role: Legacy/parallel build route to CMake file; ensures example can be built/installed in qmake workflows.
- Risks: File lists can drift from CMakeLists, causing inconsistent builds across systems.
- Study notes: Confirms UI is form/resource-driven and shared across sibling examples.

### FILE: `sources/desktop/qtbase/examples/corelib/bindableproperties/subscription/user.cpp`
- Purpose: Implements `User` state setters with change-notification signals.
- Important symbols/configuration: `setCountry`, `setAge`, guard-on-change before emitting `countryChanged`/`ageChanged`.
- Dependencies: `user.h`, Qt signal mechanism.
- Integration role: Source of user-state events consumed by `main.cpp` to trigger subscription recalculation/validity updates.
- Risks: No input validation for age range; trusts caller/UI constraints.
- Study notes: Minimal, idiomatic QObject setter pattern.

### FILE: `sources/desktop/qtbase/examples/corelib/bindableproperties/subscription/user.h`
- Purpose: Declares `User` QObject model for country and age.
- Important symbols/configuration: `using Country = QLocale::Territory`, defaults `AnyTerritory` and `0`, signals `countryChanged`, `ageChanged`.
- Dependencies: `QLocale`, `QObject`.
- Integration role: Upstream data model feeding subscription logic.
- Risks: Uses `QLocale::Territory` directly; semantics depend on Qt locale enum definitions and may include many values not meaningful for pricing rules.
- Study notes: `AnyTerritory` sentinel is central to “invalid/uninitialized” behavior used by `Subscription::basePrice` and `updateValidity`.

