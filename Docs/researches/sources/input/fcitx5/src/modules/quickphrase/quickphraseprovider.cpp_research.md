# Research: sources/input/fcitx5/src/modules/quickphrase/quickphraseprovider.cpp

Source group: `group-022621-88dd799732ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/modules/quickphrase/CMakeLists.txt`
- **Purpose**: Builds and installs the `quickphrase` Fcitx5 addon module and its runtime/config assets.
- **Important symbols/configuration**:
  - `add_fcitx5_addon(quickphrase quickphrase.cpp quickphraseprovider.cpp)`
  - `target_link_libraries(... Fcitx5::Core Fcitx5::Module::Spell)` (spell module linked as optional runtime feature)
  - `configure_file` + `fcitx5_translate_desktop_file` generate localized addon metadata from template.
  - `fcitx5_export_module(QuickPhrase ...)` exports public headers/API for other modules.
  - Installs `quickphrase.d/*.mb` data files.
- **Dependencies**: Fcitx core CMake macros, Core library, Spell module, install path variables.
- **Integration role**: Connects source, metadata, exported ABI, and phrase dictionaries into Fcitx module packaging.
- **Risks**:
  - Hard link to spell library with optional dependency in config can create packaging mismatch if spell module is absent/mispackaged.
  - Incorrect install dirs break addon discovery.
- **Study notes**: `quickphrase_public.h` export in this file is key for external module callback registration.

---

### FILE: `sources/input/fcitx5/src/modules/quickphrase/quickphrase.conf.in.in`
- **Purpose**: Addon manifest template consumed at build time.
- **Important symbols/configuration**:
  - `[Addon]`: `Name`, `Library=libquickphrase`, `OnDemand=False`, `Configurable=True`.
  - `[Dependencies]`: requires `core`.
  - `[OptionalDependencies]`: declares `spell`.
- **Dependencies**: CMake substitutions `@FCITX_ADDON_TYPE@`, `@PROJECT_VERSION@`.
- **Integration role**: Controls how Fcitx loads and categorizes the module and optional spell integration.
- **Risks**:
  - `OnDemand=False` means always-loaded behavior; raises baseline runtime overhead.
  - Optional dependency declaration must stay aligned with linked/module availability.
- **Study notes**: Compare this with runtime checks in `SpellQuickPhraseProvider` to understand graceful spell fallback.

---

### FILE: `sources/input/fcitx5/src/modules/quickphrase/quickphrase.cpp`
- **Purpose**: Core Quick Phrase module runtime: state machine, key-event interception, candidate UI generation, commit/reset behavior, and addon API entry points.
- **Important symbols/configuration**:
  - `QuickPhraseState` (`InputContextProperty`): per-input-context buffer, prefix, typed flags, restore callback, key gating.
  - `QuickPhrase::QuickPhrase(...)`: registers property + multiple event watchers (`KeyEvent`, focus/reset/switch IM, invoke action).
  - `updateUI(...)`: builds candidate list from provider chain in order:
    1. `callbackProvider_`
    2. `builtinProvider_`
    3. `spellProvider_`
  - `setSelectionKeys(...)`: switches candidate selection mode (`digit/alpha/none`) plus optional modifier (`Alt/Ctrl/Super`) from config.
  - Exported operations: `trigger`, `addProvider`, `addProviderV2`, `setBuffer`, `setBufferWithRestoreCallback`.
- **Dependencies**: Fcitx event/input APIs, UI panel/candidate list APIs, global config (paging/navigation keys), providers from `quickphraseprovider.*`.
- **Integration role**:
  - Acts as orchestrator between input events, phrase providers, and commit pipeline.
  - Enables external modules to inject phrase sources via exported provider callbacks.
- **Risks**:
  - Heavy key filtering (`filter()`/`accept()`) can conflict with other module expectations if event ordering changes.
  - Provider order is behavior-defining; first provider returning `false` short-circuits later providers.
  - Restore callback path on backspace is subtle and easy to regress.
  - Auto-commit action bypasses candidate UI immediately; wrong provider output can cause unexpected commits.
- **Study notes**:
  - Trace lifecycle: trigger -> typing/composition -> provider populate -> select/commit/reset.
  - Validate edge cases around `typed_`, `str_/alt_/key_` shortcut commit path, and cursor edits in `InputBuffer`.

---

