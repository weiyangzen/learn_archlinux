# Research: sources/desktop/plasma-workspace/runners/bookmarks/plasma-runner-bookmarks.json

Source group: `group-013109-2da3e42d95f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/runners/bookmarks/.gitignore`
- **Purpose:** Ignore editor backup files (`*~`) in this module.
- **Important config:** Single glob pattern `*~`.
- **Integration role:** Keeps runner subtree clean for commits/CI.
- **Risks:** None functionally; only excludes one backup naming style.
- **Study notes:** If contributors use other temp-file patterns, ignore list may need expansion.

## `sources/desktop/plasma-workspace/runners/bookmarks/CMakeLists.txt`
- **Purpose:** Builds the bookmarks KRunner plugin and a shared static support library.
- **Important symbols/config:**  
  - `add_definitions(-DTRANSLATION_DOMAIN="plasma_runner_bookmarksrunner")` for i18n domain.  
  - `krunner_bookmarks_common` static lib with `POSITION_INDEPENDENT_CODE ON`.  
  - Logging category via `ecm_qt_declare_logging_category` (`RUNNER_BOOKMARKS`, category `org.kde.plasma.runner.bookmarks`).  
  - Plugin target `krunner_bookmarksrunner` installed under `kf6/krunner`.
- **Dependencies:** `Qt::Sql`, `KF6::KIOCore`, `KF6::KIOGui`, `KF6::I18n`, `KF6::Runner`, `KF6::Bookmarks`, `PW::KWorkspace`.
- **Integration role:** Central build wiring for all browser backends, favicon and sqlite helpers, and the runner entrypoint.
- **Risks:** Test coverage is explicitly narrow (“currently tests include only chrome”), so backend regressions for Firefox/Falkon/Konqueror may slip.
- **Study notes:** Confirm plugin JSON and install namespace match runtime discovery expectations for KF6 KRunner.

## `sources/desktop/plasma-workspace/runners/bookmarks/Messages.sh`
- **Purpose:** Extract translatable strings into `.pot`.
- **Important symbols/config:** `$XGETTEXT *.cpp -o $podir/plasma_runner_bookmarksrunner.pot`.
- **Dependencies:** KDE translation tooling environment (`XGETTEXT`, `podir`).
- **Integration role:** Feeds localization pipeline for plugin UI strings.
- **Risks:** Only scans `*.cpp` in this directory; strings in other dirs/files would be missed unless processed elsewhere.
- **Study notes:** Keep translation domain and POT name aligned with CMake translation definition.

## `sources/desktop/plasma-workspace/runners/bookmarks/bookmarkmatch.cpp`
- **Purpose:** Converts internal bookmark result data to `KRunner::QueryMatch` and applies relevance heuristics.
- **Important symbols/config:**  
  - `asQueryMatch()` scoring tiers: exact title/description match => relevance `1.0`; title contains `0.45`; description contains `0.3`; URL contains `0.2`; fallback `0.18`.  
  - `CategoryRelevance::Highest` only for exact title/description match.  
  - `addTo()` gate on `matches()` unless `addEvenOnNoMatch`.
- **Dependencies:** Qt (`QString`, `QUrl`, `QVariant`), KRunner API.
- **Integration role:** Common ranking/presentation layer used by browser-specific match producers.
- **Risks:** Heuristics are static and untested (`// TODO: test`); may bias weak matches into results.
- **Study notes:** Ranking constants are key tuning points for perceived quality.

## `sources/desktop/plasma-workspace/runners/bookmarks/bookmarkmatch.h`
- **Purpose:** Defines bookmark match value object and conversion API.
- **Important symbols/config:** Constructor fields (`icon`, `searchTerm`, `bookmarkTitle`, `bookmarkURL`, optional `description`); APIs `addTo`, `asQueryMatch`, getters.
- **Dependencies:** `KRunner/QueryMatch`, Qt containers/types.
- **Integration role:** Lightweight transport object between backend bookmark extraction and runner context emission.
- **Risks:** `matches()` is non-`const` though logically pure; minor API cleanliness issue.
- **Study notes:** Data members directly represent what appears in runner UI (`text`, `subtext`, `url`).

