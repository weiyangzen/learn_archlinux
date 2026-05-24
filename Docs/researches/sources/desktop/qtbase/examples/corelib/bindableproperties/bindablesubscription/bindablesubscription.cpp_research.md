# Research: sources/desktop/qtbase/examples/corelib/bindableproperties/bindablesubscription/bindablesubscription.cpp

Source group: `group-013430-83e19a9cbae4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/corelib/bindableproperties/bindablesubscription/CMakeLists.txt`
**Purpose**
Builds the `bindablesubscription` Qt example executable with CMake.

**Important symbols/configuration**
- `qt_add_executable(bindablesubscription ...)` defines target and local sources/headers.
- `target_link_libraries(... PRIVATE bindableproperties_shared)` pulls shared example UI/support code via a helper library target.

**Dependencies**
- Qt CMake API (`qt_add_executable`).
- Internal target `bindableproperties_shared` (likely provides shared window/resources code used by `main.cpp`).

**Integration role**
CMake-side build entrypoint for this example in the `bindableproperties` suite.

**Risks**
- If `bindableproperties_shared` is not defined in parent scope, link configuration fails.
- Shared UI files are not listed directly here, so correctness depends on that shared target.

**Study notes**
Compare with `.pro` file to understand how the same shared assets are wired differently in qmake vs CMake.

---

## `sources/desktop/qtbase/examples/corelib/bindableproperties/bindablesubscription/bindablesubscription.cpp`
**Purpose**
Implements computed subscription state (`price`, `isValid`) via `QProperty` bindings.

**Important symbols/configuration**
- Constructor sets two bindings:
  - `m_price.setBinding(...)`: `round(discount * duration * basePrice)`.
  - `m_isValid.setBinding(...)`: valid when country is set and age > 12.
- `setDuration()` writes to `m_duration`, triggering dependent recomputation.
- `calculateDiscount()` maps duration to pricing multipliers.
- `basePrice()` country-dependent base amount (Norway 100, others 80, unset 0).

**Dependencies**
- `BindableUser` (`country()`, `age()`).
- Qt property binding engine (`QProperty`, `setBinding`, dependency tracking via reads inside lambdas).
- `qRound`, `Q_UNREACHABLE_RETURN`.

**Integration role**
Core business logic layer consumed by UI (`main.cpp`) through bindables/subscriptions.

**Risks**
- Enum naming mismatch: uses `AnyCountry` while `BindableUser` initializes `AnyTerritory`; compatibility depends on Qt aliases/version.
- Raw pointer `m_user` is non-owning; lifetime must exceed `BindableSubscription`.
- Pricing formula rounds to int; precision/rounding behavior is intentional but lossy.

**Study notes**
This file demonstrates reactive derivation: only source properties are mutated directly; derived properties auto-update.

---

## `sources/desktop/qtbase/examples/corelib/bindableproperties/bindablesubscription/bindablesubscription.h`
**Purpose**
Declares subscription model with bindable state for Qt property binding examples.

**Important symbols/configuration**
- `enum Duration { Monthly=1, Quarterly=3, Yearly=12 }` encodes month counts directly.
- Exposes value getters plus `QBindable<T>` accessors:
  - `bindablePrice()`, `bindableDuration()`, `bindableIsValid()`.
- Deleted copy constructor to avoid accidental copying of property-bound object graph.
- Internal state:
  - `m_duration` default `Monthly`
  - `m_price` default `0`
  - `m_isValid` default `false`

**Dependencies**
- `QProperty`, `QBindable`.
- Forward-declared `BindableUser`.

**Integration role**
Public API between UI/controller and reactive subscription logic.

**Risks**
- Non-owning `BindableUser*` lifetime contract is implicit.
- `#endif // BNDABLESUBSCRIPTION_H` comment has typo only in comment, but can confuse quick scans.

**Study notes**
Pattern is “value getter + bindable getter” for each property, which is the key idiom for Qt bindable classes.

---

## `sources/desktop/qtbase/examples/corelib/bindableproperties/bindablesubscription/bindablesubscription.pro`
**Purpose**
qmake project definition for the same example.