### FILE: `sources/input/fcitx5/src/modules/quickphrase/quickphrase.h`
- **Purpose**: Class/interface definition and module configuration schema.
- **Important symbols/configuration**:
  - `QuickPhraseChooseModifier` enum + i18n names.
  - `QuickPhraseConfig` options:
    - `TriggerKey` default `Super+grave`, `Super+semicolon`
    - `Choose Modifier`
    - `Spell` enable flag
    - `FallbackSpellLanguage` default `"en"`
    - `Editor` external option endpoint
  - `QuickPhrase` members for event handlers, selection keys, provider objects, property factory.
  - `setConfig()` persists to `conf/quickphrase.conf`; `setSubConfig("editor")` reloads.
- **Dependencies**: Fcitx config framework, addon system, input context property framework, public/provider headers.
- **Integration role**: Defines persisted configuration and exported module surface used by other components.
- **Risks**:
  - Runtime behavior is highly config-driven; invalid or unexpected key/modifier combos can reduce usability.
  - Config save/reload coupling (`safeSaveAsIni`/`readAsIni`) may drift if schema changes.
- **Study notes**: This file is the authoritative mapping between UI-configurable options and runtime logic used in `quickphrase.cpp`.

---

### FILE: `sources/input/fcitx5/src/modules/quickphrase/quickphrase_public.h`
- **Purpose**: Public ABI for other addons/modules to interact with QuickPhrase.
- **Important symbols/configuration**:
  - `QuickPhraseAction` enum: commit/type/selection modes/do-nothing/auto-commit semantics.
  - Callback typedefs:
    - legacy provider callback
    - V2 callback with explicit `comment`
    - restore callback
  - `FCITX_ADDON_DECLARE_FUNCTION(...)` declarations for trigger/buffer/provider APIs.
- **Dependencies**: Fcitx addon declaration macros, input context, handler table.
- **Integration role**: Stable cross-module contract enabling extension points without direct internal coupling.
- **Risks**:
  - Two provider callback versions imply compatibility complexity.
  - Action semantics are implicit contract; misuse by external providers can break UX (e.g., overusing `AutoCommit`).
- **Study notes**: V2 API is richer (`comment`); check call adapters in `CallbackQuickPhraseProvider` for backward compatibility behavior.

---

### FILE: `sources/input/fcitx5/src/modules/quickphrase/quickphraseprovider.cpp`
- **Purpose**: Implements phrase candidate providers (built-in dictionary files, spell hints, external callbacks).
- **Important symbols/configuration**:
  - `BuiltInQuickPhraseProvider::reloadConfig()` loads:
    - `data/QuickPhrase.mb`
    - `data/quickphrase.d/*.mb` unless matching `.disable` file exists.
  - `load(int fd)` parser: trims, UTF-8 validates, splits key/value, unescapes value, inserts into `multimap`.
  - `SpellQuickPhraseProvider::populate(...)`:
    - gated by `enableSpell`
    - chooses IM language or fallback language if dict exists
    - skips URL-like tokens (`.@/+%`)
    - uses `ISpell::hint(...)`
  - `CallbackQuickPhraseProvider::populate(...)` runs V2 then legacy callbacks; `false` stops chain.
- **Dependencies**: StandardPaths, fd stream buffer, UTF-8/string utilities, Spell addon public API.
- **Integration role**: Supplies candidates used by `QuickPhrase::updateUI`; defines lookup and augmentation behavior.
- **Risks**:
  - Dictionary loading order and `multimap` prefix iteration can affect candidate ordering.
  - Silent skip on invalid lines/UTF-8 may hide data issues.
  - Spell availability and dictionary checks can produce language-dependent behavior variance.
- **Study notes**: The `false` return as “stop processing” is a critical control signal across all provider types.

---

### FILE: `sources/input/fcitx5/src/modules/quickphrase/quickphraseprovider.h`
- **Purpose**: Provider abstraction and concrete provider class declarations.
- **Important symbols/configuration**:
  - `QuickPhraseProvider` interface with `populate(...) -> bool`.
  - `BuiltInQuickPhraseProvider` with internal `std::multimap<std::string, std::string>`.
  - `SpellQuickPhraseProvider` uses `FCITX_ADDON_DEPENDENCY_LOADER(spell, ...)`.
  - `CallbackQuickPhraseProvider` uses `HandlerTable` for both legacy and V2 callbacks.
- **Dependencies**: Fcitx addon manager/instance, connectable object, handler tables, public quickphrase API types.
- **Integration role**: Defines extension pipeline contract consumed by core module.
- **Risks**:
  - Shared `populate` bool semantics are easy to misinterpret (continue vs terminate provider chain).
  - Dual callback tables increase maintenance surface.
- **Study notes**: Keep this header and `quickphrase_public.h` aligned when evolving action/callback semantics to avoid ABI/API drift.

