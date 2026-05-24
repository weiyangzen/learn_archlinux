# Research: sources/input/fcitx5/src/im/keyboard/keyboard.conf.in.in

Source group: `group-022565-c9d762e87a6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/im/keyboard/CMakeLists.txt`
- **Purpose:** Builds and exports the `keyboard` static module for Fcitx5.
- **Important symbols/config:** `add_library(keyboard ...)`, `fcitx5_export_module(Keyboard ...)`, `ENABLE_X11`, optional `Fcitx5::Module::Emoji`.
- **Dependencies:** Core Fcitx5 + Expat + LibIntl + Spell/Notifications/QuickPhrase + XKBCommon + nlohmann_json; optional XCB/Emoji.
- **Integration role:** Generates/translates/installs `keyboard.conf` addon metadata into addon package data dir.
- **Risks/study notes:** Feature surface changes with build flags (`ENABLE_X11`, Emoji target existence), so runtime behavior differs by build environment.

### `sources/input/fcitx5/src/im/keyboard/chardata.h`
- **Purpose:** Defines hardcoded allowlists of symbols/chars used for word-buffer logic (`validSyms`, `validChars`).
- **Important symbols/config:** `std::unordered_set<uint32_t> validSyms`, `std::unordered_set<uint16_t> validChars`.
- **Dependencies:** STL only.
- **Integration role:** `keyboard.cpp` uses these sets to decide whether typed chars continue hint/spell buffer or force commit/break.
- **Risks/study notes:** Very large header-level static containers increase compile/startup cost; duplicate constants exist (harmless in set semantics but hint at generated/manual-maintenance fragility).

### `sources/input/fcitx5/src/im/keyboard/compose.cpp`
- **Purpose:** Implements compose/dead-key state machine with preedit rendering and backspace support.
- **Important symbols/config:** `ComposeState`, `isDeadKey`, `appendDeadKey`, `typeImpl`, `preedit`, `backspace`, `reset`.
- **Dependencies:** `fcitx::Instance` compose APIs (`processComposeString`, `isComposing`, `resetCompose`), key/UTF-8 helpers.
- **Integration role:** `KeyboardEngineState::handleCompose` uses this path when `UseNewComposeBehavior` is enabled.
- **Risks/study notes:** Complex invalid-sequence fallback/backtracking path is easy to regress; recursive backtracking loop appears suspicious (`typeImpl(sym, result)` uses outer `sym` instead of iterated item), worth focused verification.

### `sources/input/fcitx5/src/im/keyboard/compose.h`
- **Purpose:** Declares compose state object bound to one input context.
- **Important symbols/config:** `ComposeState::type`, `backspace`, `preedit`, `reset`, `isComposing`.
- **Dependencies:** `fcitx-utils/key.h`, `fcitx/instance.h`, `InputContext`.
- **Integration role:** Embedded in `KeyboardEngineState` to synchronize framework compose state and local preedit buffer.
- **Risks/study notes:** Raw pointers (`Instance*`, `InputContext*`) assume owner lifetime is stable.

### `sources/input/fcitx5/src/im/keyboard/isocodes.cpp`
- **Purpose:** Parses ISO-639 JSON and builds code-to-language-entry lookup tables.
- **Important symbols/config:** `IsoCodesJsonParser`, `IsoCodes639Parser`, `IsoCodes::read`.
- **Dependencies:** `nlohmann::json`, `fcitxMakeMetaString("639-3")`.
- **Integration role:** Used by keyboard IM listing to map XKB language tags to language codes.
- **Risks/study notes:** Parse failures are silently ignored (empty results), which can degrade language labeling without explicit error signals.

### `sources/input/fcitx5/src/im/keyboard/isocodes.h`
- **Purpose:** Data model + lookup API for ISO-639 entries.
- **Important symbols/config:** `IsoCodes639Entry`, `IsoCodes::entry`, maps `iso6392B` / `iso6392T`.
- **Dependencies:** STL maps/vectors and `findValue` helper.
- **Integration role:** Called by layout listing heuristics (`findBestLanguage` in `keyboard.cpp`).
- **Risks/study notes:** `entry()` only indexes 2B/2T maps (not direct 639-1 map), relying on parser population semantics.

### `sources/input/fcitx5/src/im/keyboard/keyboard.conf.in.in`
- **Purpose:** Addon manifest template for the keyboard input method module.
- **Important symbols/config:** `Type=StaticLibrary`, `Category=InputMethod`, optional deps (`xcb`, `spell`, `notifications`, `emoji`, `quickphrase`).
- **Dependencies:** Processed by CMake configure + desktop translation.
- **Integration role:** Exposes addon metadata/dependencies to Fcitx5 addon loader/config UI.
- **Risks/study notes:** Optional dependency declaration should match actual linked/available modules to avoid capability mismatch.