**Important symbols/configuration**
- `QT += widgets`, `TARGET = bindablesubscription`.
- Local sources plus shared source inclusion:
  - `../shared/subscriptionwindow.cpp`
- `FORMS` includes shared `.ui`.
- `RESOURCES` includes shared `countries.qrc`.
- Install path under Qt examples tree.

**Dependencies**
- Qt Widgets module.
- Shared example assets under `../shared/`.

**Integration role**
Legacy/alternate build system entrypoint paralleling CMake build.

**Risks**
- Divergence risk from `CMakeLists.txt` if one side changes source/resource wiring.
- Relative shared paths depend on expected directory layout.

**Study notes**
Useful for understanding all runtime assets (UI + qrc), which are abstracted behind `bindableproperties_shared` in CMake.

---

## `sources/desktop/qtbase/examples/corelib/bindableproperties/bindablesubscription/bindableuser.cpp`
**Purpose**
Implements mutators for user properties used by subscription bindings.

**Important symbols/configuration**
- `setCountry(Country)`: assigns `m_country`.
- `setAge(int)`: assigns `m_age`.

**Dependencies**
- `QProperty` assignment semantics (writes trigger dependent binding reevaluation).

**Integration role**
Source-of-truth updates from UI interactions (country buttons, age input).

**Risks**
- No validation (e.g., negative ages) by design of simple example.

**Study notes**
Small file, but essential to show that plain assignments are enough to drive reactive updates.

---

## `sources/desktop/qtbase/examples/corelib/bindableproperties/bindablesubscription/bindableuser.h`
**Purpose**
Declares user model with bindable country/age properties.

**Important symbols/configuration**
- `using Country = QLocale::Territory`.
- Accessors + bindable accessors:
  - `country()/bindableCountry()`
  - `age()/bindableAge()`
- Defaults:
  - `m_country { QLocale::AnyTerritory }`
  - `m_age { 0 }`
- Copy constructor deleted.

**Dependencies**
- `QLocale` territory enum.
- `QProperty` and `QBindable`.

**Integration role**
Upstream input model observed by `BindableSubscription` bindings.

**Risks**
- `Country` alias ties API to `QLocale::Territory`; version-specific enum names/aliases can affect downstream code.

**Study notes**
Pairs with `BindableSubscription` to demonstrate cross-object dependency tracking in Qt binding engine.

---

## `sources/desktop/qtbase/examples/corelib/bindableproperties/bindablesubscription/main.cpp`
**Purpose**
Wires UI controls to `BindableUser`/`BindableSubscription`, demonstrating binding + subscription in a running Widgets app.

**Important symbols/configuration**
- Creates `BindableUser user;` and `BindableSubscription subscription(&user);`.
- Connects radio buttons to `setDuration(...)`.
- Connects country buttons to `setCountry(...)`.
- Bridges widget property to model:
  - `QBindable<int> ageBindable(ageSpinBox, "value");`
  - `user.bindableAge().setBinding([ageBindable]{ return ageBindable.value(); });`
- Subscribes to model changes:
  - `bindablePrice().subscribe(...)` updates currency text.
  - `bindableIsValid().subscribe(...)` toggles label enabled state.

**Dependencies**
- Shared UI wrapper `SubscriptionWindow` (`../shared/subscriptionwindow.h`).
- Qt Widgets (`QApplication`, `QRadioButton`, `QPushButton`, `QSpinBox`, `QLabel`).
- Qt bindable APIs (`QBindable::subscribe`, property binding from QObject property).

**Integration role**
End-to-end example entrypoint showing model, binding graph, and UI reaction loop.

**Risks**
- `findChild` results are used without null checks; relies on correct object names in `.ui`.
- Lambda captures by reference assume object lifetimes are aligned (noted by clazy comment).
- Currency display divides `price()` by `duration()`; if duration model changes semantics, display logic may drift.

**Study notes**
Key takeaway is mixed binding styles: QObject dynamic property binding (`QSpinBox::value`) plus pure `QProperty` subscriptions in one flow.

