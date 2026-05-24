# Research: sources/desktop/plasma-workspace/runners/bookmarks/browsers/chromefindprofile.cpp

Source group: `group-013117-4a490f7ff31f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `browser.h`
- **Purpose:** Defines the abstract browser adapter interface for the bookmarks runner (`match`, optional `prepare`/`teardown`) plus shared helpers for cache refresh and Chromium-style bookmark JSON parsing.
- **Important symbols/config:** `Browser::CacheResult` (`Error/Copied/Unchanged`), `updateCacheFile(source, cache)`, `readChromeFormatBookmarks(path)`, private recursive `parseFolder(...)`.
- **Dependencies:** Qt file/time/json types (`QFileInfo`, `QFile`, `QJsonDocument/Object/Array`), `BookmarkMatch`.
- **Integration role:** Base class used by concrete browser implementations (Chrome/Falkon/Firefox/Konqueror/Opera) to standardize lifecycle and matching behavior.
- **Risks:** `updateCacheFile` removes old cache before copy, so failed copy can leave no cache; bookmark parsing assumes Chromium schema (`roots` + `children` + `type`), silently returns empty on format/read issues.
- **Study notes:** Shared helper centralizes Chromium JSON flattening, reducing duplicated parsing logic across Chromium-like browsers.

## `chrome.cpp`
- **Purpose:** Implements Chrome-family bookmark provider with per-profile bookmark loading, favicon cache management, and live invalidation via file watching.
- **Important symbols/config:** Internal `ProfileBookmarks` holder, `Chrome::prepare()`, overloaded `match(...)`, `m_dirty` flag, `KDirWatch` `created` signal to trigger reload.
- **Dependencies:** `FindProfile` for profile discovery, `Profile`/`Favicon`, `Browser` helper methods, Qt JSON types, `KDirWatch`, logging category `RUNNER_BOOKMARKS`.
- **Integration role:** Supplies bookmark matches from all discovered Chromium profiles, constructing `BookmarkMatch(icon, term, title, url)` per entry.
- **Risks:** Watcher only reacts to `created` (not clearly `changed/deleted`), so updates may be missed depending on write pattern; favicon cache update failures are ignored beyond return value.
- **Study notes:** Lifecycle pattern is “lazy refresh”: constructor discovers profiles; actual bookmark JSON load happens in `prepare()` (or first `match` after dirty).

## `chrome.h`
- **Purpose:** Declares `Chrome` adapter class combining `QObject` and `Browser`.
- **Important symbols/config:** ctor takes `std::unique_ptr<FindProfile>`, slots `prepare()`/`teardown()`, member state for profiles, watcher, dirty bit.
- **Dependencies:** `browser.h`, `findprofile.h`, `KDirWatch`, Qt meta-object (`Q_OBJECT`).
- **Integration role:** Interface boundary used by runner code to instantiate Chromium provider with pluggable profile-finder strategy.
- **Risks:** Declares private `parseFolder(...)` not implemented in shown `.cpp` (likely stale declaration); `addEveryThing` naming typo appears in API and propagates.
- **Study notes:** The profile-finder injection enables reuse for Chrome/Chromium/derivatives without changing matcher logic.

## `chromefindprofile.cpp`
- **Purpose:** Implements discovery of Chrome-like profiles by reading Chromium `Local State`.
- **Important symbols/config:** Config root `%HOME/.config/<applicationName>`, reads `Local State`, walks JSON path `profile.info_cache`, builds `Profile(bookmarksPath, profileName, FaviconFromBlob::chrome(profilePath))`.
- **Dependencies:** Qt file/json/variant APIs, `Profile` model, `FaviconFromBlob`.
- **Integration role:** Feeds `Chrome` with all available profile bookmark file paths plus favicon backend instances.
- **Risks:** Assumes specific JSON structure; if missing/changed, returns no profiles; uses `QVariantMap` conversion (looser typing, potential subtle type issues).
- **Study notes:** `applicationName` parameter is the key extension point for Chromium-brand variants.

## `chromefindprofile.h`
- **Purpose:** Declares `FindChromeProfile`, a concrete `FindProfile` strategy.
- **Important symbols/config:** ctor `(applicationName, homeDirectory = QDir::homePath())`, override `find()`.
- **Dependencies:** `FindProfile` interface, Qt path utilities.
- **Integration role:** Decouples profile path discovery from matching logic.
- **Risks:** Hardcodes config-layout assumptions to `~/.config/<app>`.
- **Study notes:** Good seam for tests/mocking by overriding `homeDirectory`.

## `falkon.cpp`
- **Purpose:** Implements Falkon bookmark provider using Chromium-like JSON bookmarks plus blob-based favicon retrieval.
- **Important symbols/config:** `getStartupProfileDir()` reads `falkon/profiles/profiles.ini` key `Profiles/startProfile`; `prepare()` loads `<profile>/bookmarks.json`.
- **Dependencies:** KDE config (`KSharedConfig`, `KConfigGroup`), `QStandardPaths`, `Browser::readChromeFormatBookmarks`, `FaviconFromBlob::falkon`.
- **Integration role:** Adds Falkon bookmark source to common runner pipeline with same `BookmarkMatch` behavior.
- **Risks:** If `profiles.ini` or key format changes, provider may resolve wrong/empty profile; no explicit error logging on empty bookmark load.
- **Study notes:** Reuses Chromium parser, indicating Falkon bookmark file compatibility in this path.

## `falkon.h`
- **Purpose:** Declares `Falkon` browser adapter.
- **Important symbols/config:** members `m_falkonBookmarkEntries`, `m_startupProfile`, `m_favicon`; slots `prepare`/`teardown`.
- **Dependencies:** `browser.h`, `Favicon`.
- **Integration role:** QObject-based plugin component consumable by runner framework.
- **Risks:** Runtime correctness depends on `getStartupProfileDir()` behavior and profile config validity.
- **Study notes:** Minimal stateful adapter; bookmarks are cached in-memory between prepare/match calls.

## `findprofile.h`
- **Purpose:** Defines profile abstraction (`Profile`) and discovery interface (`FindProfile`) for Chromium-like browsers.
- **Important symbols/config:** `Profile` stores bookmark path/name/favicon and derives:
  - favicon source DB path: `path.chopped(9) + "Favicons"` (assumes bookmark file ends with `"Bookmarks"`),
  - cache file path under `QStandardPaths::GenericCacheLocation/bookmarksrunner/KRunner-Chrome-Favicons-<name>.sqlite`.
- **Dependencies:** Qt containers/paths, `QSharedPointer`, `Favicon`.
- **Integration role:** Shared contract between `FindChromeProfile` and `Chrome`.
- **Risks:** `chopped(9)` is fragile if filename is not exactly `"Bookmarks"`; cache filename keyed only by profile name may collide across app variants.
- **Study notes:** Takes `unique_ptr<Favicon>` but stores as `QSharedPointer`, enabling copyable `Profile` objects with shared favicon backend.

## `firefox.cpp`
- **Purpose:** Implements Firefox bookmark provider via SQLite queries on cached copies of `places.sqlite` and `favicons.sqlite`.
- **Important symbols/config:** profile selection from `profiles.ini` with fallback logic (`Profile*` groups, `Install*` groups, `Default=1`), DB cache files in generic cache, SQL query with optional `LIKE :term`.
- **Dependencies:** `QSqlDatabase` driver availability (`QSQLITE`), KDE `KConfig`, `FetchSqlite`, `FaviconFromBlob::firefox`, Qt regex/paths/files.
- **Integration role:** Provides Firefox bookmark matches and favicon resolution, including deduplication of repeated URL rows.
- **Risks:** Multiple profile heuristics may still miss edge cases; cache file deletion in destructor may race if reused elsewhere; query is full scan when filtering broad terms.
- **Study notes:** Dedup logic keeps per-URL titles and upgrades empty-title entries when possible; intentionally filters `place:` URLs and empty URLs.

## `firefox.h`
- **Purpose:** Declares `Firefox` adapter and its cache/database state.
- **Important symbols/config:** source DB members (`m_dbFile`, `m_dbFile_fav`), immutable cache paths, `m_favicon`, `m_fetchsqlite`.
- **Dependencies:** `browser.h`, Qt SQL, `FetchSqlite`, `Favicon`.
- **Integration role:** Lifecycle-managed provider (`prepare/match/teardown`) in runner execution.
- **Risks:** Requires SQLite driver at runtime; otherwise provider is effectively inert.
- **Study notes:** Cache path constants make behavior predictable across runs.

## `konqueror.cpp`
- **Purpose:** Implements Konqueror bookmark provider by traversing KDE bookmark tree (`bookmarks.xml`) and resolving icons via KIO favicon facilities.
- **Important symbols/config:** `KDEFavicon::iconFor(url)` uses `KIO::favIconForUrl`; traversal uses iterative DFS-like stack over `KBookmarkGroup`.
- **Dependencies:** `KBookmarkManager`, `KIO/Global`, Qt stack/icon/url, `Favicon` base.
- **Integration role:** Bridges KDE-native bookmarks to runner matches without SQL/JSON parsing.
- **Risks:** Manual traversal logic is complex and easy to regress; commented-out context validity checks suggest historical cancellation handling gaps.
- **Study notes:** Unlike other adapters, it reads live bookmark tree through KDE APIs rather than snapshot files.

## `konqueror.h`
- **Purpose:** Declares Konqueror adapter and KDE-specific favicon implementation.
- **Important symbols/config:** `KDEFavicon` subclass of `Favicon`; `Konqueror` holds raw `KBookmarkManager*` (QObject-parent owned) and `std::unique_ptr<Favicon>`.
- **Dependencies:** `browser.h`, `favicon.h`, KDE bookmark classes.
- **Integration role:** Provides KDE bookmark backend implementation for the shared browser interface.
- **Risks:** Raw pointer lifetime relies on QObject parenting correctness; `teardown()` is a no-op by design.
- **Study notes:** Lightweight header; most behavior concentrated in traversal logic in `.cpp`.

## `opera.cpp`
- **Purpose:** Implements legacy Opera (`bookmarks.adr`) parser and matcher.
- **Important symbols/config:** Reads `~/.opera/bookmarks.adr`, splits entries by blank lines, parses `NAME`, `URL`, `DESCRIPTION` for `#URL` blocks.
- **Dependencies:** Qt file/string utilities, fallback favicon implementation.
- **Integration role:** Adds support for older Opera bookmark format into runner results.
- **Risks:** Hardcoded legacy path/format likely obsolete for modern Opera; format-check warning is non-fatal so parsing may silently degrade.
- **Study notes:** Parsing is line-oriented and tolerant but not schema-validated.

## `opera.h`
- **Purpose:** Declares Opera adapter with in-memory parsed entry cache.
- **Important symbols/config:** `QStringList m_operaBookmarkEntries`, lifecycle methods `prepare/teardown`, `m_favicon`.
- **Dependencies:** `browser.h`, `Favicon`.
- **Integration role:** Simple file-backed provider conforming to common `Browser` interface.
- **Risks:** Depends entirely on presence of old `.adr` source file.
- **Study notes:** Minimal state and straightforward lifecycle compared with Chrome/Firefox adapters.