### `sources/input/fcitx5/src/im/keyboard/keyboard.cpp`
- **Purpose:** Main keyboard IM engine: layout discovery, key event handling, compose, hint/spell/emoji candidates, long-press behavior.
- **Important symbols/config:** `KeyboardEngine`, `KeyboardEngineState`, `keyEvent`, `listInputMethods`, `reloadConfig`, `handleCompose`, `handleLongPress`, `updateCandidate`, `initQuickPhrase`.
- **Dependencies:** Broad Fcitx core APIs + spell/emoji/notifications/quickphrase modules + xkbcommon + local `chardata/isocodes/longpress/xkbrules`.
- **Integration role:** Central runtime module registered as addon factory; owns per-context state property and UI/preedit/candidate interactions.
- **Risks/study notes:**
  - `findBestLanguage` iterates only first language (`subspan(0, min(1, size))`), likely unintended heuristic limitation.
  - `foreachVariant` dereferences `findByName(layout)` result without null check.
  - Behavior is heavily config- and module-dependent; test matrix should include compose modes, long-press, hint toggles, missing optional addons, X11/non-X11.

### `sources/input/fcitx5/src/im/keyboard/keyboard.h`
- **Purpose:** Engine/state declarations and configuration schema.
- **Important symbols/config:** `KeyboardEngineConfig` (page size, candidate keys, emoji/hint triggers, compose behavior, long-press options), `KeyboardEngineState`, exported layout iteration methods.
- **Dependencies:** Fcitx config framework macros/options, input method engine interfaces, compose/longpress/xkbrules/public APIs.
- **Integration role:** Defines module contract, config surfaces, and per-input-context state machine structure.
- **Risks/study notes:** Large config surface creates interaction complexity (one-time hint, compose mode, long-press blocklist); regressions likely around state reset boundaries.

### `sources/input/fcitx5/src/im/keyboard/keyboard_public.h`
- **Purpose:** Public addon function declarations for external callers.
- **Important symbols/config:** `FCITX_ADDON_DECLARE_FUNCTION(KeyboardEngine, foreachLayout/foreachVariant, ...)`.
- **Dependencies:** Fcitx addon ABI macros.
- **Integration role:** Lets other modules query available keyboard layouts/variants/languages.
- **Risks/study notes:** Callback-based ABI should be kept stable; null-layout handling depends on engine implementation.

### `sources/input/fcitx5/src/im/keyboard/longpress.cpp`
- **Purpose:** Defines default long-press substitution table and config-to-runtime map loader.
- **Important symbols/config:** `setupDefaultLongPressConfig`, `loadLongPressData`.
- **Dependencies:** STL only + longpress config structs.
- **Integration role:** Populates engine long-press candidates shown on key repeat.
- **Risks/study notes:** Contains duplicate keys in defaults (later entries overwrite earlier ones in map load); language/script comments note visually confusing Unicode sequences, so editing requires careful normalization discipline.

### `sources/input/fcitx5/src/im/keyboard/longpress.h`
- **Purpose:** Declares long-press config schema and helper APIs.
- **Important symbols/config:** `LongPressEntryConfig` (`Key`, `Enable`, `Candidates`), `LongPressConfig.entries`.
- **Dependencies:** Fcitx configuration macros/options.
- **Integration role:** Exposes configurable long-press behavior via addon subconfig (`keyboard/longpress`).
- **Risks/study notes:** Runtime map silently skips disabled/empty entries; ordering semantics matter for UX but map lookup is key-based only.

### `sources/input/fcitx5/src/im/keyboard/xkbrules.cpp`
- **Purpose:** Parses XKB XML rule files into layout/model/option structures and merges layered sources.
- **Important symbols/config:** `XkbRulesParseState`, `match`, `startElement/endElement`, `merge`, `XkbRules::read`.
- **Dependencies:** Local `XMLParser` (Expat-backed), `stringutils`, filesystem, ranges.
- **Integration role:** Supplies layout/variant metadata used to build keyboard input method list and labels.
- **Risks/study notes:** Merge strategy appends languages/variants and fills missing descriptions; duplicate entries across base/extras/extra-file can accumulate and should be expected.

### `sources/input/fcitx5/src/im/keyboard/xkbrules.h`
- **Purpose:** Data model and API for parsed XKB rules.
- **Important symbols/config:** `XkbLayoutInfo`, `XkbVariantInfo`, `XkbModelInfo`, `XkbOptionGroupInfo`, `XkbRules::read/findByName`.
- **Dependencies:** STL + `findValue` helper.
- **Integration role:** Shared structure consumed by keyboard engine and exported layout queries.
- **Risks/study notes:** `findByName` may return null; callers must guard before dereference.

### `sources/input/fcitx5/src/im/keyboard/xmlparser.cpp`
- **Purpose:** Generic streaming XML parse helper over file path using Expat.
- **Important symbols/config:** `XMLParser::parse`, `XML_SetElementHandler`, `XML_SetCharacterDataHandler`, `XML_BUFFER_SIZE`.
- **Dependencies:** Expat, Fcitx filesystem/standardpaths/unixfd helpers.
- **Integration role:** Base parser used by `xkbrules` parser state object.
- **Risks/study notes:** Returns only boolean success/failure (no rich diagnostics); parse/read failures are intentionally quiet upstream unless caller logs.

### `sources/input/fcitx5/src/im/keyboard/xmlparser.h`
- **Purpose:** Abstract XML parser interface + `parse()` entry.
- **Important symbols/config:** virtual hooks `startElement`, `endElement`, `characterData`.
- **Dependencies:** Expat type includes.
- **Integration role:** Provides reusable SAX-style parsing contract for module-specific parsers.
- **Risks/study notes:** Implementers must manage parse-state correctness; no internal safeguards for stack underflow/semantic consistency beyond caller logic.

