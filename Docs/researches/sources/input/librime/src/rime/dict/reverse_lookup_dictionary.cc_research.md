# Research: sources/input/librime/src/rime/dict/reverse_lookup_dictionary.cc

Source group: `group-022709-cb622b403258`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/src/rime/dict/corrector.cc`
- **Purpose:** Implements correction strategies for input code matching: symbol-deletion based edit-distance search and keyboard-neighbor search.
- **Key symbols/config:** `keyboard_map`, `DFSCollect`, `SymDeleteCollector::Collect`, `EditDistanceCorrector::{ToleranceSearch, LevenshteinDistance, RestrictedDistance, Build}`, `NearSearchCorrector::ToleranceSearch`, `CorrectorComponent::Create`.
- **Dependencies:** `Prism` trie traversal/spelling map, `Spelling`/`Script`, `Service`/`ResourceResolver`, schema ticket wiring.
- **Integration role:** Optional correction layer in dict pipeline; currently `CorrectorComponent::Create()` is hardcoded to return `NearSearchCorrector` (`EditDistanceCorrector` path is disabled by `#if 0`).
- **Risks:** `RestrictedDistance` returns `uint8_t` cast into `size_t` typedef path (possible truncation); near-search mutates `key.c_str()` via `const_cast` (unsafe style); queue progression in near-search is non-obvious and easy to regress.
- **Study notes:** Compare disabled ED path with active near-search behavior before enabling correction in production.

## `sources/input/librime/src/rime/dict/corrector.h`
- **Purpose:** Declares correction abstractions and concrete correctors.
- **Key symbols/config:** `Corrector` interface, `CorrectorComponent`, `CorrectorComponent::Unified` combiner, `corrector::Correction`, `corrector::Corrections::Alter`, `EditDistanceCorrector`, `NearSearchCorrector`.
- **Dependencies:** `Prism`, `Syllabary/Script` algebra structures, component factory system (`Class<...>::Component`).
- **Integration role:** Plug-in point registered as `"corrector"` and consumed by higher translator/dictionary logic.
- **Risks:** `Corrections::Alter` keeps only min distance per syllable id; tie-breaking beyond distance is not represented.
- **Study notes:** `EditDistanceCorrector` inherits `Prism`, so correction model is stored/loadable like a prism artifact.

## `sources/input/librime/src/rime/dict/db.cc`
- **Purpose:** Base DB utilities: prefix matching, resolver-backed DB file path, generic DB file existence/removal/metadata creation.
- **Key symbols/config:** `DbAccessor::MatchesPrefix`, `DbComponentBase::DbFilePath`, `Db::{Exists, Remove, CreateMetadata}`.
- **Dependencies:** `boost::starts_with`, `std::filesystem`, `Service` resource resolver.
- **Integration role:** Common lifecycle scaffolding shared by `TextDb`, `LevelDb`, and user/table db wrappers.
- **Risks:** `Remove()` refuses when loaded; callers must enforce close-order.
- **Study notes:** Metadata baseline includes `/db_name` and `/rime_version`.

## `sources/input/librime/src/rime/dict/db.h`
- **Purpose:** Core DB abstractions for access, lifecycle, metadata, CRUD, and optional transaction/recovery capabilities.
- **Key symbols/config:** `DbAccessor`, `Db`, `Transactional`, `Recoverable`, `DbComponentBase`, template `DbComponent<DbClass>`.
- **Dependencies:** Rime component framework and path/resource abstractions.
- **Integration role:** Canonical interface all DB backends implement; factories derive from `Db::Component`.
- **Risks:** `Db` state flags (`loaded_`, `readonly_`, `disabled_`) are manual and backend-dependent; misuse can desync behavior.
- **Study notes:** `disable()/enable()` is used by recovery tasks to gate usage during repair.

