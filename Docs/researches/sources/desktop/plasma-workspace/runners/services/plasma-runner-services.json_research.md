# Research: sources/desktop/plasma-workspace/runners/services/plasma-runner-services.json

Source group: `group-013126-a0e3e7eeb820`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/runners/services/CMakeLists.txt`
- **Purpose:** Builds and installs the `krunner_services` KRunner plugin for Plasma workspace.
- **Important config/symbols:** `TRANSLATION_DOMAIN` is set to `plasma_runner_services`; plugin installed under `kf6/krunner`; logging category `org.kde.plasma.runner.services` exported via `debug.h`.
- **Dependencies:** Links against `KF6::CoreAddons`, `KIOGui`, `I18n`, `JobWidgets`, `Runner`, `Service`, and `Plasma::Activities`.
- **Integration role:** Defines build-time wiring for runtime runner behavior and logging visibility.
- **Risks:** Missing/changed KF6 target names or install namespace breaks plugin discovery/load; logging category mismatch can hide diagnostics.
- **Study notes:** Confirm `autotests` coverage when `BUILD_TESTING=ON`, and verify plugin metadata filename matches `K_PLUGIN_CLASS_WITH_JSON` usage.

### FILE: `sources/desktop/plasma-workspace/runners/services/Messages.sh`
- **Purpose:** Extracts translatable strings from `*.cpp` into `plasma_runner_services.pot`.
- **Important config/symbols:** Uses `$XGETTEXT`; output path depends on `$podir`.
- **Dependencies:** KDE translation tooling environment variables.
- **Integration role:** Feeds localization pipeline for runner UI text.
- **Risks:** Only scans `.cpp` files; user-facing strings in JSON/other files rely on separate localization mechanisms.
- **Study notes:** Ensure CI/release tooling runs this script or equivalent extraction target.

### FILE: `sources/desktop/plasma-workspace/runners/services/bitap.h`
- **Purpose:** Header-only fuzzy matcher implementing Bitap-like approximate matching plus normalized scoring.
- **Important symbols/configuration:** `Bitap::Match { size, distance }`, `bitap(...)`, `score(...)`, logging category `org.kde.plasma.runner.services.bitap`; `maxMaskBits = 64`; allowed edits constrained by `hammingDistance`.
- **Dependencies:** Qt (`QStringView`, `QLoggingCategory`, `QDebug`) and STL (`bitset`, `array`, `optional`, `vector`).
- **Integration role:** Core fuzzy primitive used by service scoring logic to reward close/ordered matches.
- **Risks:**  
  - Pattern length hard limit (`< 63`) due bit-mask width.  
  - `PatternMask` uses `std::numeric_limits<char16_t>::max()` as array size, which is likely one element short for full 16-bit codepoint range.  
  - UTF-16 code unit behavior may be imperfect for grapheme-level matching.  
  - Thread-local mask is mutable shared state per thread; correctness depends on careful per-call reinitialization.
- **Study notes:** Validate Unicode edge cases and confirm mask array sizing assumptions; benchmark vs. simpler fuzzy methods for real launcher datasets.

### FILE: `sources/desktop/plasma-workspace/runners/services/levenshtein.h`
- **Purpose:** Header-only Levenshtein edit-distance and normalized score helper.
- **Important symbols/configuration:** `distance(name, query)` with rolling two-row DP; `score(name, distance)` maps to `[0,1]`.
- **Dependencies:** Qt string views and STL vectors.
- **Integration role:** Secondary signal combined with Bitap score for ranking robustness.
- **Risks:**  
  - O(n*m) cost per comparison (can add up over many services/keywords).  
  - Score normalization uses `name.size()`; comments reference pattern/query length, so semantics may be easy to misread.
- **Study notes:** Check whether normalization choice intentionally favors shorter service labels and whether caching could reduce repeated DP cost.

### FILE: `sources/desktop/plasma-workspace/runners/services/plasma-runner-services.json`
- **Purpose:** KPlugin metadata for the runner (“Applications”) including localized display strings.
- **Important symbols/configuration:** `EnabledByDefault: true`, icon `applications-other`, license `LGPL`, `X-Plasma-Runner-Unique-Results: true`, localized `Name`/`Description`/author fields.
- **Dependencies:** KDE plugin metadata loader and translation infrastructure.
- **Integration role:** Controls plugin identity, discoverability, and UI presentation in KRunner/Plasma.
- **Risks:** Metadata/schema drift can cause plugin not loading or mislabeling; large translation blocks are high-maintenance and prone to inconsistency.
- **Study notes:** Verify `Unique-Results` behavior aligns with dedup logic in code (`m_seen` by exec/action exec).

### FILE: `sources/desktop/plasma-workspace/runners/services/servicerunner.cpp`
- **Purpose:** Main runner implementation: collects services, fuzzy-matches query, ranks matches, supports category/action matches, launches selected result.
- **Important symbols/configuration:**  
  - `ServiceFinder` orchestrates matching phases: `matchNameKeywordAndGenericName()`, `matchCategories()`, `matchJumpListActions()`.  
  - Scoring structures: `Score`, `ScoreCard`, `WeightedScoreCard`.  
  - Weighted fields: name (100), untranslatedName (75), genericName (50), keywords (25).  
  - Heuristic boosts: starts-with, perfect match, full-length match.  
  - `maxDistance = 1` for Bitap fuzziness.
- **Dependencies:** Qt core types, KRunner, KService/KApplicationTrader/KSycoca, KIO launcher and desktop exec parser, Plasma Activities, i18n, plus local `bitap.h` and `levenshtein.h`.
- **Integration role:** Runtime bridge from KRunner query to desktop service discovery, scoring, and process launch.
- **Risks:**  
  - Heuristic constants are magic-number-heavy; ranking regressions likely when tuning.  
  - Dedup by `exec()` can hide distinct desktop entries sharing command lines.  
  - `run()` uses `Q_ASSERT` before dereferencing found action iterator; in release builds, missing action metadata could become undefined behavior path.  
  - Strict keyword matching (`startsWith && completeMatch`) may drop useful fuzzy hits.  
  - Query tokenization is space-split only; no quoting/advanced parsing.
- **Study notes:** Good candidate for ranking regression tests and corpus-based evaluation; inspect bug references (`469769`, `455436`) for expected behavior constraints.

### FILE: `sources/desktop/plasma-workspace/runners/services/servicerunner.h`
- **Purpose:** Declares `ServiceRunner` as `KRunner::AbstractRunner` subclass.
- **Important symbols/configuration:** overrides `match`, `run`, `init`; state fields `m_services` cache and `m_matching` guard.
- **Dependencies:** `KRunner/AbstractRunner`, `KService`.
- **Integration role:** Public class contract loaded by KDE plugin system.
- **Risks:** Declares protected `setupMatch(...)` but matching setup is currently implemented inside `ServiceFinder` in `.cpp`; this looks like legacy API surface and can confuse maintainers.
- **Study notes:** Consider removing or implementing the header-declared `setupMatch` for interface clarity.

