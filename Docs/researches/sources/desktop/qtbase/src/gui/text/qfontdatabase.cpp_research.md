# Research: sources/desktop/qtbase/src/gui/text/qfontdatabase.cpp

Source group: `group-014396-5980a2fee4ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/text/qfont.cpp`
- **Purpose:** Core implementation of `QFont`, `QFontInfo`, `QFont::Tag`, font serialization, and the thread-local `QFontCache` lifecycle/eviction logic.
- **Important symbols/configuration:** `QFontDef::exactMatch()`, `qt_defaultDpis()/qt_defaultDpi*()`, legacy↔OpenType weight conversion (`qt_legacyToOpenTypeWeight`, `qt_openTypeToLegacyWeight`), copy-on-write paths (`detach()`, `detachButKeepEngineData()`), resolve mask merge (`QFontPrivate::resolve`), feature/variable-axis APIs, `QFont::toString()/fromString()`, stream operators with `QDataStream` version gates, `QFontCache::decreaseCache()` heuristics, `QFONTCACHE_DECREASE_TRIGGER_LIMIT`, `QFONTCACHE_MIN_COST`.
- **Dependencies:** Uses `QFontDatabasePrivate::load()` for engine resolution, `QFontEngine`/`QFontEngineMulti` behavior, `QGuiApplicationPrivate` screen DPI state, thread-local cache via `QThreadStorage`, and global font DB mutex (`qt_fontdatabase_mutex()`).
- **Integration role:** This is the operational layer between public font API calls and backend font matching/engine loading; it normalizes user requests, preserves ABI compatibility (streaming + legacy weights), and governs runtime cache memory/perf.
- **Risks:** `QFont::operator<` is intentionally reversed (commented in code), which is surprising and easy to misuse; serialization is highly version-sensitive and can silently drop precision/fields on older stream versions; cache refcount correctness is critical (multi-engine cleanup loops are complex); style-name matching can override weight/style expectations.
- **Study notes:** Follow the mutation paths that keep engine data vs full detach (underline/kerning/spacing vs structural font-def changes); understand when `Script_Common` is forced; review variable axis + feature resolve-mask semantics because “unset” can still mark the property as resolved.

## `sources/desktop/qtbase/src/gui/text/qfont.h`
- **Purpose:** Public `QFont` API contract (properties, enums, feature/variable-axis controls, serialization/debug hooks, substitution/fallback-facing calls).
- **Important symbols/configuration:** Enums (`StyleHint`, `StyleStrategy`, `HintingPreference`, `Weight`, `Stretch`, `ResolveProperties`), `QFont::Tag` strongly-typed 4-char OpenType tag helper, `resolve_mask`, deprecated Qt5 weight compatibility methods.
- **Dependencies:** Declares friendship with rendering/text internals (`QPainter`, `QTextEngine`, `QFontEngine`, metrics/info classes) and stream/debug operators behind feature macros.
- **Integration role:** Defines the stable API and bitmask semantics consumed by `qfont.cpp` and matching/caching layers; exposes advanced shaping controls while preserving old API compatibility.
- **Risks:** `ResolveProperties` bit behavior is subtle; callers can accidentally lock in partial properties. `Tag` accepts only 4-byte tags; runtime conversions can fail. Deprecated weight APIs may cause mismatched expectations in mixed Qt5/Qt6 code.
- **Study notes:** Map each setter to its resolve bit and to whether runtime implementation does full detach or lightweight detach (important for performance reasoning).

## `sources/desktop/qtbase/src/gui/text/qfont_p.h`
- **Purpose:** Internal font data structures and cache APIs (`QFontDef`, `QFontPrivate`, `QFontEngineData`, `QFontCache`).
- **Important symbols/configuration:** `QFontDef` bitfield layout (weight/stretch/style/hinting/fixedPitch flags), hashing/comparison operators, weight bounds (`QFONT_WEIGHT_MIN/MAX`), `QFontPrivate::EngineQueryOption`, `QFontCache::Key` including `multi` and script.
- **Dependencies:** Pulls in private database/types (`qfontdatabase_p.h`, `qfixed_p.h`) and engine abstractions used by cache and matching.
- **Integration role:** Serves as the shared internal ABI among font request normalization, engine lookup, and cache storage; defines what is part of cache keys and equality.
- **Risks:** Bitfield ordering/comments indicate register-packing sensitivity; changing fields affects hashing/equality and cache correctness. `QFontDef::operator<` and map ordering include non-obvious variable-axis ordering behavior.
- **Study notes:** Treat this as the source of truth for cache-key identity; compare `operator==`, `operator<`, and `qHash()` together to understand lookup behavior and possible collisions/misses.