## `sources/input/librime/src/rime/dict/db_pool.h`
- **Purpose:** Declares reusable pooled DB holder keyed by DB name.
- **Key symbols/config:** `DbPool<T>::GetDb`, `resource_resolver_`, `db_pool_` (`weak<T>` map).
- **Dependencies:** `ResourceResolver`, smart-pointer helpers (`an`, `the`, `weak`).
- **Integration role:** Shared object reuse across components (e.g., reverse DB component).
- **Risks:** No synchronization primitives; thread-safety depends on external usage model.
- **Study notes:** Designed to avoid repeated open/create of same DB object.

## `sources/input/librime/src/rime/dict/db_pool_impl.h`
- **Purpose:** Template implementation for `DbPool`.
- **Key symbols/config:** `DbPool<T>::DbPool`, `DbPool<T>::GetDb`.
- **Dependencies:** resolver path resolution + `New<T>(file_path)` constructor convention.
- **Integration role:** Lazy-instantiates DB object when weak pointer expired.
- **Risks:** Implicit assumption `T` constructor accepts only `path`.
- **Study notes:** Keeps object identity stable within component lifetime while strong refs exist.

## `sources/input/librime/src/rime/dict/db_utils.cc`
- **Purpose:** Generic source/sink transfer utilities and DB adapters.
- **Key symbols/config:** `Source::Dump`, `DbSink::{MetaPut, Put}`, `DbSource::{MetaGet, Get}`.
- **Dependencies:** `Db` query/update interfaces, accessor iteration.
- **Integration role:** Powers snapshot import/export and text serialization flows.
- **Risks:** No transactional boundary in `Dump`; partial writes possible on failure.
- **Study notes:** Metadata is copied before normal entries.

## `sources/input/librime/src/rime/dict/db_utils.h`
- **Purpose:** Declares abstract `Sink`/`Source` protocols and DB-backed implementations.
- **Key symbols/config:** stream-like operators `Sink::operator<<`, `Source::operator>>`, `DbSink`, `DbSource`.
- **Dependencies:** polymorphic DB interfaces.
- **Integration role:** Decouples storage transport from concrete file/DB format.
- **Risks:** Raw `Db*` ownership is external; no null-guard beyond per-call checks.
- **Study notes:** Operator overloads are convenience wrappers around `Dump()`.

## `sources/input/librime/src/rime/dict/dict_compiler.cc`
- **Purpose:** Main dictionary build pipeline: parse dict settings, collect entries, build table(s), reverse DB, and prism.
- **Key symbols/config:** `DictCompiler::Compile`, `BuildTable`, `BuildReverseDb`, `BuildPrism`, checksum helpers, options `kRebuild*`, schema `speller/algebra`.
- **Dependencies:** `DictSettings`, `EntryCollector`, `Table`, `Prism`, `ReverseDb`, `Projection` algebra, `PresetVocabulary`, resource resolvers.
- **Integration role:** Produces deployed binary artifacts (`.table.bin`, `.reverse.bin`, `.prism.bin`) and optional dumps.
- **Risks:** Multiple conditional rebuild paths can hide stale artifacts if checksums/inputs are mis-specified; several failure paths only log+continue for packs.
- **Study notes:** Corrector build block exists but is disabled (`#if 0`), mirroring runtime correction disablement.

## `sources/input/librime/src/rime/dict/dict_compiler.h`
- **Purpose:** Declares compiler interface and build option flags.
- **Key symbols/config:** `DictCompiler::Options`, `Compile`, `set_options`, internal build helpers.
- **Dependencies:** dictionary parts (`Table`, `Prism`, `ReverseDb`, `EntryCollector`, `DictSettings`).
- **Integration role:** orchestrator class invoked by deploy/build stage.
- **Risks:** Holds references (`dict_name_`, `packs_`) to external dictionary-owned data; lifetime coupling matters.
- **Study notes:** Keeps `correction_` field though correction build path is currently disabled.

