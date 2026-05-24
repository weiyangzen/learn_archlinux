# Research: sources/desktop/plasma-workspace/runners/baloo/plasma-runner-baloosearch.desktop

Source group: `group-013108-ca2b8d64a02a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/runners/baloo/CMakeLists.txt`
- **Purpose:** Builds and installs the Baloo-backed KRunner DBus runner executable (`baloorunner`) and its service/plugin metadata.
- **Important symbols/config:** `TRANSLATION_DOMAIN="plasma_runner_baloosearch"`, target `baloorunner`, DBus adaptor generation via `qt_add_dbus_adaptor(... org.kde.krunner1.xml ...)`, DBus service name `org.kde.runners.baloo`, systemd user unit `plasma-baloorunner.service`.
- **Dependencies:** KDE Frameworks `Runner`, `KIOWidgets`, `I18n`, `Baloo`, `Notifications`, `Crash`; `Qt::DBus`.
- **Integration role:** Bridges build artifacts to runtime discovery:
  - Installs DBus runner desktop file under `krunner/dbusplugins`.
  - Generates and installs DBus activation service file.
  - Installs systemd user unit and app desktop entry.
- **Risks:** Install path mismatches (`LIBEXECDIR`, DBus service dir, systemd unit dir) can break activation; DBus interface/adaptor drift if XML and C++ signatures diverge.
- **Study notes:** This file defines the runtime contract points (binary name, DBus name/path, plugin metadata locations); useful first stop when debugging “runner not discovered/activated”.

### `sources/desktop/plasma-workspace/runners/baloo/Messages.sh`
- **Purpose:** Extracts translatable strings from `*.cpp` into `plasma_runner_baloosearch.pot`.
- **Important symbols/config:** `$XGETTEXT`, output pot path `$podir/plasma_runner_baloosearch.pot`.
- **Dependencies:** KDE translation tooling environment variables (`XGETTEXT`, `podir`).
- **Integration role:** Localization pipeline hook for i18n strings used in runner labels/categories/actions.
- **Risks:** Only scans `.cpp`; strings in metadata files are handled elsewhere, so missing tooling integration could cause partial translation coverage.
- **Study notes:** Confirms translation domain in CMake is aligned with catalog naming.

### `sources/desktop/plasma-workspace/runners/baloo/baloosearchrunner.cpp`
- **Purpose:** Implements DBus service process exposing `org.kde.krunner1` methods and serving Baloo search results to KRunner.
- **Important symbols/config:**
  - `main()` sets `Qt::AA_DisableSessionManager`, initializes `QApplication`, `KAboutData`, and `KCrash`.
  - Service registration: DBus object `/runner`, service `org.kde.runners.baloo`.
  - Action constant: `s_openParentDirId = "openParentDir"`.
  - `Match()` blocks queries starting with `=` (calculator conflict workaround) and groups results by Baloo types.
  - `matchInternal()` sets Baloo query `limit=10`, computes relevance decay (`0.75`, minus `0.05` each result), populates `properties` (`urls`, `subtext`, `category`), deduplicates via `QSet<QUrl>`.
  - `Run()` either opens containing folder (`KIO::highlightInFileManager`) or opens URL (`KIO::OpenUrlJob`) with activation token.
- **Dependencies:** Qt DBus/core/widgets; Baloo query/index config; KRunner action/match model; KIO job/open helpers; KShell for tilde path display; generated `krunner1adaptor.h`.
- **Integration role:** Core runtime logic mapping Baloo index results into KRunner DBus schema with categories, actions, and launch behavior.
- **Risks:**
  - Global relevance heuristics are intentionally “weak”; ordering may be sensitive to other runners.
  - Per-category `limit=10` across many categories can increase query cost and duplicate filtering overhead.
  - If indexing disabled, methods return DBus `NotSupported`; UI behavior depends on caller handling.
  - File path / MIME lookup assumes local files from Baloo results.
- **Study notes:** Key behavior pivots are indexing-enabled gate, `=` query suppression, and DBus property map conventions (`urls/category/subtext`), which must stay compatible with KRunner UI expectations.

### `sources/desktop/plasma-workspace/runners/baloo/baloosearchrunner.h`
- **Purpose:** Declares `SearchRunner` DBus-exposed class and internal match helper.
- **Important symbols/config:** Public DBus methods `Actions`, `Match`, `Run`, `SetActivationToken`, `Config`, `Teardown`; private `matchInternal`; member `m_activationToken`.
- **Dependencies:** `QObject`, `QDBusContext`, KRunner types, local `dbusutils_p.h`.
- **Integration role:** Interface boundary between generated DBus adaptor and implementation in `.cpp`.
- **Risks:** Signature changes must stay synchronized with `org.kde.krunner1.xml` and generated adaptor.
- **Study notes:** Thin declaration; most behavioral complexity is in `.cpp`.

