# Research: sources/input/fcitx5/src/lib/fcitx-config/Fcitx5ConfigConfig.cmake.in

Source group: `group-022569-0c91826813a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/CMakeLists.txt`
- **Purpose:** Defines how `libFcitx5Config` is built, versioned, exported, and installed.
- **Important symbols/configuration:** `FCITX_CONFIG_SOURCES`, `FCITX_CONFIG_HEADERS`, `ENABLE_DBUS` conditional, `ecm_setup_version(... SOVERSION 6)`, alias target `Fcitx5::Config`.
- **Dependencies:** Public link to `Fcitx5::Utils`; optional DBus helper sources.
- **Integration role:** Produces CMake package files and pkg-config metadata so downstream projects can consume the config library.
- **Risks:** ABI/versioning correctness depends on `SOVERSION` and generated export header consistency; conditional DBus build changes API surface.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/Fcitx5Config.pc.in`
- **Purpose:** pkg-config manifest template for non-CMake consumers.
- **Important symbols/configuration:** `Requires: Fcitx5Utils`, `Cflags` include root, `Libs: -lFcitx5Config`.
- **Dependencies:** Tied to install paths from CMake substitution variables.
- **Integration role:** Enables compiler/linker flag discovery via `pkg-config`.
- **Risks:** If install dirs/version substitutions drift, downstream builds may break.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/Fcitx5ConfigConfig.cmake.in`
- **Purpose:** CMake package config for `find_package(Fcitx5Config)`.
- **Important symbols/configuration:** `find_dependency(Fcitx5Utils @FCITX_VERSION@)`, inclusion of exported targets file.
- **Dependencies:** Requires matching `Fcitx5Utils` version.
- **Integration role:** Primary CMake integration point for external consumers.
- **Risks:** Strict version pin can cause dependency-resolution friction across mixed installations.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/configuration.cpp`
- **Purpose:** Implements `Configuration` container behavior over registered options.
- **Important symbols/configuration:** `ConfigurationPrivate` (`optionsOrder_`, `options_`), `dumpDescriptionImpl`, `load/save`, `syncDefaultValueToCurrent`.
- **Dependencies:** `OptionBase` hierarchy, `RawConfig`, `stringutils::join`, RTTI (`dynamic_cast` to V2/V3).
- **Integration role:** Core orchestration for serializing/deserializing structured config and generating schema-like descriptions.
- **Risks:** Heavy use of `assert` assumes consistent option registration; comment/behavior mismatch for `load(partial)` semantics; dead code after `return` in `compareHelper`.
- **Study notes:** Unique sub-config type naming is path-based (`$`-joined) to avoid collisions in nested configs.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/configuration.h`
- **Purpose:** Declares abstract `Configuration` API and macros to define concrete config classes.
- **Important symbols/configuration:** `FCITX_CONFIGURATION*` macros, `typeName()` contract, `load/save/dumpDescription`.
- **Dependencies:** `option.h`, `rawconfig.h`, export/private macros.
- **Integration role:** Public extension surface for module-specific configuration structs.
- **Risks:** Macro-generated classes hide complexity; easy to misuse copy/equality semantics if options are not registered consistently.
- **Study notes:** Friend relationship with `OptionBase` enforces option registration through `addOption`.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/dbushelper.cpp`
- **Purpose:** Converts between `RawConfig` trees and DBus-friendly variant structures; emits DBus config description tuples.
- **Important symbols/configuration:** `variantFillRawConfig`, `rawConfigToVariant`, `variantToRawConfig`, `dumpDBusConfigDescription`.
- **Dependencies:** `fcitx-utils/dbus::Variant`, `DBusVariantMap`, `Configuration`.
- **Integration role:** Bridge layer for remote config introspection/editing over DBus.
- **Risks:** Signature handling only recognizes `"s"` and `"a{sv}"`; unknown signatures are silently ignored.
- **Study notes:** Empty-string dict key encodes node value when node also has children.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/dbushelper.h`
- **Purpose:** Public DBus conversion/type declarations.
- **Important symbols/configuration:** `DBusVariantMap`, `DBusConfigOption` `(sssva{sv})`, `DBusConfig` `a(sa(sssva{sv}))`.
- **Dependencies:** DBus message/variant types, `Configuration`, `RawConfig`.
- **Integration role:** Defines wire-compatible type aliases used by DBus interfaces.
- **Risks:** Tuple-field positional semantics are brittle; changes require strict compatibility care.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/enum.h`
- **Purpose:** Macro framework for enum serialization, description dumping, and optional i18n annotations.
- **Important symbols/configuration:** `FCITX_CONFIG_ENUM`, `FCITX_CONFIG_ENUM_NAME`, `FCITX_CONFIG_ENUM_NAME_WITH_I18N`.
- **Dependencies:** `RawConfig`, utility macros, `stringutils::literalEqual`.
- **Integration role:** Standardizes enum option marshalling and UI metadata generation.
- **Risks:** Macro misuse can create subtle compile/runtime mismatches; mapping is index-based, so enum reordering is breaking.
- **Study notes:** I18N variant validates raw vs localized arrays with `static_assert`.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/iniparser.cpp`
- **Purpose:** INI read/write implementation for `RawConfig` and `Configuration`, including safe-save via standard paths.
- **Important symbols/configuration:** `readFromIni` overload set, `writeAsIni`, `readAsIni`, `safeSaveAsIni`, line-number tracking.
- **Dependencies:** `fdstreambuf`, `StandardPaths`, escaping helpers, filesystem path API.
- **Integration role:** Main persistence format layer for fcitx config files.
- **Risks:** Parser is permissive and silently skips malformed escaped values; comment handling only preserves single-line comments on write.
- **Study notes:** Section headers map to slash paths; recursive writer emits grouped sections plus leaf entries.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/iniparser.h`
- **Purpose:** Public API for INI IO and convenience wrappers.
- **Important symbols/configuration:** fd/FILE/stream overloads, `StandardPathsType` overloads, backward-compatible templates via `StandardPathsTypeConverter`.
- **Dependencies:** `RawConfig`, `Configuration`, standard paths headers.
- **Integration role:** Stable IO interface used by callers with different path/type APIs.
- **Risks:** Overload/template combinations can be ambiguous in edge call sites.
- **Study notes:** Stream-based APIs are newer (`since 5.1.13`), useful for tests and non-file backends.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/iniparser_deprecated.cpp`
- **Purpose:** Legacy compatibility wrappers using deprecated `StandardPath`.
- **Important symbols/configuration:** Deprecated exports for `readAsIni`/`safeSaveAsIni` with `StandardPath::Type`.
- **Dependencies:** old `fcitx-utils/standardpath.h`, POSIX open flags.
- **Integration role:** Transitional ABI/API bridge for older consumers.
- **Risks:** Technical debt; needs eventual removal and may mask migration urgency.
- **Study notes:** Build system explicitly suppresses deprecation warnings for this file when configured.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/marshallfunction.cpp`
- **Purpose:** Concrete marshalling/unmarshalling implementations for core option value types.
- **Important symbols/configuration:** overloads for `bool/int/string/SemanticVersion/Key/Color/I18NString/Configuration`.
- **Dependencies:** `Color`, `Key`, `SemanticVersion`, `I18NString`, parsing utilities.
- **Integration role:** Serialization backbone used by `Option<T>` default marshaller.
- **Risks:** Some decoders accept broad input (`Key` constructor always “succeeds” path); parse failures for strict types reset options upstream.
- **Study notes:** `I18NString` stores localized forms as sibling keys like `name[locale]`.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/marshallfunction.h`
- **Purpose:** Declares marshalling API and template specializations for `vector` and `optional`.
- **Important symbols/configuration:** `marshallOption`/`unmarshallOption` overload set; templates use indexed children (`0..n`) and `"Value"` key for optionals.
- **Dependencies:** `RawConfig`, util data types, `<optional>/<vector>`.
- **Integration role:** Generic conversion layer leveraged by typed options and constraints.
- **Risks:** Vector decode stops at first missing index (sparse inputs truncate tail); optional schema is structural and version-sensitive.
- **Study notes:** Template behavior is deterministic and simple, making it easy to reason about schema evolution constraints.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/option.cpp`
- **Purpose:** Implements base option behaviors and external/subconfig special option types.
- **Important symbols/configuration:** `OptionBase` ctor path validation, `ExternalOption`, `SubConfigOption`.
- **Dependencies:** `Configuration::addOption`, `RawConfig`.
- **Integration role:** Runtime registration and metadata primitives for all option instances.
- **Risks:** Throws on invalid path (`/` forbidden) and duplicate path (via `Configuration`), so caller construction order/error handling matters.
- **Study notes:** `ExternalOption` intentionally skips save and stores launch metadata in description only.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/option.h`
- **Purpose:** Main typed option framework: constraints, annotations, marshalling, value mutation helpers.
- **Important symbols/configuration:** `Option<T,...>`, `NoConstrain`, `IntConstrain`, `KeyConstrain`, `HideInDescription`, `MutableOption`, aliases like `KeyListOption`.
- **Dependencies:** `option_details.h`, `marshallfunction.h`, `optiontypename.h`, `flags/key` utils.
- **Integration role:** Central DSL-like API for defining config schema + validation + UI hints.
- **Risks:** Template complexity can increase compile-time and obscure diagnostics; `mutable Annotation` implies stateful annotations must be careful about const methods.
- **Study notes:** `subConfigSkeleton()` auto-materializes nested `Configuration` types, including list element skeleton for vector-of-configs.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/option_details.h`
- **Purpose:** Declares abstract option base classes and shared type traits.
- **Important symbols/configuration:** `OptionBase`, `OptionBaseV2`, `OptionBaseV3`, `RemoveVector`, default `dumpDescriptionHelper`.
- **Dependencies:** `RawConfig`, export macros, forward-declared `Configuration`.
- **Integration role:** ABI-stable polymorphic layer under templated `Option<T>`.
- **Risks:** Versioned base classes (`V2`/`V3`) indicate ABI evolution pressure; RTTI assumptions appear elsewhere.
- **Study notes:** `OptionBaseV3` adds non-abstract virtual function anchor (key for typeinfo/vtable behavior on some systems).

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/optiontypename.h`
- **Purpose:** Maps C++ value types to config type strings used in metadata.
- **Important symbols/configuration:** `FCITX_SPECIALIZE_TYPENAME`, `OptionTypeName` specializations for vector/enum/optional.
- **Dependencies:** basic/util types (`Key`, `Color`, `SemanticVersion`, `I18NString`).
- **Integration role:** Drives `Option<T>::typeString()` and schema description output.
- **Risks:** Missing specialization for custom non-Configuration/non-enum types causes compile-time dependency on `configTypeNameHelper`.
- **Study notes:** Composite types encode as `"List|..."` and `"Optional|..."`, enabling simple type introspection downstream.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/rawconfig.cpp`
- **Purpose:** Implements hierarchical raw config tree with ordered children, traversal, copy, detach, and logging.
- **Important symbols/configuration:** `RawConfigPrivate`, path traversal via `/`, `OrderedMap` storage, `visitSubItems`, `visitItemsOnPath`, `detach`.
- **Dependencies:** `fcitx-utils` private helpers (`QPtrHolder`, `OrderedMap`, logging macros).
- **Integration role:** Fundamental in-memory representation shared by parser, option marshalling, and DBus conversion.
- **Risks:** Path parsing semantics make malformed paths easy to mishandle (`remove` rejects edge forms); copying deep trees can be expensive.
- **Study notes:** Child order is preserved, which is important for deterministic output and predictable UI ordering.

## FILE: `sources/input/fcitx5/src/lib/fcitx-config/rawconfig.h`
- **Purpose:** Public API for the `RawConfig` tree abstraction.
- **Important symbols/configuration:** `get/remove/removeAll`, `valueByPath/setValueByPath`, traversal callbacks, equality operator.
- **Dependencies:** shared_ptr/function/string utilities, logging API.
- **Integration role:** External and internal common data model for config IO and transformation layers.
- **Risks:** Mutable tree API allows structural changes during traversal if callers are careless.
- **Study notes:** `operator[]` auto-creates path nodes, which is convenient but can hide accidental writes during reads.