## `sources/input/librime/src/rime/dict/dict_module.cc`
- **Purpose:** Module initialization registering dict-related components into global registry.
- **Key symbols/config:** `rime_dict_initialize`, registrations: `"tabledb"`, `"stabledb"`, `"plain_userdb"`, `"userdb"`, `"corrector"`, `"dictionary"`, `"reverse_lookup_dictionary"`, `"user_dictionary"`, `"userdb_recovery_task"`.
- **Dependencies:** `Registry`, component classes from dict subsystem.
- **Integration role:** Entry point for module-level dependency injection.
- **Risks:** Missing registration breaks runtime `Require(...)` lookups.
- **Study notes:** Explicit comment about optional legacy userdb upgrader plugin.

## `sources/input/librime/src/rime/dict/dict_settings.cc`
- **Purpose:** Parses and exposes dictionary YAML header settings.
- **Key symbols/config:** `LoadDictHeader`, `GetTables`, `GetColumnIndex`, `use_preset_vocabulary`, `use_rule_based_encoder`, `vocabulary`, `sort_order`.
- **Dependencies:** `Config` APIs, `boost::trim_right`.
- **Integration role:** Controls compilation behavior (imports, columns, vocabulary, encoding mode).
- **Risks:** Requires `name` and `version`; malformed headers abort build paths.
- **Study notes:** `GetTables()` always includes self `name` plus `import_tables` excluding self-recursion.

## `sources/input/librime/src/rime/dict/dict_settings.h`
- **Purpose:** Declares typed accessors over dictionary config.
- **Key symbols/config:** header fields and behavior getters (`max_phrase_length`, `min_phrase_weight`, table list, column index).
- **Dependencies:** `Config` and `ConfigList`.
- **Integration role:** Shared config contract across collector/compiler/reverse-db build.
- **Risks:** Return defaults are implicit; callers must handle absent/zero values carefully.
- **Study notes:** Class extends mutable `Config`, not immutable view.

## `sources/input/librime/src/rime/dict/dictionary.cc`
- **Purpose:** Runtime static dictionary lookup over table+prism, with chunked iterator merge/sort/filter logic.
- **Key symbols/config:** `DictEntryIterator`, internal `dictionary::Chunk`, `lookup_table`, `Dictionary::{Lookup, LookupWords, Decode, Load}`; component creation from schema keys `dictionary`, `prism`, `packs`.
- **Dependencies:** `Table`, `Prism`, `SyllableGraph`, `Config/Ticket`, resource resolvers.
- **Integration role:** Primary static lexicon query engine used by translators.
- **Risks:** Ranking heuristic mixes `weight + credibility` and exact/predictive biases; behavior-sensitive and hard to tune; predictive remainder handling depends on syllable length assumptions.
- **Study notes:** Uses pooled shared `Table`/`Prism` objects via weak maps in `DictionaryComponent`.

## `sources/input/librime/src/rime/dict/dictionary.h`
- **Purpose:** Declares dictionary runtime API and iterator abstraction.
- **Key symbols/config:** `DictEntryIterator`, `DictEntryCollector`, `Dictionary`, `DictionaryComponent`.
- **Dependencies:** table/prism/vocabulary types and component framework.
- **Integration role:** Contract between translator logic and static dictionary assets.
- **Risks:** `primary_table()` assumes `tables_[0]` exists; callers rely on successful construction/load checks.
- **Study notes:** `LookupWords()` supports exact vs predictive via prism expand search.

## `sources/input/librime/src/rime/dict/entry_collector.cc`
- **Purpose:** Ingests `.dict.yaml` tables, validates/encodes entries, tracks syllabary and stems, and merges preset vocabulary.
- **Key symbols/config:** `Configure`, `Collect`, `Finish`, `CreateEntry`, `TranslateWord`, `LoadPresetVocabulary`.
- **Dependencies:** `DictSettings`, `Encoder` (`ScriptEncoder`/`TableEncoder`), `PresetVocabulary`, TSV-like line parsing.
- **Integration role:** Front-end of compile pipeline feeding `Vocabulary` and reverse lookup data.
- **Risks:** Input quality issues are mostly warning-and-continue; bad rows silently reduce coverage; weighted parsing via `stod` can fail at runtime.
- **Study notes:** Three-pass model: direct collection, queued encoding, optional preset supplementation.

