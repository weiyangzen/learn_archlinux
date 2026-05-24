# Research: sources/desktop/plasma-workspace/libkmpris/mpris2filterproxymodel.cpp

Source group: `group-012649-4e8170a6f7d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/libkmpris/CMakeLists.txt`
- **Purpose:** Defines build, generated DBus bindings, QML module packaging, install rules, and test/kded subdirs for `libkmpris`.
- **Important symbols/config:** `TRANSLATION_DOMAIN=libkmpris`, `libkmpris_SRCS`, logging category `kde.dataengine.mpris` (`MPRIS2`), DBus XML with `NO_NAMESPACE ON`, shared lib target `kmpris`, QML URI `org.kde.plasma.private.mpris`.
- **Dependencies:** Public `Qt::Core`, `Qt::Qml`; private `Qt::DBus`, `KF6::ConfigCore`, `KF6::I18n`; KDE ECM helpers (`ecm_qt_declare_logging_category`, `ecm_add_qml_module`).
- **Integration role:** Build glue for all model/container classes and generated DBus interface wrappers (`dbusproperties`, `mprisplayer`, `mprisroot`).
- **Risks/study notes:** DBus XML/schema changes can silently break generated API use; `SOVERSION` tied to `PROJECT_VERSION_MAJOR` implies ABI discipline.

### FILE: `sources/desktop/plasma-workspace/libkmpris/Messages.sh`
- **Purpose:** Extracts translatable strings from `*.cpp` into `libkmpris.pot`.
- **Important symbols/config:** Uses `$XGETTEXT` and `find . -name \*.cpp`; output path `$podir/libkmpris.pot`.
- **Dependencies:** KDE i18n extraction environment variables/tools.
- **Integration role:** Localization pipeline hook for this submodule.
- **Risks/study notes:** Only scans `.cpp`; user-facing text in QML/other files would be missed.

### FILE: `sources/desktop/plasma-workspace/libkmpris/TODO`
- **Purpose:** Backlog note for missing MPRIS features.
- **Important symbols/config:** Tracklist and playlists support, likely as “secondary source” keyed by player namespace examples.
- **Dependencies:** Would require additional DBus interfaces/models beyond current player/root handling.
- **Integration role:** Signals intended extension surface for richer player browsing.
- **Risks/study notes:** Current API likely media-control centric; adding tracklists/playlists may require model/API redesign.

### FILE: `sources/desktop/plasma-workspace/libkmpris/mpris2filterproxymodel.cpp`
- **Purpose:** Implements singleton proxy model that filters duplicate players (notably Plasma Browser Integration duplicates).
- **Important symbols/config:** `self()` singleton via `weak_ptr`; `m_proxyPidList` (`unordered_set<unsigned>`); filtering by `InstancePidRole` against collected `KDEPidRole`.
- **Dependencies:** `Mpris2SourceModel` signals (`rowsInserted`, `rowsAboutToBeRemoved`, `dataChanged`) and `QSortFilterProxyModel`.
- **Integration role:** Sits between raw source model and higher-level selector/multiplexer/model layers.
- **Risks/study notes:** `onRowsInserted/onRowsAboutToBeRemoved` only inspect `first` row, so multi-row inserts/removals could desync PID set if they occur.

### FILE: `sources/desktop/plasma-workspace/libkmpris/mpris2filterproxymodel.h`
- **Purpose:** Declares non-exported filtering proxy around `Mpris2SourceModel`.
- **Important symbols/config:** Overridden `filterAcceptsRow`; slots updating internal PID suppression set; singleton accessor.
- **Dependencies:** `QSortFilterProxyModel`, `Mpris2SourceModel`.
- **Integration role:** Shared filter instance used by both `Multiplexer` and concatenated public model path.
- **Risks/study notes:** Lifetime relies on `shared_ptr` singleton usage discipline; pointer-based shared model ownership is central.

### FILE: `sources/desktop/plasma-workspace/libkmpris/mpris2model.cpp`
- **Purpose:** Public-facing concatenated model combining synthetic multiplexer row plus filtered real players.
- **Important symbols/config:** Inherits `QConcatenateTablesProxyModel`; maintains `currentIndex`/`currentPlayer`; `playerForLauncherUrl()` resolves by PID/desktop entry fallback.
- **Dependencies:** `MultiplexerModel`, `Mpris2FilterProxyModel`, `Mpris2SourceModel` roles, `PlayerContainer`.
- **Integration role:** Main API model for QML/UI consumption and player selection continuity.
- **Risks/study notes:** Selection update logic is signal-order sensitive during row removals; URL parsing assumptions in `playerForLauncherUrl()` may fail on unusual launcher URL formats.

### FILE: `sources/desktop/plasma-workspace/libkmpris/mpris2model.h`
- **Purpose:** Exposes QML element `Mpris2Model` with current-player selection properties and launcher lookup helper.
- **Important symbols/config:** `Q_PROPERTY currentIndex/currentPlayer`, `Q_INVOKABLE playerForLauncherUrl`.
- **Dependencies:** Qt model framework, `MultiplexerModel`, `Mpris2FilterProxyModel`.
- **Integration role:** User-facing model abstraction for controls/UIs.
- **Risks/study notes:** `unsigned currentIndex` semantics require careful handling when row count becomes zero.

### FILE: `sources/desktop/plasma-workspace/libkmpris/mpris2sourcemodel.cpp`
- **Purpose:** Core DBus-backed list model discovering MPRIS services and exposing each as `PlayerContainer`.
- **Important symbols/config:** Watches `org.mpris.MediaPlayer2*` owner changes; async `ListNames`; pending map `m_pendingContainers`; large role-to-property mapping; writable control roles in `setData`.
- **Dependencies:** `QDBusServiceWatcher`, `QDBusConnectionInterface`, `PlayerContainer`, logging category.
- **Integration role:** Canonical live source of real players, feeding filter/multiplexer/public models.
- **Risks/study notes:** Heavy per-container signal wiring via lambdas repeats row lookup each update (O(n)); role map uses `InstancePidRole` in code paths but `roleNames()` here does not expose `"instancePid"` (possible API mismatch for QML/consumers).