### `sources/desktop/plasma-workspace/runners/baloo/dbusutils_p.h`
- **Purpose:** Defines DBus-marshallable structs/operators for runner matches and actions.
- **Important symbols/config:**
  - `struct RemoteMatch` fields align to DBus tuple `sssida{sv}`.
  - `RemoteMatches` typedef as `QList<RemoteMatch>`.
  - `operator<<` / `operator>>` for `RemoteMatch` and `KRunner::Action`.
  - Default `categoryRelevance` initialized to `Lowest`.
- **Dependencies:** Qt DBus argument APIs, QVariantMap, KRunner action/query enums.
- **Integration role:** Serialization glue enabling typed Qt/C++ objects to traverse the `org.kde.krunner1` DBus API.
- **Risks:** Field order/type mismatch would silently corrupt IPC payload interpretation; this header is protocol-critical.
- **Study notes:** Treat as ABI contract for DBus payload layout; changes require coordinated updates in XML/type annotations/callers.

### `sources/desktop/plasma-workspace/runners/baloo/org.kde.baloorunner.desktop`
- **Purpose:** Installs a hidden application desktop entry for the runner executable identity.
- **Important symbols/config:** `Name` translations, `Type=Application`, `Icon=baloo`, `NoDisplay=true`.
- **Dependencies:** Desktop entry infrastructure.
- **Integration role:** Supports desktop/app metadata presence for the runner binary while not exposing it as a launcher.
- **Risks:** Minimal; mostly metadata drift risk (name/icon inconsistencies).
- **Study notes:** Distinct from the Plasma runner service desktop file; this one is app-level metadata.

### `sources/desktop/plasma-workspace/runners/baloo/org.kde.krunner1.xml`
- **Purpose:** Canonical DBus interface spec for DBus-based KRunner plugins (`org.kde.krunner1`).
- **Important symbols/config:**
  - Methods: `Teardown`, `Config`, `Actions`, `SetActivationToken`, `Run`, `Match`.
  - Qt type annotations: `QVariantMap`, `KRunner::Actions`, `RemoteMatches`.
  - Match return struct documented as `a(sssida{sv})` with expected properties (`urls`, `category`, `subtext`, optional `actions`, etc.).
- **Dependencies:** DBus introspection standard, QtDBus type mapping.
- **Integration role:** Source-of-truth contract used by adaptor generation and runtime interoperability with KRunner host.
- **Risks:** Any implementation drift from this schema breaks compatibility; comments describe behavioral expectations (e.g., concurrent `Match` calls).
- **Study notes:** Essential reference when validating method signatures and payload semantics in `dbusutils_p.h`/runner implementation.

### `sources/desktop/plasma-workspace/runners/baloo/plasma-baloorunner.service.in`
- **Purpose:** Template for systemd user unit to run/activate `baloorunner`.
- **Important symbols/config:** `ExecStart=@CMAKE_INSTALL_FULL_LIBEXECDIR@/baloorunner`, `Type=dbus`, `BusName=org.kde.runners.baloo`, `TimeoutSec=5sec`, `Slice=background.slice`, `Restart=no`.
- **Dependencies:** systemd user session + DBus activation.
- **Integration role:** Provides lifecycle management and ties service name ownership to runner process.
- **Risks:** Short timeout could expose startup regressions; wrong substituted exec path would prevent activation.
- **Study notes:** Combined with generated DBus service file, this controls activation path and resource-class placement.

### `sources/desktop/plasma-workspace/runners/baloo/plasma-runner-baloosearch.desktop`
- **Purpose:** Registers the feature as a Plasma Runner plugin using DBus backend.
- **Important symbols/config:**
  - `X-KDE-ServiceTypes=Plasma/Runner`, `X-Plasma-API=DBus`.
  - DBus endpoint: `X-Plasma-DBusRunner-Service=org.kde.runners.baloo`, `...-Path=/runner`.
  - Behavior flags: `X-Plasma-Request-Actions-Once=true`, `X-Plasma-Runner-Min-Letter-Count=2`, `X-Plasma-Runner-Unique-Results=true`, `X-Plasma-Runner-Weak-Results=true`.
  - Rich localized `Name`/`Comment`.
- **Dependencies:** Plasma runner plugin loader and DBus runner host.
- **Integration role:** Discovery/config metadata that tells KRunner how and when to query this service.
- **Risks:** Metadata mismatch with runtime service/path breaks plugin invocation; tuning flags directly affect UX/perceived relevance.
- **Study notes:** This file plus DBus service name/path form the “wiring” from KRunner UI to `SearchRunner`.