## `sources/input/librime/src/rime/dict/entry_collector.h`
- **Purpose:** Declares raw entry structures and collector state/methods.
- **Key symbols/config:** `RawDictEntry`, `EntryCollector` fields (`syllabary`, `entries`, `stems`, `encode_queue`, weight maps).
- **Dependencies:** encoder framework, vocabulary types, dictionary types.
- **Integration role:** Mutable aggregation state consumed by `DictCompiler::BuildTable`.
- **Risks:** High-memory vectors/maps for large dictionaries; explicit swap-clears used to mitigate.
- **Study notes:** `build_syllabary=false` mode enforces fixed syllable universe (used in packs).

## `sources/input/librime/src/rime/dict/level_db.cc`
- **Purpose:** LevelDB-backed `Db` implementation with metadata, CRUD, iterators, transactions, backup/restore/recovery.
- **Key symbols/config:** `LevelDbWrapper`, `LevelDbCursor`, `LevelDbAccessor`, `LevelDb::{Open, Close, Query, Update, BeginTransaction, Recover}`, meta prefix `"\x01"`.
- **Dependencies:** LevelDB C++ API, `UserDbHelper` for uniform snapshot format, Rime logging/service.
- **Integration role:** Default persistent backend for user dictionaries (`UserDbWrapper<LevelDb>`).
- **Risks:** Metadata/data split via control-char prefix is protocol-sensitive; transaction batching is per-process memory batch (no nested tx semantics).
- **Study notes:** `QueryAll()` jumps to `" "` to skip metadata-prefixed keys.

## `sources/input/librime/src/rime/dict/level_db.h`
- **Purpose:** Declares LevelDB accessor and DB class interfaces.
- **Key symbols/config:** `LevelDbAccessor`, `LevelDb` (inherits `Db`, `Recoverable`, `Transactional`).
- **Dependencies:** `db.h` abstractions.
- **Integration role:** Backend implementation class used by `"userdb"` component.
- **Risks:** Lifecycle correctness depends on `loaded_` and wrapper init/release discipline.
- **Study notes:** `db_type_` metadata distinguishes userdb vs others.

## `sources/input/librime/src/rime/dict/mapped_file.cc`
- **Purpose:** Memory-mapped file utility for binary dictionary artifacts.
- **Key symbols/config:** `MappedFileImpl`, `MappedFile::{Create, OpenReadOnly, OpenReadWrite, Resize, ShrinkToFit, Allocate helpers}`.
- **Dependencies:** Boost interprocess mapping, `std::filesystem`.
- **Integration role:** Base for `Prism`, `Table`, `ReverseDb` binary formats.
- **Risks:** Resize closes/reopens mapping; pointer validity depends on reallocation discipline.
- **Study notes:** `Create()` preallocates file capacity and resets logical `size_` allocator cursor.

## `sources/input/librime/src/rime/dict/mapped_file.h`
- **Purpose:** Defines offset-pointer-based in-file data structures and allocator-style mapped file API.
- **Key symbols/config:** `OffsetPtr`, `String`, `Array`, `List`, `MappedFile::Allocate/CreateArray/Find`, alignment macro `RIME_ALIGNED`.
- **Dependencies:** POD layout assumptions and pointer arithmetic.
- **Integration role:** Core binary serialization substrate for dict artifacts.
- **Risks:** `OffsetPtr` uses relative offsets to its own field; structure relocation/layout changes are format-critical.
- **Study notes:** `Offset=0` denotes null, so self-pointing is unsupported by design.

## `sources/input/librime/src/rime/dict/preset_vocabulary.cc`
- **Purpose:** Loads preset vocabulary text DB for default phrase weights and optional phrase supplementation.
- **Key symbols/config:** `VocabularyDb` (`TextDb`), parser/formatter, `PresetVocabulary::{GetWeightForEntry, GetNextEntry, IsQualifiedPhrase}`, resource type `"vocabulary",".txt"`.
- **Dependencies:** `TextDb`, `utf8` length counting, `Service` resource resolution.
- **Integration role:** Used by `EntryCollector` during compile for weight seeding and extra entries.
- **Risks:** `std::stod` in `IsQualifiedPhrase` can throw for malformed weights; no catch here.
- **Study notes:** Formatter is intentionally no-op because this DB is read-only in practice.

