# Research: sources/desktop/plasma-desktop/emojier/emojiersettings.kcfgc

Source group: `group-011815-82e24c40bddf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/emojier/CMakeLists.txt`
- **Purpose:** Builds the `org.kde.plasma.emoji` QML module/plugin and wires subcomponents (`data`, `app`).
- **Important symbols/configuration:** `TRANSLATION_DOMAIN`, `ecm_add_qml_module(EmojierDeclarativePlugin)`, logging category `EMOJIER_LOG`, generated KConfig class from `emojiersettings.kcfgc`.
- **Dependencies:** Qt (`Qml`, `Gui`), KDE Frameworks (`KF6::ConfigGui`, `KF6::I18n`), ECM macros.
- **Integration role:** Central build entry for the emojier plugin; ensures sources, logging, settings codegen, and QML module finalization are consistent.
- **Risks:** Build/runtime mismatch if generated settings or QML plugin metadata diverge; translation domain must stay aligned with extraction and runtime lookup.
- **Study notes:** `add_subdirectory(data)` and `add_subdirectory(app)` imply data generation/installation and a runnable app layer are split from core plugin code.

### `sources/desktop/plasma-desktop/emojier/Messages.sh`
- **Purpose:** Extracts translatable strings into `org.kde.plasma.emojier.pot`.
- **Important symbols/configuration:** Uses `$XGETTEXT`, scans `*.cpp` and `*.qml`, outputs to `$podir`.
- **Dependencies:** Translation tooling environment variables and gettext tooling expected by KDE i18n workflow.
- **Integration role:** Connects source strings to localization pipeline.
- **Risks:** Shell quoting/backtick style is brittle; missing files or env vars silently degrade extraction quality.
- **Study notes:** Only C++/QML are scanned; any strings in other file types would need explicit inclusion.

### `sources/desktop/plasma-desktop/emojier/emojicategory.cpp`
- **Purpose:** Provides localized emoji category names as a static list.
- **Important symbols/configuration:** `getCategoryNames()`, `kli18nc("Emoji Category", ...)`, static `QStringList` with 10 categories.
- **Dependencies:** `KLazyLocalizedString`, Qt string containers.
- **Integration role:** Maps numeric emoji category IDs to user-facing category labels.
- **Risks:** Category ordering must stay synchronized with dictionary category IDs; mismatch breaks labeling.
- **Study notes:** Uses untranslated text extraction path from lazy localized strings, likely for later translation handling in UI context.

### `sources/desktop/plasma-desktop/emojier/emojicategory.h`
- **Purpose:** Declares category-name accessor used by emoji models/dictionary.
- **Important symbols/configuration:** `const QStringList &getCategoryNames();`.
- **Dependencies:** `KLocalizedString`, `QStringList`.
- **Integration role:** Shared interface for category translation lookup.
- **Risks:** Minimal; ABI/API stability matters if used across compilation units.
- **Study notes:** Small header, but semantically critical because category lookup is centralized.

### `sources/desktop/plasma-desktop/emojier/emojidict.cpp`
- **Purpose:** Loads compressed binary emoji dictionaries and merges localized/fallback data, including skin-tone and two-tone variants.
- **Important symbols/configuration:** `Emoji::categoryName()`, `replaceEmoji(...)`, `EmojiDict::load(path)`, `QDataStream::Qt_5_15`, little-endian enforcement, variant index bookkeeping.
- **Dependencies:** Qt I/O/serialization (`QFile`, `QDataStream`, `qUncompress`), logging category `EMOJIER_LOG`, category helper.
- **Integration role:** Core data ingestion path feeding UI models with normalized emoji entries and variant metadata.
- **Risks:** Variant bookkeeping is index-sensitive; malformed/incomplete dictionaries trigger fallback flattening behavior and warning logs. Binary format compatibility is manually constrained and fragile if producer changes.
- **Study notes:** Merge strategy preserves English order while overlaying localized fields; fallback description retention is explicit during replacement.