## `sources/desktop/qtbase/src/gui/text/qfontdatabase.cpp`
- **Purpose:** Font database population, matching, fallback selection, application font registration, and `QFontEngine` creation pipeline.
- **Important symbols/configuration:** Logging categories (`lcFontDb`, `lcFontMatch`), script mapping (`qt_script_for_writing_system`, `qt_writing_system_for_script`), name parsing (`parseFontName`), matching passes (`match`, `bestFoundry`, `findFont`), fallback cache (`fallbacksForFamily`), DB invalidation/repoulation (`ensureFontDatabase`, `invalidate`), app fallback/emoji APIs, `QRecursiveMutex` global guard.
- **Dependencies:** Platform abstraction via `QPlatformIntegration`/`QPlatformFontDatabase`; uses `QFontCache` for engine reuse; interacts with `QGuiApplicationPrivate` for lifecycle/theme/system defaults.
- **Integration role:** Central resolver from `QFontDef` request to concrete engine(s), including multi-font fallback composition and script-aware behavior.
- **Risks:** Matching heuristics are complex and order-dependent (family pass, alias pass, NoFontMerging pass, fallback pass); script handling has special cases (`Script_Emoji`, Latin/Common collapsing); cache invalidation must happen on app-font/fallback changes to avoid stale results.
- **Study notes:** Trace `QFontDatabasePrivate::load()` → `findFont()` → `loadEngine()` path first; then study fallback list construction (`request.fallBackFamilies`, app-defined fallback families, platform fallbacks) since that drives real-world missing-glyph behavior.

## `sources/desktop/qtbase/src/gui/text/qfontdatabase.h`
- **Purpose:** Public static query/control surface for installed/application fonts and fallback management.
- **Important symbols/configuration:** `WritingSystem`, `SystemFont`, static APIs for families/styles/sizes/scalability traits, app font add/remove, script fallback families, emoji fallback families.
- **Dependencies:** Uses `QFont`/`QFontInfo` as data carriers; implementation is delegated to `QFontDatabasePrivate` + platform backend.
- **Integration role:** User-facing discovery and override API for font selection behavior; bridges app-level policy (fallback/emoji families) into backend matching.
- **Risks:** Entirely static API means global/shared behavior; fallback mutations affect whole process state and may invalidate caches frequently.
- **Study notes:** Pair each public API with corresponding private handler in `qfontdatabase.cpp` to understand which calls trigger cache flushes and DB invalidation.

## `sources/desktop/qtbase/src/gui/text/qfontdatabase_p.h`
- **Purpose:** Internal model of the font database hierarchy and matching interfaces.
- **Important symbols/configuration:** Hierarchy structs (`QtFontFamily` → `QtFontFoundry` → `QtFontStyle` → `QtFontSize`), `QtFontFallbacksCacheKey` + `qHash`, `ExtendedScript` (adds `Script_Emoji`), `QFontDatabasePrivate` singleton state (`families`, `applicationFonts`, fallback caches).
- **Dependencies:** Tied to Qt Core containers/caches and internal/private API macros; consumed heavily by `qfontdatabase.cpp` and `qfont.cpp`.
- **Integration role:** Defines in-memory schema and internal APIs used for population, matching, fallback caching, and app-font bookkeeping.
- **Risks:** Manual memory management (`malloc/realloc/free` in related impl) plus pointer-based containers increase lifetime/error sensitivity; extending scripts/enums requires careful consistency with mapping and cache keys.
- **Study notes:** Understand this header before reading matching code; it clarifies why matching functions pass around `QtFontDesc`, blacklists, and `ExtendedScript` rather than only public enums.