## `sources/input/librime/src/rime/dict/preset_vocabulary.h`
- **Purpose:** Declares preset vocabulary API and thresholds.
- **Key symbols/config:** `set_max_phrase_length`, `set_min_phrase_weight`, static `DictFilePath`.
- **Dependencies:** `VocabularyDb` forward declaration and common types.
- **Integration role:** Simple adapter between compiler settings and preset corpus.
- **Risks:** Typo in parameter name `vacabulary` in declaration (cosmetic, but notable).
- **Study notes:** Supports both random access weight fetch and sequential traversal.

## `sources/input/librime/src/rime/dict/prism.cc`
- **Purpose:** Builds/loads/query spelling prism (double-array trie + spelling map) for code-to-syllable mapping.
- **Key symbols/config:** format `Rime::Prism/4.0`, `Prism::{Build, Load, Save, GetValue, ExpandSearch, QuerySpelling}`, `SpellingAccessor`; packed bit `kTypeIsCorrectionMask` in descriptor `type`.
- **Dependencies:** Darts double-array trie, mapped-file allocator, spelling/script data.
- **Integration role:** Central index for dictionary lookup and predictive expansion.
- **Risks:** Binary format/version compatibility is strict; packed `type` field requires coordinated decode logic.
- **Study notes:** `alphabet` is extracted from keys and used to bound `ExpandSearch` traversal fan-out.

## `sources/input/librime/src/rime/dict/prism.h`
- **Purpose:** Declares prism metadata layout and runtime API.
- **Key symbols/config:** `prism::Metadata`, `SpellingDescriptor`, `SpellingMap`, `Prism::Match`, search APIs.
- **Dependencies:** `darts.h`, mapped file, spelling/vocabulary types.
- **Integration role:** Shared between compile-time build and runtime query.
- **Risks:** Metadata layout changes are wire-format breaking.
- **Study notes:** `trie()` accessor exposes raw Darts structure to other modules (e.g., corrector).

## `sources/input/librime/src/rime/dict/reverse_lookup_dictionary.cc`
- **Purpose:** Implements reverse lookup DB build/load/query and component factory.
- **Key symbols/config:** format `Rime::Reverse/3.1`, `ReverseDb::{Build,Load,Lookup,Save}`, stem suffix `"\x1fstem"`, `ReverseLookupDictionary::GetDictSettings`.
- **Dependencies:** `MappedFile`, `StringTable`, `DictSettings`, `Vocabulary`, `DbPool`.
- **Integration role:** Provides text -> code(s) reverse lookup and embeds encoder-related dict settings for consumers.
- **Risks:** Format compatibility check allows only narrow version window; stem key suffix protocol must stay consistent with callers.
- **Study notes:** Builds two tries (keys/values) plus index array mapping key id -> value id.

## `sources/input/librime/src/rime/dict/reverse_lookup_dictionary.h`
- **Purpose:** Declares reverse DB binary layout and service API/component.
- **Key symbols/config:** `reverse::Metadata`, `ReverseDb`, `ReverseLookupDictionary`, `ReverseLookupDictionaryComponent`.
- **Dependencies:** `DbPool`, `MappedFile`, `StringTable`, vocabulary types.
- **Integration role:** Runtime reverse lookup service bound to deployed `.reverse.bin`.
- **Risks:** `metadata()` raw pointer exposure means callers can read stale/invalid data if DB not loaded.
- **Study notes:** Component supports create-by-ticket and create-by-dict-name.