### `sources/desktop/plasma-desktop/emojier/emojidict.h`
- **Purpose:** Defines emoji data structures, tone constants, deserialization operator, and dictionary container.
- **Important symbols/configuration:** `Tone` alias from `EmojierSettings::SkinTone`, `SKIN_TONE_COUNT`, `TWO_TONE_PAIR_PERMUTATIONS`, `ToneChars` Unicode modifiers, `operator>>(QDataStream&, Emoji&)`.
- **Dependencies:** Generated settings enum (`emojiersettings.h`), Qt containers/streaming.
- **Integration role:** Shared schema contract between dictionary loader and models.
- **Risks:** Tone detection logic depends on Unicode codepoint counting and assumptions about modifier composition; unusual emoji sequences may be classified as `HasNoVariants`.
- **Study notes:** Stream format stores UTF-8 bytes and annotation byte arrays, then computes tone type from content rather than serialized explicit tone field.

### `sources/desktop/plasma-desktop/emojier/emojierplugin.cpp`
- **Purpose:** Implements QML-facing models and filters for emoji display, category filtering, search, recent history, skin-tone selection, two-tone picker, and clipboard copy helper.
- **Important symbols/configuration:** `AbstractEmojiModel`, `EmojiModel`, `TwoToneEmojiModel`, `RecentEmojiModel`, `CategoryModelFilter`, `SearchModelFilter`, `CopyHelperPrivate`, locale dictionary fallback chain (`locale -> generic -> en`), max recent size `50`.
- **Dependencies:** Qt model/view, QML registration, clipboard APIs, `QStandardPaths`, dictionary/settings classes.
- **Integration role:** Runtime behavior layer connecting dictionary data and persisted settings to QML UI interaction.
- **Risks:** Two-tone indexing and mapping tables are tightly coupled to constant sizes/order; out-of-range risks if dictionary assumptions break. `recent` and `recentDescriptions` rely on aligned list lengths. Locale fallback logic depends on installed dict availability.
- **Study notes:** Search includes tooltip, fallback description, and annotations; category filter treats `"All"` and `"Recent"` as pass-through UI sentinel values.

### `sources/desktop/plasma-desktop/emojier/emojierplugin.h`
- **Purpose:** Declares all QML-exposed types and model APIs for the plugin.
- **Important symbols/configuration:** `QML_ELEMENT` classes, `SkinTone` enum bridge, custom roles (`CategoryRole`, `AnnotationsRole`, `FallbackDescriptionRole`, `twoToneIndexRole`), `TwoToneEmojiModel` map for per-tone ordering.
- **Dependencies:** Qt model/QML macros, dictionary/settings headers.
- **Integration role:** Public interface contract for QML consumption and MOC-generated bindings.
- **Risks:** Role naming/ID changes would break QML bindings; hardcoded two-tone sort map must track dictionary ordering rules.
- **Study notes:** `CopyHelper` exposed as QML singleton for direct clipboard actions.

### `sources/desktop/plasma-desktop/emojier/emojiersettings.kcfg`
- **Purpose:** Defines persisted state schema for emojier.
- **Important symbols/configuration:** Group `Emojier`; entries `recent`, `recentDescriptions`, enum `skinTone` with choices `HasNoVariants`, `TwoTone`, `Neutral`, `Light`, `MediumLight`, `Medium`, `MediumDark`, `Dark`; default `Neutral`.
- **Dependencies:** KDE KConfigXT code generation/runtime.
- **Integration role:** Source of truth for settings class fields and enum used across models.
- **Risks:** Enum ordering is semantically significant because code compares raw values/ranges; reordering choices can break logic.
- **Study notes:** `stateConfig="true"` indicates state-style persistence rather than static app config.

### `sources/desktop/plasma-desktop/emojier/emojiersettings.kcfgc`
- **Purpose:** Configures KConfigXT code generation for settings wrapper class.
- **Important symbols/configuration:** `ClassName=EmojierSettings`, `Mutators=true`.
- **Dependencies:** `kconfig_add_kcfg_files(...)` in CMake.
- **Integration role:** Generates `emojiersettings.h/.cpp` API used by dictionary/model code.
- **Risks:** Renaming class/file fields impacts compile-time includes and runtime config compatibility.
- **Study notes:** Minimal file, but build-critical because many core types (including `SkinTone` enum alias) depend on generated output.

