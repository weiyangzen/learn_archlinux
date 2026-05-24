# Research: sources/input/fcitx5/src/modules/emoji/emoji.conf.in.in

Source group: `group-022594-6aba735c1c70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/modules/emoji/CMakeLists.txt`
- **Purpose:** Build/package the `emoji` addon module when `ENABLE_EMOJI` is enabled, and generate/export addon metadata.
- **Important config/symbols:** `ENABLE_EMOJI`, `add_fcitx5_addon(emoji emoji.cpp)`, `target_link_libraries(... Fcitx5::Core ZLIB::ZLIB)`, `fcitx5_translate_desktop_file`, `fcitx5_export_module`.
- **Dependencies:** Fcitx5 core CMake macros/tooling, zlib, generated `emoji.conf`, and `data` subdirectory assets.
- **Integration role:** Produces installable module binary + addon config under Fcitx install dirs; exports public header `emoji_public.h` for cross-addon calls.
- **Risks/study notes:** `configure_file`/`fcitx5_export_module` are outside the `if (ENABLE_EMOJI)` block; verify macro behavior when module is disabled and target `emoji` is absent.

### `sources/input/fcitx5/src/modules/emoji/emoji.conf.in.in`
- **Purpose:** Template for addon descriptor consumed at build/install time.
- **Important config/symbols:** `[Addon]` metadata (`Name=Emoji`, `Library=libemoji`, `Category=Module`, `OnDemand=True`), version/type placeholders.
- **Dependencies:** `@PROJECT_VERSION@`, `@FCITX_ADDON_TYPE@` substitution and desktop-file translation pipeline.
- **Integration role:** Declares runtime-loadable addon identity and dependency on `core`.
- **Risks/study notes:** `Library=libemoji` must stay consistent with produced artifact naming; dependency pinning to project version may tighten compatibility expectations.

### `sources/input/fcitx5/src/modules/emoji/emoji.cpp`
- **Purpose:** Implements emoji dictionary loading, parsing, caching, query APIs, and addon factory registration.
- **Important symbols/configuration:** `EmojiParser`, `readInt32`, `readString`, `Emoji::check/query/prefix/loadEmoji`, `languageMap` (`zh_*` remaps), `filterMap` (language-specific annotation filters), `FCITX_ADDON_FACTORY_V2`.
- **Dependencies:** zlib `uncompress`, fcitx utils (`safeRead`, UTF-8 validation/length, `StandardPaths`, `findValue`, logging), addon framework (`AddonInstance`, `AddonFactory`).
- **Integration role:** Loads `emoji/data/<lang>.dict` from package data, builds `EmojiMap` (`annotation -> emoji list`), serves consumers through exported addon functions.
- **Risks:** Untrusted dict header controls `expectedSize` allocation (memory pressure risk); decompressed length `len` is not explicitly checked against `expectedSize`; parser exceptions collapse to generic load failure. Cached map mutation appears unsynchronized (assess thread model expectations).
- **Study notes:** Binary format is: `[u32 expectedSize][zlib payload]`, payload starts with emoji count, then emoji string + annotation list; insertion logic intentionally caps per-annotation results to ~1–2 emojis for specificity.

### `sources/input/fcitx5/src/modules/emoji/emoji.h`
- **Purpose:** Internal class definition for the emoji addon implementation.
- **Important symbols/configuration:** `using EmojiMap = std::map<std::string, std::vector<std::string>>;`, class `Emoji final : AddonInstance`, private `langToEmojiMap_` cache, `FCITX_ADDON_EXPORT_FUNCTION(...)`.
- **Dependencies:** Fcitx addon base (`addoninstance.h`) and public ABI declarations (`emoji_public.h`).
- **Integration role:** Bridges internal logic and exported addon-callable API surface.
- **Risks/study notes:** Cache lifetime is process-long via member map; pointer returns rely on map stability semantics. Header uses `std::unordered_map` without direct include here (likely transitive include today; brittle if includes change).

### `sources/input/fcitx5/src/modules/emoji/emoji_public.h`
- **Purpose:** Public function declarations for other components to call emoji addon APIs through Fcitx addon mechanism.
- **Important symbols/configuration:** `FCITX_ADDON_DECLARE_FUNCTION` for `check`, `query`, `prefix` signatures.
- **Dependencies:** `<fcitx/addoninstance.h>`, STL functional/string/vector types.
- **Integration role:** Defines addon ABI contract used by callers at compile-time while dispatching through addon runtime.
- **Risks/study notes:** `query` returns reference to internal vector; callers must treat lifetime as addon-owned and non-persistent across module unload/reload assumptions.