## `sources/input/librime/src/rime/dict/string_table.cc`
- **Purpose:** Thin wrapper around marisa trie for string-id mapping and reverse lookup; builder for binary dump.
- **Key symbols/config:** `StringTable::{Lookup, Predict, CommonPrefixMatch, GetString}`, `StringTableBuilder::{Add, Build, Dump}`.
- **Dependencies:** `marisa::Trie`, streams for serialization.
- **Integration role:** Used by table/reverse DB to deduplicate strings and keep compact IDs.
- **Risks:** `Dump` relies on stream extraction size assumptions; invalid ID throws marisa exception handled with log.
- **Study notes:** `UpdateReferences()` writes assigned key IDs back to external `StringId*` pointers.

## `sources/input/librime/src/rime/dict/string_table.h`
- **Purpose:** Declares string table runtime and builder interfaces.
- **Key symbols/config:** `StringId`, `kInvalidStringId`, `StringTable`, `StringTableBuilder`.
- **Dependencies:** marisa headers and Rime common types.
- **Integration role:** Reusable trie-based intern table across binary artifacts.
- **Risks:** Builder stores raw `StringId*` references; callers must ensure referenced storage outlives build.
- **Study notes:** Supports both lookup and reverse lookup primitives.

## `sources/input/librime/src/rime/dict/table.cc`
- **Purpose:** Implements binary table build/load/query over syllable IDs and phrase index hierarchy.
- **Key symbols/config:** format `Rime::Table/4.0`; `TableAccessor`, `TableQuery`, `Table::{Build,Load,QueryWords,QueryPhrases,Query}`, index builders (`BuildHeadIndex/BuildTrunkIndex/BuildTailIndex`), quality metric accumulation.
- **Dependencies:** `MappedFile`, `Vocabulary`, `StringTable`, `SyllableGraph`.
- **Integration role:** Core phrase/word lookup store used by `Dictionary` and `UserDictionary`.
- **Risks:** Multi-level index logic (head/trunk/tail) is complex; off-by-one or format mismatches can silently corrupt lookup behavior.
- **Study notes:** Long codes beyond `Code::kIndexCodeMaxLength` are stored in tail entries with `extra_code`.

## `sources/input/librime/src/rime/dict/table.h`
- **Purpose:** Declares on-disk table structures and query APIs.
- **Key symbols/config:** `table::Metadata`, `Entry`, `LongEntry`, `HeadIndex/TrunkIndex/TailIndex`, `Table`, `TableQuery`, union macro `RIME_TABLE_UNION`.
- **Dependencies:** mapped file primitives and vocabulary/string table types.
- **Integration role:** Shared schema for table file build and runtime traversal.
- **Risks:** Union reinterpret-cast pattern is layout-sensitive and hard to validate statically.
- **Study notes:** `StringType` now stores `StringId` (not inline string), coupled with string table image.

## `sources/input/librime/src/rime/dict/table_db.cc`
- **Purpose:** Implements text-based table DB parser/formatter and read-only stable variant.
- **Key symbols/config:** `rime_table_entry_parser/formatter`, `TableDb::format`, `StableDb::Open`, component extensions `".txt"`.
- **Dependencies:** `TextDb`, `UserDbValue` packing semantics.
- **Integration role:** Supports plaintext table/user data workflows and compatibility tooling.
- **Risks:** Parser uses commit count field as weight-like signal into `UserDbValue`; semantics may surprise external editors.
- **Study notes:** Key format normalized to `code + " \t" + phrase`.

## `sources/input/librime/src/rime/dict/table_db.h`
- **Purpose:** Declares text table DB classes.
- **Key symbols/config:** `TableDb`, `StableDb`.
- **Dependencies:** `TextDb`.
- **Integration role:** Component-constructible DB classes registered by dict module.
- **Risks:** Header guard end comment mismatch (`RIME_TEXT_DB_H_`) is cosmetic but confusing.
- **Study notes:** `StableDb` enforces existing-file read-only open.

## `sources/input/librime/src/rime/dict/text_db.cc`
- **Purpose:** In-memory map-backed DB with TSV persistence.
- **Key symbols/config:** `TextDbAccessor`, `TextDb::{Open,OpenReadOnly,Close,LoadFromFile,SaveToFile,MetaUpdate,Query*}`, `modified_` flag.
- **Dependencies:** `DbUtils`, `TsvReader/TsvWriter`.
- **Integration role:** Backend for plain userdb, vocabulary db, and tabledb text formats.
- **Risks:** Entire DB loaded into memory; large files can be expensive; save happens on `Close()` if modified.
- **Study notes:** Metadata and data are separate maps, unlike LevelDB meta-prefix trick.

