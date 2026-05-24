# Research: sources/input/fcitx5/src/modules/spell/spell-custom-dict.cpp

Source group: `group-022623-4fd5fc25de71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/modules/spell/CMakeLists.txt`
- **Purpose:** Build and install the `spell` addon, optional Enchant backend, and optional compiled English custom dictionary artifact.
- **Important symbols/config:** `SPELL_SOURCES`, `TARGET PkgConfig::Enchant`, `BUILD_SPELL_DICT`, `SPELL_EN_DICT_VER`, `fcitx5_export_module(Spell ...)`.
- **Dependencies:** `Fcitx5::Core`, optional `PkgConfig::Enchant`, `Fcitx5::Utils` for `comp-spell-dict`, helper CMake macros (`fcitx5_download`, `fcitx5_extract`, translation/export helpers).
- **Integration role:** Defines build-time feature matrix (custom-only vs custom+Enchant) and installs runtime config/data (`spell.conf`, `en_dict.fscd`).
- **Risks:** Network/download dependency for dict generation can break reproducible/offline builds; if `BUILD_SPELL_DICT` is off, custom English dict availability depends on external packaging.

### `sources/input/fcitx5/src/modules/spell/comp_spell_dict.cpp`
- **Purpose:** CLI tool to compile plaintext frequency dictionary into binary `.fscd` format.
- **Important symbols/config:** `DICT_BIN_MAGIC="FSCD0000"`, `compile_dict(...)`, CLI mode `--comp-dict <input> <output>`.
- **Dependencies:** POSIX file APIs (`fstat`, `lseek`, `mmap`), fcitx utils (`fs::safeRead/safeWrite`, `StandardPaths`, `UnixFD`), endian conversion helpers.
- **Integration role:** Build-time producer used by CMake custom target to generate `en_dict.fscd` consumed by `SpellCustomDict`.
- **Risks:** Parsing is strict (`"<number><space><word>\n"`); malformed lines fail whole compile. `mmap` path maps `st_size + 1` and relies on C-string behavior at EOF, which is fragile. Negative frequency handling is not clamped (possible wrap on `uint16_t` cast).

### `sources/input/fcitx5/src/modules/spell/spell-custom-dict.cpp`
- **Purpose:** Implements custom dictionary loading and fuzzy hint generation (currently English-specific behavior).
- **Important symbols/config:** `SpellCustomDictEn`, `delim_ = " _-,./?!%"`, `requestDict` (only `"en"`), binary format check via `DICT_BIN_MAGIC`, heuristic `getDistance` weights (`REPLACE/INSERT/REMOVE=3`, `END=1`).
- **Dependencies:** fcitx UTF-8 helpers (`fcitx_utf8_get_char`, `fcitx_utf8_strlen`), filesystem/paths utils, endian helpers, `std::format`.
- **Integration role:** Core logic behind `SpellCustom` backend suggestions; loads installed `spell/<lang>_dict.fscd` and returns ranked candidates.
- **Risks:** Case logic is ASCII-centric; non-Latin casing/locale rules are not handled. Dictionary parsing trusts on-disk structure and may degrade badly with corrupted data. Runtime complexity scales with full dictionary scan per query.
- **Study notes:** `hint()` preserves prefix before delimiters and only corrects last token; result pairs are `(display, committed)` where committed reattaches prefix.

### `sources/input/fcitx5/src/modules/spell/spell-custom-dict.h`
- **Purpose:** Abstract interface/state holder for custom dictionary backends.
- **Important symbols/config:** `requestDict`, `checkDict`, `hint`, protected virtual hooks `wordCompare`, `wordCheck`, `hintComplete`, storage `data_` + `words_`.
- **Dependencies:** STL only in header; implementation relies on fcitx utilities.
- **Integration role:** Contract between `SpellCustom` and language-specific custom dict implementations.
- **Risks:** Raw-pointer factory (`requestDict`) requires careful ownership transfer (handled by `unique_ptr` in caller).

### `sources/input/fcitx5/src/modules/spell/spell-custom.cpp`
- **Purpose:** `SpellBackend` adapter for custom dictionary implementation.
- **Important symbols/config:** `loadDict` language cache, `dict_` ownership, passthrough `hint`.
- **Dependencies:** `spell-custom-dict.h`, base `SpellBackend`.
- **Integration role:** Provides non-Enchant fallback/alternative backend for spell hints.
- **Risks:** `addWord` is TODO/no-op, so runtime user word additions are unsupported in this backend.

