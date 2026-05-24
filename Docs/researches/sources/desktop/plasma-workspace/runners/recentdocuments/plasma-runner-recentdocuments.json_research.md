# Research: sources/desktop/plasma-workspace/runners/recentdocuments/plasma-runner-recentdocuments.json

Source group: `group-013125-4948cf134368`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/runners/recentdocuments/CMakeLists.txt`
- **Purpose:** Builds and installs the KRunner plugin `krunner_recentdocuments` and sets up i18n translation domain.
- **Important symbols/config:** `TRANSLATION_DOMAIN="plasma_runner_recentdocuments"`, `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/krunner")`.
- **Dependencies:** Links against `KF6::Runner`, `Plasma::ActivitiesStats`, `KF6::KIOCore`, `KF6::KIOWidgets`, `KF6::I18n`, `KF6::Notifications`.
- **Integration role:** Declares this runner as a loadable KDE Frameworks 6 runner plugin; wiring here is required for plugin discovery and runtime linkage.
- **Risks:** Missing/incorrect link target or install namespace would cause runtime load failure or missing features (open, MIME/icon handling, activity stats query).
- **Study notes:** This file is the authoritative map of runtime capabilities; review linked libs first when tracing behavior or packaging issues.

### `sources/desktop/plasma-workspace/runners/recentdocuments/Messages.sh`
- **Purpose:** Extracts translatable strings from `*.cpp` into `plasma_runner_recentdocuments.pot`.
- **Important symbols/config:** `$XGETTEXT`, `$podir/plasma_runner_recentdocuments.pot`.
- **Dependencies:** KDE translation tooling/environment variables (`XGETTEXT`, `podir`).
- **Integration role:** Connects source strings (e.g., runner syntax/help/action labels) to localization pipeline.
- **Risks:** If strings move to headers/JSON without extraction coverage, translations can silently lag.
- **Study notes:** Keep translation domain in CMake and POT filename aligned to avoid fragmented catalogs.

### `sources/desktop/plasma-workspace/runners/recentdocuments/plasma-runner-recentdocuments.json`
- **Purpose:** Plugin metadata manifest consumed by KPlugin/KRunner.
- **Important symbols/config:** `KPlugin.Name="Recent Files"`, `Icon="document-open-recent"`, `EnabledByDefault=true`, `X-Plasma-Runner-Unique-Results=true`.
- **Dependencies:** KPlugin metadata loader; localized name/author fields for UI.
- **Integration role:** Provides identity, default enablement, and runner behavior hint (unique results) to Plasma.
- **Risks:** Metadata drift (name/license/icon) affects discoverability and UX; malformed JSON breaks plugin loading.
- **Study notes:** `Unique-Results` complements ID assignment in code (`match.setId(url.toString())`) to reduce duplicates.

### `sources/desktop/plasma-workspace/runners/recentdocuments/recentdocuments.cpp`
- **Purpose:** Implements query matching and action execution for recent local files in KRunner.
- **Important symbols/config:**
  - `K_PLUGIN_CLASS_WITH_JSON(RecentDocuments, "...json")` registers plugin class.
  - `match(...)` builds `KActivities::Stats` query: `UsedResources | Activity::current() | Order::RecentlyUsedFirst | Type::files() | Limit(20) | Url("/*/*") | Title(*term*)`.
  - Query cache strategy: reuse model when new term extends `m_lastLoadedQuery`.
  - Ranking logic: boosts exact/prefix matches, degrades per result (`relevance -= 0.05`).
  - Actions: adds `open-folder`; run path uses `KIO::highlightInFileManager` or `KIO::OpenUrlJob`.
- **Dependencies:** Qt model/types/MIME APIs; KRunner API; KIO jobs/UI delegates; KShell; Plasma Activities Stats `ResultModel` and query terms.
- **Integration role:** Core runtime behavior bridging activity history -> KRunner matches -> file manager/open actions.
- **Risks:**
  - URL filter `u"/*/*"` intentionally limits to local-like paths; may exclude edge-case valid resources.
  - Relevance decrement can go low/negative with many rows (bounded by limit 20 but still heuristic-heavy).
  - Caching by prefix can retain stale/irrelevant rows until filtered by filename check.
  - Uses title-based matching only; path matches are explicitly filtered out later.
- **Study notes:** Read this with `recentdocuments.h` plus Activities Stats docs; the query composition and post-filtering together define result quality.

### `sources/desktop/plasma-workspace/runners/recentdocuments/recentdocuments.h`
- **Purpose:** Declares the `RecentDocuments` runner class interface and state.
- **Important symbols/config:** Inherits `KRunner::AbstractRunner`; overrides `match`/`run`; state includes `m_actions`, `m_lastLoadedQuery`, `std::unique_ptr<ResultModel> m_resultsModel`, `m_maxResults=20`.
- **Dependencies:** KRunner headers and `PlasmaActivities/Stats/ResultModel`.
- **Integration role:** Defines runner lifecycle contract used by plugin loader and KRunner engine.
- **Risks:** Fixed `m_maxResults` may under-serve single-runner mode if user expects deep history; changing this impacts performance and scoring spread.
- **Study notes:** Minimal header by design; most semantics are in `match` and `run`, so behavior changes are usually cpp-only unless state model changes.