## `sources/input/librime/src/rime/dict/text_db.h`
- **Purpose:** Declares text DB structures and API.
- **Key symbols/config:** `TextDbData`, `TextDbAccessor`, `TextFormat`, `TextDb`.
- **Dependencies:** `Db`, TSV parser/formatter function types.
- **Integration role:** Generic TSV-backed `Db` implementation reused by multiple specialized DBs.
- **Risks:** `TextFormat` callbacks define wire protocol; mismatched parser/formatter loses data fidelity.
- **Study notes:** `Query(prefix)` relies on ordered map lower_bound + prefix check.

## `sources/input/librime/src/rime/dict/tsv.cc`
- **Purpose:** Generic TSV reader/writer with metadata/comment conventions.
- **Key symbols/config:** `TsvReader::operator()`, `TsvWriter::operator()`, metadata marker `#@`, comment disable marker `# no comment`.
- **Dependencies:** file streams, boost string utilities, `Source`/`Sink`.
- **Integration role:** Serialization layer under text DBs and snapshots.
- **Risks:** Parser failures are logged and skipped; malformed files may partially import silently.
- **Study notes:** Writer emits optional `file_description` first line.

## `sources/input/librime/src/rime/dict/tsv.h`
- **Purpose:** Declares TSV row types, parser/formatter function signatures, and I/O helpers.
- **Key symbols/config:** `Tsv`, `TsvParser`, `TsvFormatter`, `TsvReader`, `TsvWriter`, stream-like operators.
- **Dependencies:** common function/path types.
- **Integration role:** Generic adapter for all TSV-based resources.
- **Risks:** Template operators accept broad types; misuse compiles easily with wrong semantics.
- **Study notes:** Reader/writer are callable objects, not stream subclasses.

## `sources/input/librime/src/rime/dict/user_db.cc`
- **Purpose:** User DB value codec, snapshot helpers, merge/import logic, and text userdb wrapper specialization.
- **Key symbols/config:** `UserDbValue::{Pack,Unpack}`, plain extension `.userdb.txt`, parser/formatter for userdb rows, `UserDbHelper`, `UserDbMerger`, `UserDbImporter`.
- **Dependencies:** `TextDb`, `DbUtils`, `Service::deployer`, dynamics formulas (`algo::formula_d`).
- **Integration role:** Handles cross-device sync/merge semantics and uniform backup format across backends.
- **Risks:** Value parsing failures can drop updates; merge logic is heuristic (`commits`, `dee`, `tick`) and sensitive to clock/tick consistency.
- **Study notes:** Negative `commits` marks deletions and is preserved/merged intentionally.

## `sources/input/librime/src/rime/dict/user_db.h`
- **Purpose:** Declares user DB abstractions, wrappers, helpers, and merge/import sinks.
- **Key symbols/config:** `UserDbValue`, `UserDbWrapper<BaseDb>`, `UserDbComponent<BaseDb>`, `UserDbHelper`, `UserDbMerger`, `UserDbImporter`.
- **Dependencies:** generic `Db` and `Sink` contracts.
- **Integration role:** Provides backend-agnostic user dictionary persistence contract.
- **Risks:** Template wrappers override backup/restore behavior based on extension heuristics.
- **Study notes:** `UserDb::Require(name)` funnels runtime backend selection through registry.

## `sources/input/librime/src/rime/dict/user_db_recovery_task.cc`
- **Purpose:** Deployment task to recover damaged user DBs and optionally restore from snapshots.
- **Key symbols/config:** `UserDbRecoveryTask::Run`, `RestoreUserDataFromSnapshot`, use of `Recoverable`, `.old` rename fallback, snapshot filename conventions.
- **Dependencies:** deployer/task framework, filesystem ops, `UserDbHelper`.
- **Integration role:** Automated repair path triggered when user DB open fails.
- **Risks:** Recovery mutates/renames live files; failure handling depends on filesystem permissions and backend remove behavior.
- **Study notes:** DB is disabled during task run and re-enabled via scope-exit guard.

