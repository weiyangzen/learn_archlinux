# Research: sources/desktop/plasma-workspace/runners/calculator/plasma-runner-calculator.json

Source group: `group-013118-d0f722c3c862`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/runners/calculator/CMakeLists.txt`
- **Purpose**: Builds the Plasma KRunner calculator plugin (`calculator`) and wires tests/i18n build settings.
- **Important symbols/config**:
  - `TRANSLATION_DOMAIN="plasma_runner_calculatorrunner"` for i18n lookup.
  - Source groups: `qalculate_engine_*`, `calculatorrunner_*`.
  - `-Wno-deprecated`, `kde_enable_exceptions()`.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/krunner")`.
- **Dependencies**: `PkgConfig::QALCULATE`, `KF6::KIOCore`, `KF6::Runner`, `KF6::I18n`, `Qt::Network`, `Qt::Widgets`.
- **Integration role**: Produces discoverable KRunner plugin installed under KF6 runner namespace; optional `autotests` subdir under `BUILD_TESTING`.
- **Risks**: Global deprecation warning suppression may hide useful migration warnings; exception enablement is required due to engine try/catch path.
- **Study notes**: Check whether `Qt::Network`/`KIOCore` are still needed in current code paths; validate plugin JSON name matches runtime loader expectations.

### `sources/desktop/plasma-workspace/runners/calculator/Messages.sh`
- **Purpose**: Extracts translatable strings from `*.cpp` into POT.
- **Important symbols/config**: `$XGETTEXT *.cpp -o $podir/plasma_runner_calculatorrunner.pot`.
- **Dependencies**: KDE translation tooling environment (`XGETTEXT`, `podir`).
- **Integration role**: Connects runner UI strings to localization pipeline.
- **Risks**: Only scans `*.cpp`; strings in other file types would be missed.
- **Study notes**: Confirm translation domain/pot filename consistency with CMake `TRANSLATION_DOMAIN`.

### `sources/desktop/plasma-workspace/runners/calculator/calculatorrunner.cpp`
- **Purpose**: Implements KRunner query matching, expression preprocessing, evaluation dispatch, and action handling (copy/result insertion).
- **Important symbols/config**:
  - Plugin registration: `K_PLUGIN_CLASS_WITH_JSON(CalculatorRunner, "plasma-runner-calculator.json")`.
  - `m_actions`: one action `"copy"` with icon `edit-copy`.
  - `setMinLetterCount(2)`.
  - Special-case easter egg: `"universe"`/`"life"` -> `42`.
  - Prefix parsing via `QalculateEngine::findPrefix` (`base=...`, `hex=...`, etc).
  - Regex gates:
    - hex detection: `0x[0-9a-f]+`
    - function form: `([a-zA-Z]+[0-9]*)\(.+\)`
  - Locale/input normalization:
    - `userFriendlyMultiplication` converts `×` and contextual `x` to `*`
    - `userFriendlySubstitutions` handles decimal/group separators.
- **Dependencies**: Qt GUI/core (`QApplication`, `QClipboard`, `QRegularExpression`, `QLocale`), KRunner APIs (`AbstractRunner`, `RunnerContext`, `QueryMatch`, `Action`), `QalculateEngine`.
- **Integration role**: Frontline KRunner runner logic: filters plausible math input, calls engine, publishes `QueryMatch`, and performs action/copy behavior.
- **Risks**:
  - Heuristic input filtering may reject valid libqalculate expressions with letters/symbols not covered.
  - Locale separator transformations can be ambiguous around vector-like syntax (partially guarded by `[]` check).
  - Static regex/function checks are permissive and may still pass expensive expressions.
- **Study notes**: Trace full query lifecycle (`match` -> `calculate` -> `run`) and verify behavior for prefix+function+locale edge cases.

