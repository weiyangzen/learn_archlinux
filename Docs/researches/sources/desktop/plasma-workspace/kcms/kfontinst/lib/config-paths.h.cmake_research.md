# Research: sources/desktop/plasma-workspace/kcms/kfontinst/lib/config-paths.h.cmake

Source group: `group-012575-9d6920367c19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/CMakeLists.txt`
- **Purpose:** Builds two shared libraries: core `kfontinst` and UI/rendering `kfontinstui`; also generates `config-paths.h`.
- **Important symbols/config:** `kfontinst_LIB_SRCS`, `kfontinstui_LIB_SRCS`, `configure_file(config-paths.h.cmake ...)`, version/SOVERSION from project values.
- **Dependencies:** `kfontinst` links KDE I18n/KIOCore + Fontconfig + FreeType + Qt Xml/Gui; `kfontinstui` links KIOCore/KIOWidgets, X11/Xft, `Qt::GuiPrivate`, and `kfontinst`.
- **Integration role:** Defines ABI artifacts consumed by other kfontinst components and install targets.
- **Risks:** `Qt::GuiPrivate` and direct X11/Xft links increase platform fragility and API-churn risk (especially non-X11 environments).
- **Study notes:** `config-paths.h` is the injection point for install-time libexec path.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/Family.cpp`
- **Purpose:** XML-backed `Family` model implementation plus DBus serialization for `Family` and `Families`.
- **Important symbols/config:** `Family(QDomElement,bool)`, `toXml(bool,QTextStream&)`, DBus `operator<<`/`operator>>`.
- **Dependencies:** `Style`, `Misc::encodeText`, XML constants from `XmlStrings.h`, Qt DOM/DBus/Text.
- **Integration role:** Bridges font family/group data between persistent XML state and IPC transport.
- **Risks:** Constructor accepts both `family` and `name` attributes and last one wins; malformed XML could silently override.
- **Study notes:** `toXml` behavior differs for disabled mode (no `<family>` wrapper, style entries carry family attr).

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/Family.h`
- **Purpose:** Declares `Family` container and `Families` wrapper (`isSystem` + set of families).
- **Important symbols/config:** `mutable StyleCont m_styles`, const mutators (`add/remove/setStyles`), `qHash(Family)` by name.
- **Dependencies:** `Style`, Qt DBus/meta-type/set.
- **Integration role:** Canonical in-memory family abstraction used across XML parsing and DBus IPC.
- **Risks:** Const methods mutating `mutable` state can hide side effects and complicate thread-safety/reasoning.
- **Study notes:** Equality/hash are name-based only; distinct style sets under same name collapse in `QSet`.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/Fc.cpp`
- **Purpose:** Fontconfig utility layer: URL encoding/decoding, style packing/parsing, naming helpers, FcPattern extraction, bitmap-font detection.
- **Important symbols/config:** `encode/decode/getFile/getIndex`, `createStyleVal/decomposeStyleVal`, `createStyleName`, `weight/width/slant/spacing`, `bitmapsEnabled()`.
- **Dependencies:** Fontconfig + FreeType API, KLocalizedString constants (`KfiConstants`), Qt URL/query/text.
- **Integration role:** Normalizes style metadata and names between UI, XML, and fontconfig runtime queries.
- **Risks:** Hard-coded rounding and string parsing can diverge from upstream font naming; duplicated `KFI_WEIGHT_BLACK` branch suggests maintenance bug.
- **Study notes:** Compile-time flags (`KFI_HAVE_OBLIQUE`, `KFI_HAVE_MEDIUM_WEIGHT`, display flags) intentionally trade fidelity for UI consistency.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/Fc.h`
- **Purpose:** Public API/compat macros for `KFI::FC`.
- **Important symbols/config:** Legacy fontconfig compatibility (`KFI_FC_NO_WIDTHS`, `KFI_FC_LIMITED_WEIGHTS`), width constants aliases, exported helper declarations.
- **Dependencies:** `Misc.h`, Fontconfig headers, Qt `QUrl`.
- **Integration role:** Single include surface for style conversion and FcPattern helpers used by multiple compilation units.
- **Risks:** Macro remapping of fontconfig constants can create subtle behavior differences across FC versions.
- **Study notes:** Style value packs `(weight,width,slant)` into 24 bits (`8+8+8`), with `0xFF` sentinel semantics.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/FcEngine.cpp`
- **Purpose:** Main Xft-based rendering engine for previews/thumbnails/glyph grids and font probing.
- **Important symbols/config:** `CFcEngine` methods (`drawPreview`, overloaded `draw`, `parse`, `getSizes`, `getFont`, `isCorrect`), nested `Xft` helper class, static `theirFcDirty`.
- **Dependencies:** X11/Xft/Xrender, FreeType via Xft lock face, Fontconfig, Qt GUI/image/painter, KDE config/i18n.
- **Integration role:** Produces visual artifacts shown by font installer/viewer flows; handles installed and file-based fonts.
- **Risks:** X11-centric path (`QX11Info`, `XOpenDisplay`) with explicit Wayland TODOs; possible display lifetime leak; `readConfig` discards returned value; color channel assignments in `Xft::init` set blue from green (likely typo).
- **Study notes:** Falls back from string preview to glyph enumeration when charset coverage is poor; caches added font files and conditionally reinitializes fontconfig.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/FcEngine.h`
- **Purpose:** Declares rendering API and state for font preview generation.
- **Important symbols/config:** `TRange`, `TChar`, draw overloads, zoom helpers (`alphaSizeIndex`), static scalable sizes/default alpha size.
- **Dependencies:** Qt color/font/rect/list, Fontconfig types, forward-declared Xft structs, `KConfig`.
- **Integration role:** Public interface for consumers needing previews, glyph maps, or `QFont` conversion from style values.
- **Risks:** Stateful object (`m_name/m_style/m_sizes`) means call order matters; not obviously thread-safe.
- **Study notes:** `setDirty()` is global invalidation hook for fontconfig cache reload behavior.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/File.cpp`
- **Purpose:** XML-backed font file record (`path`, `foundry`, face index) with DBus serialization.
- **Important symbols/config:** local `expandHome`, `File(QDomElement,bool disabled)`, `toXml(bool disabled)`.
- **Dependencies:** `Misc` filesystem helpers/home contraction, XML string constants, Qt DOM/text.
- **Integration role:** Lowest-level element inside `Style`/`Family` persistence and IPC payloads.
- **Risks:** Disabled-mode load logic depends on filesystem existence; missing files are silently dropped in that path.
- **Study notes:** `toXml` only emits entries in disabled mode when file is hidden (`.`-prefixed basename).

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/File.h`
- **Purpose:** Declares `File` value object and set/hash semantics.
- **Important symbols/config:** `equalIndex(a,b)` treats indices `0/1` as equivalent; equality compares normalized index + path; `qHash` only on path.
- **Dependencies:** Qt DBus/meta-type/set.
- **Integration role:** Dedup key for style file membership.
- **Risks:** Multi-face files can collide/dedup unexpectedly because hash ignores index and equality coalesces low indices.
- **Study notes:** Serialization operators are external, matching other model classes for DBus transport.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/KfiConstants.h`
- **Purpose:** Central constants for app identity, protocol keys, config keys, style sentinels, and localized style labels.
- **Important symbols/config:** `KFI_*` protocol/query keys, `KFI_NO_STYLE_INFO`, `KFI_NULL_SETTING`, `ESpecial`, `EUdsExtraEntries`, localized weight/width/slant/spacing names.
- **Dependencies:** KDE i18n (`KLazyLocalizedString`), KIO UDSEntry, Qt Latin1 string helpers.
- **Integration role:** Shared vocabulary across KIO protocol, XML, rendering, and UI labels.
- **Risks:** Macro-heavy style and mixed constexpr/macros can obscure type safety.
- **Study notes:** `KFI_ROOT_CFG_DIR` and default system font folder encode system-level layout assumptions.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/Misc.cpp`
- **Purpose:** General utility layer for path handling, permissions, execution helpers, XML escaping, font file classification, and filename mapping.
- **Important symbols/config:** `createDir/setFilePerms`, `doCmd`, `getAssociatedFiles`, `check/checkExt`, `isBitmap/isMetrics`, `encodeText`, `getFontFileMap`, `app`.
- **Dependencies:** POSIX stat/access/chmod/umask, Qt Core (QDir/QProcess/QUrlQuery/QTemporaryFile/etc), generated `config-paths.h`.
- **Integration role:** Cross-cutting helper library used by parsing, install operations, and executable discovery.
- **Risks:** `doCmd` is synchronous and limited to 3 args; potential blocking and limited error surface. Manual path/string transforms require careful edge-case handling.
- **Study notes:** `getFontFileMap` disambiguates duplicate basenames across directories by trimming common path prefixes.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/Misc.h`
- **Purpose:** Public declarations for `Misc` utilities and `TFont` transport struct.
- **Important symbols/config:** file/dir permission enums, `TFont`, existence/writable helpers, hiding/unhiding names, package detection, serialization operators.
- **Dependencies:** POSIX headers, Qt Core (`QFile`, `QUrl`, `QDataStream`), `KfiConstants`.
- **Integration role:** Shared helper API consumed throughout kfontinst core/UI modules.
- **Risks:** Header declares functions not shown in this chunk (`linkedTo`, `encodeText` overload with `QTextStream`), so full behavior depends on other translation units.
- **Study notes:** `isPackage` relies on suffix match against `.fonts.zip` constant length.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/Style.cpp`
- **Purpose:** XML-backed style record implementation (style value, scalable flag, writing systems, file set) plus DBus serialization.
- **Important symbols/config:** `Style(QDomElement,bool)`, `toXml(bool,const QString&)`, use of `FC::createStyleVal` and `WritingSystems`.
- **Dependencies:** `Fc`, `File`, `WritingSystems`, XML constants, Qt DOM/string/text.
- **Integration role:** Middle layer between family and file objects; carries style identity and coverage metadata.
- **Risks:** Invalid numeric attrs silently fall back to `KFI_NULL_SETTING`; style may be less specific than source XML intended.
- **Study notes:** Emits compact single-file XML form (`<font ... path=.../>`) vs expanded multi-`<file>` form.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/Style.h`
- **Purpose:** Declares `Style` model and set/hash semantics.
- **Important symbols/config:** `m_value` as identity (`operator==` + `qHash`), mutable members with const mutators (`add/remove/setFiles/...`).
- **Dependencies:** `File`, Qt DBus/meta-type/set.
- **Integration role:** Reusable style container for persistence, lookup, and IPC.
- **Risks:** Equality only on `m_value`; different file sets/writing systems for same style value collapse in `QSet`.
- **Study notes:** Designed for merging metadata around a style key rather than strict structural identity.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/WritingSystems.cpp`
- **Purpose:** Maps fontconfig language/charset data to Qt writing-system bitmask and back.
- **Important symbols/config:** singleton via `Q_GLOBAL_STATIC`, `get(FcPattern*)`, `get(QStringList)`, `getLangs(qulonglong)`, static mapping tables and sample chars.
- **Dependencies:** Qt `QFontDatabase`, Fontconfig langset/charset APIs.
- **Integration role:** Supplies language coverage info attached to `Style` XML/DBus metadata.
- **Risks:** Mapping tables are static and curated; may lag newer scripts/language tags.
- **Study notes:** Uses charset probing for scripts Fontconfig language tags don’t represent well (e.g., Ogham/Runic).

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/WritingSystems.h`
- **Purpose:** Declares `WritingSystems` helper API and internal map storage.
- **Important symbols/config:** singleton access `instance()`, overloads for pattern and lang-list conversion.
- **Dependencies:** Fontconfig types, Qt map/stringlist.
- **Integration role:** Lightweight service object for style language metadata encoding/decoding.
- **Risks:** Bitmask storage in `qulonglong` ties max representable writing-system count to 64 bits.
- **Study notes:** Constructor prebuilds lang-tag to bit mappings used by both parse and emit paths.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/XmlStrings.h`
- **Purpose:** Centralizes XML tag/attribute constants for fontlist serialization.
- **Important symbols/config:** `FONT_TAG`, `FILE_TAG`, `PATH_ATTR`, `WEIGHT_ATTR`, `LANGS_ATTR`, `LANG_SEP`, etc.
- **Dependencies:** Qt `QLatin1String`.
- **Integration role:** Keeps XML read/write code in `Family/Style/File` synchronized on string literals.
- **Risks:** Mixed macro and constexpr constants; accidental misuse of plain macros is possible.
- **Study notes:** `SYSTEM_ATTR`/`FONTLIST_TAG` remain macros, unlike most newer constexpr entries.

## FILE: `sources/desktop/plasma-workspace/kcms/kfontinst/lib/config-paths.h.cmake`
- **Purpose:** CMake template generating install-path constant header.
- **Important symbols/config:** `KFONTINST_LIBEXEC_DIR` from `${CMAKE_INSTALL_FULL_LIBEXECDIR}`.
- **Dependencies:** CMake configure step; consumed by `Misc::app()`.
- **Integration role:** Runtime executable discovery (notably libexec-installed helpers).
- **Risks:** Wrong install prefix/libexec dir at build time propagates to runtime binary lookup failures.
- **Study notes:** This is generated into build dir and must be included before using `KFONTINST_LIBEXEC_DIR`.