## `sources/input/librime/src/rime/dict/user_db_recovery_task.h`
- **Purpose:** Declares recovery task and component.
- **Key symbols/config:** `UserDbRecoveryTask`, `UserDbRecoveryTaskComponent::Create`.
- **Dependencies:** deployment task framework, `Db`.
- **Integration role:** Registered task factory (`"userdb_recovery_task"`).
- **Risks:** `Create` relies on `std::any` type correctness (`an<Db>`).
- **Study notes:** Task object owns `an<Db>` reference for recovery lifecycle.

## `sources/input/librime/src/rime/dict/user_dictionary.cc`
- **Purpose:** Runtime user dictionary lookup/update with DFS over syllable graph and DB prefix scans; supports predictive lookup and transactions.
- **Key symbols/config:** `DfsState`, `UserDictEntryIterator`, `UserDictionary::{Load,Lookup,LookupWords,UpdateEntry,CreateDictEntry,NewTransaction}`, tick/dee/commit scoring.
- **Dependencies:** `Db`/`DbAccessor`, `Table`/`Prism` attachment, `SyllableGraph`, dynamics formulas, deployer recovery scheduling.
- **Integration role:** Personalized candidate source merged with static dictionary results.
- **Risks:** DFS + forward-scan/backdate behavior is subtle and path-dependent; weighting formulas/tick handling can be hard to reason about under corrupted metadata.
- **Study notes:** Uses metadata `/tick`; if missing/corrupt, falls back to initialization/recovery paths.

## `sources/input/librime/src/rime/dict/user_dictionary.h`
- **Purpose:** Declares user dictionary API, iterator, and component factory.
- **Key symbols/config:** `UserDictEntryIterator`, `UserDictEntryCollector`, `UserDictionary` methods for lookup/update/transactions.
- **Dependencies:** `UserDb`, vocabulary types, component system.
- **Integration role:** Public interface used by translators/session logic for adaptive lexicon.
- **Risks:** Requires external `Attach(table, prism)` for full functionality; missing attachment causes lookup failures.
- **Study notes:** Supports incremental predictive word lookup with resume key.

## `sources/input/librime/src/rime/dict/vocabulary.cc`
- **Purpose:** Implements fundamental vocabulary structures: code comparison, entry sorting, filter composition, and hierarchical location of entry buckets.
- **Key symbols/config:** `Code::{operator<,operator==,CreateIndex}`, `ShortDictEntryList::Sort`, `DictEntryList::Sort`, `DictEntryFilterBinder::AddFilter`, `Vocabulary::LocateEntries`.
- **Dependencies:** STL algorithms, pointer-wrapped entry containers.
- **Integration role:** Shared in compile-time table construction and runtime entry ranking.
- **Risks:** Tie-breakers intentionally disabled (`return 0`) for equal weights, so ordering may be insertion-dependent.
- **Study notes:** `LocateEntries` uses sentinel key `-1` for overflow/tail page after index code max depth.

## `sources/input/librime/src/rime/dict/vocabulary.h`
- **Purpose:** Declares core dictionary data model types.
- **Key symbols/config:** `Syllabary`, `SyllableId`, `Code` (`kIndexCodeMaxLength=3`), `ShortDictEntry`, `DictEntry`, entry lists, `VocabularyPage`, `Vocabulary`, `ReverseLookupTable`.
- **Dependencies:** Rime common and API types.
- **Integration role:** Canonical domain types bridging collector, compiler, table, prism, user dictionary.
- **Risks:** `DictEntry` carries many ranking-related fields (`weight`, `quality_len`, `matching_code_size`) with mixed semantics across producers.
- **Study notes:** `DictEntry::IsExactMatch/IsPredictiveMatch` logic is central to ranking and UI annotation behavior.