### `sources/input/fcitx5/src/modules/spell/spell-custom.h`
- **Purpose:** Declaration of `SpellCustom` backend class.
- **Important symbols/config:** overrides `checkDict`, `addWord`, `hint`; private `loadDict`, cached `language_`.
- **Dependencies:** `spell.h`, forward-declared `SpellCustomDict`.
- **Integration role:** Backend type registered by main `Spell` module.
- **Risks:** Behavior depends heavily on `SpellCustomDict::requestDict` language coverage (currently narrow).

### `sources/input/fcitx5/src/modules/spell/spell-enchant.cpp`
- **Purpose:** Enchant-backed spell backend with language fallback and case-preserving suggestion formatting.
- **Important symbols/config:** `SpellType`, `guessSpellType`, `formatWord`, templated `foreachLanguage(...)`, cached `dict_`, `systemLanguage_`.
- **Dependencies:** `enchant.h`, fcitx char/language helpers (`charutils`, `getCurrentLanguage`, `stripLanguage`), STL algorithms.
- **Integration role:** Optional higher-quality backend when Enchant is present; handles dict existence, add-word, suggestions.
- **Risks:** Fallback map has suspicious entries (duplicate `"it"` key and `"ru_UR"` typo), which can silently reduce fallback correctness. `guessSpellType` accesses `input[0]` when `size() <= 1`; safe in current call paths with non-empty words, but function itself is brittle.
- **Study notes:** `formatWord` only case-transforms suggestions detected as all-lower to avoid clobbering mixed/proper-case suggestions.

### `sources/input/fcitx5/src/modules/spell/spell-enchant.h`
- **Purpose:** Declaration of Enchant backend wrapper.
- **Important symbols/config:** `broker_` (`UniqueCPtr`), `dict_` (`unique_ptr` with custom deleter), `systemLanguage_`.
- **Dependencies:** Enchant C API + base `spell.h`.
- **Integration role:** Backend implementation used by `Spell` when compiled with `ENABLE_ENCHANT`.
- **Risks:** Lifetime coupling between `broker_` and `dict_` deleter requires destruction order discipline (currently correct via member order).

### `sources/input/fcitx5/src/modules/spell/spell.conf.in.in`
- **Purpose:** Addon metadata template expanded at build/install time.
- **Important symbols/config:** `Library=libspell`, `OnDemand=True`, `Configurable=True`, dependency on `core:@PROJECT_VERSION@`.
- **Dependencies:** CMake configure/translation pipeline.
- **Integration role:** Registers module and basic dependency metadata for fcitx addon loader.
- **Risks:** Minimal; correctness depends on substituted variables and install destination.

### `sources/input/fcitx5/src/modules/spell/spell.cpp`
- **Purpose:** Main addon implementation orchestrating backend selection, config reload, and exported spell APIs.
- **Important symbols/config:** `backends_` map keyed by `SpellProvider`, `findBackend` overloads, `takeSecond`, exported factory macro `FCITX_ADDON_FACTORY_V2`.
- **Dependencies:** config parser (`readAsIni`), `SpellCustom`, optional `SpellEnchant`.
- **Integration role:** Central runtime dispatcher from addon API calls to chosen provider based on configured provider order and dictionary availability.
- **Risks:** Default provider list includes `Presage` but no corresponding backend is instantiated here; it is skipped at runtime but can confuse config expectations. No diagnostics when all providers fail (silent empty results).

### `sources/input/fcitx5/src/modules/spell/spell.h`
- **Purpose:** Internal module interface/config definitions for spell addon and backend base class.
- **Important symbols/config:** `SpellProvider` config enum (`Presage`, `Custom`, `Enchant`), `SpellConfig::providerOrder`, `NotEmptyProvider` validator, addon export function declarations in class.
- **Dependencies:** fcitx config/i18n/addon framework headers; `spell_public.h` for shared provider enum/API shape.
- **Integration role:** Defines stable internal contract used by `spell.cpp` and backend classes; exposes addon callable functions.
- **Risks:** Enum/config defaults can drift from actual compiled backends (feature-gated Enchant, absent Presage implementation here), creating behavior/config mismatch.

### `sources/input/fcitx5/src/modules/spell/spell_public.h`
- **Purpose:** Public addon API declarations for other modules/components to call spell functions.
- **Important symbols/config:** public `enum class SpellProvider { Presage, Custom, Enchant, Default = -1 }`, `FCITX_ADDON_DECLARE_FUNCTION(...)` set.
- **Dependencies:** fcitx addoninstance interface and STL types.
- **Integration role:** Cross-module ABI/API surface for dict checks, adding words, and requesting hints (with or without explicit provider).
- **Risks:** Provider enum values and signatures are ABI-sensitive; changes must stay synchronized with internal implementation and config enum mapping.