## `sources/desktop/plasma-workspace/runners/bookmarks/bookmarksrunner.cpp`
- **Purpose:** Main KRunner plugin implementation: setup, matching, and launch behavior.
- **Important symbols/config:**  
  - `K_PLUGIN_CLASS_WITH_JSON(BookmarksRunner, "plasma-runner-bookmarks.json")`.  
  - Syntax registrations: `:q:` query and localized `"bookmarks"` full-list trigger.  
  - Browser selection via `DefaultService::browser()`/`legacyBrowserExec()`.  
  - URL normalization in `run()` adds `http` when scheme missing.
  - Browser factory dispatches to Firefox/Opera/Chrome/Chromium/Falkon/Konqueror.
- **Dependencies:** KRunner, KIO `OpenUrlJob`, KDE service/config APIs, browser backend classes.
- **Integration role:** Orchestrates lifecycle (`prepare`/`teardown`), delegates search to selected backend, and executes chosen bookmark.
- **Risks:**  
  - `m_currentBrowserName` is checked but never updated in shown code; browser-change detection may be ineffective.  
  - `prep()` connects `teardown` lambda each time browser is (re)created; repeated reconnect risk if logic changes.  
  - Forced `http` (not `https`) for schemeless URLs could be suboptimal for security/redirect behavior.
- **Study notes:** Runtime behavior depends heavily on `Browser` subclasses not included here.

## `sources/desktop/plasma-workspace/runners/bookmarks/bookmarksrunner.h`
- **Purpose:** Declares `BookmarksRunner` interface and state.
- **Important symbols/config:** Inherits `KRunner::AbstractRunner`; overrides `match` and `run`; slot `prep`; static `findBrowser`.
- **Dependencies:** KRunner headers, forward-declared `Browser`.
- **Integration role:** Contract surface consumed by plugin loader and KRunner runtime.
- **Risks:** Includes `<QMimeData>` but no usage shown; likely stale include.
- **Study notes:** `m_browser` ownership via `std::unique_ptr` keeps backend lifetime tied to runner.

## `sources/desktop/plasma-workspace/runners/bookmarks/bookmarksrunner_defs.h`
- **Purpose:** Legacy/shared macro definitions.
- **Important symbols/config:** `#define kdbg_code 1207`.
- **Dependencies:** None direct.
- **Integration role:** Included by logging-related sources, though modern logging uses category macros.
- **Risks:** Macro appears obsolete in current code path; dead compatibility artifact risk.
- **Study notes:** Verify whether any external tooling still expects `kdbg_code`.

## `sources/desktop/plasma-workspace/runners/bookmarks/favicon.cpp`
- **Purpose:** Base favicon object initialization.
- **Important symbols/config:** Default icon from theme: `"bookmarks"`.
- **Dependencies:** Qt `QObject`, `QIcon`.
- **Integration role:** Provides fallback visual identity for bookmark results when per-site icon unavailable.
- **Risks:** Theme icon availability determines fallback quality.
- **Study notes:** Minimal implementation; behavior is mostly in subclasses.

## `sources/desktop/plasma-workspace/runners/bookmarks/favicon.h`
- **Purpose:** Declares abstract favicon provider API and fallback implementation.
- **Important symbols/config:**  
  - Pure virtual `iconFor(const QString &url)`.  
  - Virtual slots `prepare()`/`teardown()` for backend lifecycle hooks.  
  - `FallbackFavicon` always returns default icon.
- **Dependencies:** Qt object model/signals-slots.
- **Integration role:** Pluggable favicon strategy used by different browser DB readers.
- **Risks:** URL string API (not `QUrl`) pushes normalization responsibility to callers.
- **Study notes:** Slot hooks align with runner `prepare`/`teardown` flow.

## `sources/desktop/plasma-workspace/runners/bookmarks/faviconfromblob.cpp`
- **Purpose:** Fetches favicon blobs from browser SQLite DBs and materializes them into cache files for `QIcon`.
- **Important symbols/config:**  
  - Factory methods: `chrome()`, `firefox()`, `falkon()` with browser-specific SQL and blob column names.  
  - Chrome SQL branches based on existence of `favicon_bitmaps` table.  
  - Per-profile cache dirs under `QStandardPaths::GenericCacheLocation` and cleanup via `removeRecursively()`.  
  - Cache key: `qChecksum(url.toLatin1())`.
