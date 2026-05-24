# Research: sources/gaming/dxvk/src/util/config/config.cpp

Source group: `group-017825-aa92669bfd2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/dxvk/src/util/config/config.cpp`

**Purpose**
- Implements DXVK runtime config resolution: built-in per-game defaults, optional hashed profiles, user config file/env parsing, typed option parsing, and config logging.
- Encodes a very large compatibility database (`g_profiles`) mapping executable-name regex patterns to option key/value overrides across D3D12/D3D11/D3D9/D3D8-era titles.

**Important symbols / configuration**
- `using ProfileList = std::vector<std::pair<const char*, Config>>`: profile table type.
- `g_profiles`: primary built-in profile table (regex path match -> `Config` overrides).
- `g_deckProfiles`: Steam Deck-specific overrides (currently Fallout 4 cap/sync tweak).
- `g_hashedProfiles`: hash-based hidden profile mechanism (currently empty placeholder).
- `findProfile(...)`: regex search against app path/name; catches `std::bad_alloc` on regex creation and logs parse failures.
- `findHashedProfile(...)`: SHA-1 of executable basename for hashed profile lookup.
- `parseUserConfigLine(...)`: parser for:
  - section headers `[name]` that toggle per-exe activation via `env::getExeName()`
  - `key = value` assignments with simple quote handling.
- `Config::getAppConfig(...)` load order:
  1. `g_deckProfiles` if `SteamDeck=1`
  2. `g_profiles`
  3. `g_hashedProfiles`
- `Config::getUserConfig(...)` sources:
  - file: `$DXVK_CONFIG_FILE` or `dxvk.conf`
  - inline env: `$DXVK_CONFIG` (semicolon-separated entries).
- Type parsing overloads:
  - `bool` (`true`/`false`)
  - `int32_t` (manual decimal parse, optional `-`)
  - `float` (manual decimal parse)
  - `Tristate` (`true`/`false`/`auto`)
  - `std::string` passthrough.

**Dependencies**
- Internal: `config.h`, `../log/log.h`, `../util_env.h`, `../sha1/sha1_util.h`.
- STL: regex, streams, containers, transform, algorithms.
- Relies on `str::format`, `str::split`, `str::topath`, and environment helpers from surrounding DXVK utility code.

**Integration role**
- Central config ingestion point used by runtime components to obtain effective option values.
- Bridges static compatibility policy (hardcoded game workarounds) with user overrides.
- Provides diagnostic visibility (`Found built-in config`, `Found config file/env`, `Effective configuration`) for support/debug workflows.

**Risks / edge cases**
- Regex matching is linear across a huge profile list and recompiles regex each lookup; startup lookup cost can grow.
- `merge` behavior (inserting only missing keys) makes caller order critical; wrong merge order silently changes precedence.
- Manual numeric parsers do not guard integer overflow.
- User config parser is intentionally simple: no escape processing, limited whitespace rules, minimal error reporting.
- Section activation compares `[section]` to `env::getExeName()` exactly; mismatched casing/path style may skip intended section.
- `findProfile` only catches `bad_alloc`, not broader `std::regex_error`.

**Study notes**
- Treat this file as both policy (massive per-title workaround catalog) and mechanism (precedence/parsing).
- For behavior tracing, focus on call-site merge order plus `getAppConfig`/`getUserConfig` load sequence.
- Profile comments are high-value operational knowledge: they encode concrete rendering/runtime failure modes and rationale for each override.

---

### FILE: `sources/gaming/dxvk/src/util/config/config.h`

**Purpose**
- Declares the `Config` API and `Tristate` utility used throughout DXVK for typed option retrieval and configuration merging.

**Important symbols / configuration**
- `enum class Tristate { Auto=-1, False=0, True=1 }`: three-state override model.
- `class Config`:
  - storage: `OptionMap` (`unordered_map<string,string>`)
  - mutation: `setOption`, `merge`
  - retrieval: templated `getOption<T>(option, fallback)`
  - sources: `getAppConfig`, `getUserConfig`
  - diagnostics: `logOptions`
  - helpers: `toLower`, typed `parseOptionValue` overload set.
- `applyTristate(bool&, Tristate)`: compact override helper preserving value on `Auto`.

**Dependencies**
- Standard only in header: `<cstdint>`, `<string>`, `<unordered_map>`.
- Implementation dependencies deferred to `config.cpp`.

**Integration role**
- Public config contract for subsystems that need feature toggles/workarounds without owning parsing/storage details.
- `getOption<T>` + fallback pattern standardizes resilient reads when option is missing or malformed.

**Risks / edge cases**
- `merge` semantics are non-overwriting by design; easy to misuse if caller expects later config to win.
- `getOption<T>` silently falls back on parse failure; robust for runtime, but can hide malformed user inputs unless logs are checked.
- Supported parse types are explicit; unsupported `T` would fail at compile time through missing overloads.

**Study notes**
- Precedence behavior is not in this header docs alone; verify call-site merge ordering in consuming code.
- `Tristate` + `applyTristate` is a recurring pattern worth tracking in feature enable/disable logic across modules.