### `sources/desktop/plasma-workspace/runners/calculator/calculatorrunner.h`
- **Purpose**: Declares `CalculatorRunner` KRunner plugin class.
- **Important symbols/config**:
  - Overrides: `match`, `run`, `mimeDataForMatch`.
  - Helpers: `calculate`, `userFriendlyMultiplication`, `userFriendlySubstitutions`.
  - State: `std::unique_ptr<QalculateEngine> m_engine`, immutable `KRunner::Actions m_actions`.
- **Dependencies**: `KRunner/AbstractRunner`, `KRunner/Action`, `QMimeData`, forward decl `QalculateEngine`.
- **Integration role**: Defines public plugin contract and internal evaluation helper boundary.
- **Risks**: Lazy `m_engine` initialization means first-match latency spike; otherwise design is straightforward.
- **Study notes**: Compare header/API with other runners for consistency in action/mime support.

### `sources/desktop/plasma-workspace/runners/calculator/plasma-runner-calculator.json`
- **Purpose**: Plugin metadata for discovery, naming, localization, icon, default enablement.
- **Important symbols/config**:
  - `EnabledByDefault: true`
  - `Icon: "accessories-calculator"`
  - `Name: "Calculator"`, `Description: "Calculate expressions"` plus many locale translations.
  - `License: "LGPL"`, author block for Plasma Team.
- **Dependencies**: KPlugin metadata loader in Plasma/KRunner.
- **Integration role**: Runtime registration and UI presentation metadata consumed by plugin infrastructure.
- **Risks**: Metadata drift (name/id/JSON filename vs C++ registration) can break loading or confuse UI.
- **Study notes**: Ensure translated fields stay synchronized with extraction/update workflows.

### `sources/desktop/plasma-workspace/runners/calculator/qalculate_engine.cpp`
- **Purpose**: Wraps libqalculate global calculator for safe evaluation, base-format handling, and function lookup.
- **Important symbols/config**:
  - `evaluationTimeout = 10000` and `QalculateLock` for serialized/preemptive eval (`abort`, `startControl`, `stopControl`).
  - Global lifecycle guard:
    - `s_initMutex`
    - `QalculateEngine::s_counter` refcount around global `CALCULATOR`.
  - Engine init: loads definitions/currencies/exchange rates once.
  - `evaluate(...)`:
    - currency symbol substitution (`£/$/¥/€` -> codes),
    - libqalculate `EvaluationOptions`/`PrintOptions`,
    - approximate mode to avoid runaway memory (`APPROXIMATION_APPROXIMATE`),
    - optional validity precheck for newer libqalculate APIs (`check_valid_before`).
  - Base prefix mapping table (`s_commonBaseMappings`) gated by libqalculate feature macros.
  - `findPrefix` supports named bases and `base...` custom base (when available).
- **Dependencies**: libqalculate headers/APIs, Qt core synchronization/types, KIO/KLocalizedString includes (not visibly used in shown logic).
- **Integration role**: Core compute backend used by runner for expression evaluation and presentation formatting.
- **Risks**:
  - Global singleton/refcount correctness is critical; misuse could race/double-delete.
  - Version-macro conditionals create behavior variance across libqalculate versions.
  - Forced approximate mode can trade exactness for safety.
- **Study notes**: Validate destructor refcount logic carefully; audit includes for dead dependencies; test across multiple libqalculate versions/features.

### `sources/desktop/plasma-workspace/runners/calculator/qalculate_engine.h`
- **Purpose**: Declares QObject-based evaluation engine interface.
- **Important symbols/config**:
  - Public API: `evaluate(...)`, `lastResult()`, `isKnownFunction(...)`, static `findPrefix(...)`.
  - Static state: `QAtomicInt s_counter` for global calculator lifetime control.
- **Dependencies**: Qt (`QObject`, `QAtomicInt`), libqalculate indirectly via cpp.
- **Integration role**: Stable boundary between KRunner UI logic and libqalculate backend.
- **Risks**: API exposes mutable global-backed behavior; callers must expect version-dependent base support.
- **Study notes**: `evaluate` is a slot but used synchronously here; check whether any async/threaded use exists elsewhere before changing locking/lifecycle behavior.