### FILE: `sources/desktop/plasma-workspace/libkmpris/mpris2sourcemodel.h`
- **Purpose:** Declares source model roles, singleton API, DBus discovery/update slots.
- **Important symbols/config:** `Role` enum defines media/control/identity/PID roles plus `IsMultiplexerRole`; `friend class Multiplexer` grants direct container/pending access.
- **Dependencies:** `QAbstractListModel`, `PlayerContainer`, DBus watcher callback type.
- **Integration role:** Contract point for role IDs reused across all other models.
- **Risks/study notes:** `friend` access couples multiplexer internals to source model storage, reducing encapsulation flexibility.

### FILE: `sources/desktop/plasma-workspace/libkmpris/multiplexer.cpp`
- **Purpose:** Chooses “active” player automatically, preferring currently playing player; tracks active index in filtered model.
- **Important symbols/config:** Bindable properties `m_activePlayer`/`m_activePlayerIndex`; handlers for filtered model row insert/remove and playback status changes; `evaluatePlayers()` fallback strategy.
- **Dependencies:** `Mpris2FilterProxyModel`, `Mpris2SourceModel` (including friend-level internals for diagnostics), `PlayerContainer`.
- **Integration role:** Decision engine behind synthetic starred/favorite player row.
- **Risks/study notes:** Strong assumptions validated by `Q_ASSERT_X`; if assertions disabled, consistency errors could degrade silently. Shown snippet starts with `#/*`; if literal in file, it is a compile-breaking preprocessor typo.

### FILE: `sources/desktop/plasma-workspace/libkmpris/multiplexer.h`
- **Purpose:** Declares exported `Multiplexer` QObject with bindable active-player state.
- **Important symbols/config:** `activePlayerIndex()`/`activePlayer()` return `QBindable`; signal `activePlayerIndexChanged`.
- **Dependencies:** Qt property binding system and filtered model.
- **Integration role:** Bridge between raw player list dynamics and single-row multiplexer model.
- **Risks/study notes:** Active index semantics depend on filtered model stability; any filter behavior change impacts selection policy.

### FILE: `sources/desktop/plasma-workspace/libkmpris/multiplexermodel.cpp`
- **Purpose:** Presents one-row model representing multiplexer-selected player, with icon override.
- **Important symbols/config:** `updateActivePlayer()` handles insert/remove/data change transitions; explicit `Qt::QueuedConnection` to avoid crash during nested row-removal signal chains.
- **Dependencies:** `Multiplexer`, `Mpris2SourceModel` role IDs, `PlayerContainer` property signals, `KLocalizedString` include (not visibly used in snippet).
- **Integration role:** First source in `Mpris2Model` concatenation; enables “starred/current” player row without duplicate source-index issues.
- **Risks/study notes:** Very signal-order-sensitive; comments document a prior crash path. Extensive direct signal hookups mirror source-model complexity and should stay in sync with roles.

### FILE: `sources/desktop/plasma-workspace/libkmpris/multiplexermodel.h`
- **Purpose:** Declares single-row QML-exposed model for current multiplexer player.
- **Important symbols/config:** Notably avoids `QSortFilterProxyModel` (documented incompatibility with concatenate model for same source index).
- **Dependencies:** `QAbstractListModel`, `Multiplexer`, `PlayerContainer`.
- **Integration role:** Stable adapter from bindable multiplexer state to list-model interface.
- **Risks/study notes:** Custom adapter logic is required because standard proxy composition broke; future refactors must preserve this invariant.

### FILE: `sources/desktop/plasma-workspace/libkmpris/playercontainer.cpp`
- **Purpose:** Implements DBus proxy object for MPRIS player/root/properties interfaces plus computed/bindable media state.
- **Important symbols/config:** Async `GetAll` bootstrap (`m_fetchesPending`), `onPropertiesChanged` refresh strategy, QProperty-based derived fields (`effectiveCan*`, metadata-derived track/artist/album), control invokables (`Play`, `Pause`, `Seek`, etc.), volume OSD DBus call.
- **Dependencies:** Generated DBus interface classes, session bus, `KDesktopFile` for icon resolution, MPRIS constants.
- **Integration role:** Per-player state/control backbone consumed by all models and exposed to QML.
- **Risks/study notes:** Nonstandard player behavior handled via workarounds (e.g., Spotify trackid typing); async ordering assumptions rely on DBus guarantees; some setters optimistically update local state then roll back on failure (`changeVolume`).

### FILE: `sources/desktop/plasma-workspace/libkmpris/playercontainer.h`
- **Purpose:** Declares `AbstractPlayerContainer` state surface and concrete `PlayerContainer` control/DBus behavior.
- **Important symbols/config:** MPRIS constants (`MPRIS2_PATH`, `MPRIS2_PREFIX`), exported QML enums (`LoopStatus`, `ShuffleStatus`, `PlaybackStatus`), extensive `Q_PROPERTY` set, bindable backing properties, invokable transport controls.
- **Dependencies:** Qt bindable properties, QML registration, generated DBus interfaces (forward declared).
- **Integration role:** Central type contract for role extraction (`Mpris2SourceModel::dataFromPlayer`) and UI control API.
- **Risks/study notes:** Property/signal surface is broad; role-model mappings and signal wiring across models must stay synchronized to avoid stale UI or missing updates.

