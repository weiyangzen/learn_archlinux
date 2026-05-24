# Research: sources/desktop/libkscreen/backends/fake/CMakeLists.txt

Source group: `group-011470-488ca4bbdc01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/libkscreen/backends/fake/CMakeLists.txt`
- **Purpose:** Builds the fake KScreen backend plugin module used for testing/simulation.
- **Important symbols/configuration:**  
  - `fake_SRCS`: includes `fake.cpp`, `parser.cpp`, headers.  
  - `qt_add_dbus_adaptor(...)`: generates DBus adaptor sources from `org.kde.KScreen.FakeBackend.xml` against `Fake`.  
  - `add_library(KSC_Fake MODULE ...)`: plugin-style shared module (not regular shared lib).  
  - `LIBRARY_OUTPUT_DIRECTORY` set to `.../bin/kf6/kscreen`, `PREFIX ""` removes `lib` prefix for plugin loading conventions.  
  - Install path: `${KDE_INSTALL_PLUGINDIR}/kf6/kscreen/`.
- **Dependencies:** `Qt::Core`, `Qt::DBus`, `KF6::Screen`; include paths pull from source/build/generated dirs.
- **Integration role:** Produces discoverable backend binary for KScreen backend loader and DBus test control.
- **Risks:** Tight coupling to expected plugin directory/name; wrong output/install path breaks runtime plugin discovery.
- **Study notes:** Confirm generated adaptor artifacts and plugin IID/name alignment with loader expectations.

## FILE: `sources/desktop/libkscreen/backends/fake/fake.cpp`
- **Purpose:** Implements `Fake` backend behavior: load config from JSON, expose backend identity, apply config mutations, and emit config-change signals.
- **Important symbols/configuration:**  
  - `Q_LOGGING_CATEGORY(KSCREEN_FAKE, "kscreen.fake")` and forced debug filter rule.  
  - `init(arguments)`: reads `TEST_DATA` path and optional integer `SUPPORTED_FEATURES`.  
  - `delayedInit()`: creates `FakeBackendAdaptor` and registers DBus object at `"/fake"` on session bus (unless `KSCREEN_BACKEND_INPROCESS=1`).  
  - `config()`: lazy-loads via `Parser::fromJson(mConfigFile)` and applies `mSupportedFeatures`.  
  - Mutators: `setConnected`, `setEnabled`, `setCurrentModeId`, `setRotation`, `addOutput`, `removeOutput` emit `configChanged`.
  - `setConfig(...)` clones incoming config and returns ready future.
  - `edid(outputId)`: re-reads JSON file and decodes per-output base64 EDID.
- **Dependencies:** `KScreen::AbstractBackend`, `Config/Output` APIs, `Parser`, Qt JSON/DBus/Future/Timer, generated `fakebackendadaptor.h`.
- **Integration role:** Test backend implementation + optional DBus control plane for external test driving.
- **Risks:**  
  - No null-check after `config()->output(outputId)`; invalid IDs could dereference null.  
  - `addOutput/removeOutput` use `mConfig` directly (assumes already initialized).  
  - `edid()` ignores file open/parse errors and silently returns empty bytes.  
  - Always `isValid() == true`, so backend health failures are not represented.
- **Study notes:** Track expected call order (`init`/`config` before mutators) in tests to avoid latent null-pointer failures.

## FILE: `sources/desktop/libkscreen/backends/fake/fake.h`
- **Purpose:** Declares fake backend plugin class and exported control methods.
- **Important symbols/configuration:**  
  - Inherits `KScreen::AbstractBackend`.  
  - `Q_PLUGIN_METADATA(IID "org.kf6.kscreen.backends.fake")` identifies plugin to loader.  
  - Overrides core backend API: `init`, `name`, `serviceName`, `config`, `setConfig`, `edid`, `isValid`.  
  - Extra mutator methods are public (likely DBus-exposed via adaptor).
  - State: `mConfigFile`, `mSupportedFeatures` default `Feature::None`, mutable cached `mConfig`.
- **Dependencies:** `abstractbackend.h`, `config.h`, Qt object/logging macros.
- **Integration role:** Interface contract between plugin loader, DBus adaptor generation, and fake backend implementation.
- **Risks:** Public mutators allow state mutation outside strict backend API flow; correctness depends on external discipline.
- **Study notes:** Compare plugin IID and `serviceName()` usage to understand how loader vs DBus clients address this backend.

## FILE: `sources/desktop/libkscreen/backends/fake/parser.cpp`
- **Purpose:** Converts fake-backend JSON fixtures into `KScreen::Config/Screen/Output/Mode` objects.
- **Important symbols/configuration:**  
  - `fromJson(QByteArray/QString)`: entry points; path version logs and returns null config on open failure.  
  - `screenFromJson`, `outputFromJson`, `modeFromJson`, `sizeFromJson`, `pointFromJson`.  
  - `qvariant2qobject`: generic meta-object property assignment (only writable existing properties).  
  - Special handling in `outputFromJson`: `preferredModes`, `modes`, `clones`, `type`, geometry/size, test-only `sizeMM`, `scale`, deprecated `primary` vs `priority`, `rotation`, removes `edid`.
  - `validate(...)` currently stubbed to always `true`.
- **Dependencies:** KScreen model classes (`Config`, `Screen`, `Output`, `Mode`), Qt JSON + meta-object/property APIs, fake logging category.
- **Integration role:** Data adapter between static JSON test profiles and runtime backend state.
- **Risks:**  
  - Type mapping order is broad-first (`"DVI"` before `"DVI-I/A/D"`, `"TV"` before `"TV-*"`), causing subtype misclassification.  
  - `validate()` does no validation; malformed fixtures may fail later at runtime.  
  - `rectFromJson` semantics look inconsistent (sets size and bottom-left from same input); potential bug if ever used.  
  - Uses legacy `QVariant::type()` conversion style; fragile with newer Qt type behavior.
- **Study notes:** If fixture fidelity matters, prioritize auditing output type parsing and adding real schema validation.

## FILE: `sources/desktop/libkscreen/backends/fake/parser.h`
- **Purpose:** Declares static parser utility for fake backend JSON ingestion and helpers.
- **Important symbols/configuration:**  
  - Public API: `fromJson` (bytes/path) and `validate` (bytes/path).  
  - Private helpers cover object mapping and geometry conversions.
  - `outputFromJson(QMap<QString, QVariant> data /* sic */)` intentionally by value (mutates/removes handled keys).
- **Dependencies:** Qt core types + `types.h` for KScreen smart-pointer aliases.
- **Integration role:** Boundary between external fixture format and internal KScreen object graph.
- **Risks:** Header advertises `validate` as meaningful, but implementation is permissive stub; callers may over-trust it.
- **Study notes:** Document expected JSON schema externally; parser API currently does not enforce it.