- **Dependencies:** `FetchSqlite`, Qt file/dir/sql APIs, logging category `RUNNER_BOOKMARKS`.
- **Integration role:** Supplies rich per-bookmark icons to improve runner result UX.
- **Risks:**  
  - Cache directory is fully deleted at construct/destruct; can be I/O heavy and wipes warm cache each lifecycle.  
  - `qChecksum` collisions are possible (small risk, wrong icon reuse).  
  - If DB schema changes, hardcoded SQL may fail silently (default icon fallback hides errors).
- **Study notes:** Good example of cross-browser schema adaptation; investigate whether in-memory pixmap cache would be cheaper than file churn.

## `sources/desktop/plasma-workspace/runners/bookmarks/faviconfromblob.h`
- **Purpose:** Declares blob-backed favicon provider.
- **Important symbols/config:** Holds SQL query string, blob column name, cache dir, and `FetchSqlite` instance; overrides `prepare`, `teardown`, `iconFor`.
- **Dependencies:** `Favicon`, `FetchSqlite`, Qt `QIcon`.
- **Integration role:** Browser-profile-specific favicon backend constructed by browser handlers.
- **Risks:** Tight coupling to SQL query semantics passed at construction.
- **Study notes:** Constructor-level dependency injection makes backend testable if mock `FetchSqlite` is introduced.

## `sources/desktop/plasma-workspace/runners/bookmarks/fetchsqlite.cpp`
- **Purpose:** Thin SQLite access utility with per-thread connection handling.
- **Important symbols/config:**  
  - `openDbConnection()` names connections as `databaseFile-threadId`; reuses if present.  
  - `teardown()` removes all connections prefixed by `databaseFile-`.  
  - `query(sql, bindObjects)` executes prepared statement and returns rows as `QVariantMap` list.  
  - `tables()` exposes DB schema table names.
- **Dependencies:** Qt SQL module, thread id from C++ stdlib, logging category.
- **Integration role:** Shared DB abstraction for bookmark and favicon retrieval across browser backends.
- **Risks:**  
  - Error handling is mostly silent (commented debug), so failures degrade quietly.  
  - `QSqlDatabase::removeDatabase` safety depends on no live query objects at call time; lifecycle correctness is important.  
  - Declared overload `query(const QString &sql)` exists in header but not shown in implementation.
- **Study notes:** Connection reuse strategy is important for performance and thread correctness in async runner contexts.

## `sources/desktop/plasma-workspace/runners/bookmarks/fetchsqlite.h`
- **Purpose:** Interface for SQLite helper object.
- **Important symbols/config:** APIs `prepare`, `teardown`, `query` (with/without bind map), `tables`; immutable `m_databaseFile`.
- **Dependencies:** Qt core/sql types.
- **Integration role:** Central dependency for all database-backed bookmark/favicon operations.
- **Risks:** If no-bind `query(const QString&)` is truly missing in compiled units, potential link-time issue when used.
- **Study notes:** `prepare()` currently no-op; extension point for future pre-open or copy-to-temp logic.

## `sources/desktop/plasma-workspace/runners/bookmarks/plasma-runner-bookmarks.json`
- **Purpose:** Plugin metadata manifest for KRunner discovery, naming, i18n display strings, and behavior flags.
- **Important symbols/config:**  
  - `KPlugin` block: `Name`, `Description`, `Icon`, `License`, `EnabledByDefault`, authors and many translations.  
  - `X-Plasma-Runner-Unique-Results: true`.  
  - `X-Plasma-Runner-Weak-Results: true`.
- **Dependencies:** KDE plugin metadata loader and translation framework.
- **Integration role:** Runtime identity and capability declaration consumed by Plasma/KRunner.
- **Risks:** Localized trigger term in code depends on i18n correctness; manifest translation drift can hurt UX discoverability.
- **Study notes:** Flags suggest runner yields non-authoritative matches and deduplication should occur at framework level.

