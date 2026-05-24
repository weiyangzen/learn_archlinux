# Research: sources/input/librime/src/rime/config/legacy_dictionary_config_plugin.cc

Source group: `group-022708-57d21195338f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/librime/src/rime/config/auto_patch_config_plugin.cc`
- **Purpose:** Auto-injects a patch dependency so each compiled config can consume `<resource>.custom:/patch` without explicit `__patch`.
- **Important symbols/config:** `remove_suffix()`, `AutoPatchConfigPlugin::ReviewCompileOutput()`, `kPatch` priority check, `.custom` and `.schema` suffix logic.
- **Dependencies:** `boost::ends_with`, `ConfigCompiler::GetDependencies/AddDependency/Push/Pop`, `PatchReference`.
- **Integration role:** Compile-phase plugin hook; runs after parsing and adds root-level patch dependency unless an explicit root `__patch` already exists.
- **Risks:** Suffix-based naming convention is brittle; only checks last dependency priority for explicit patch detection; relies on dependency ordering correctness.
- **Study notes:** Key behavior is “auto-patch everything except `.custom` resources”; this is central to user override layering.

### `sources/input/librime/src/rime/config/build_info_plugin.cc`
- **Purpose:** Writes `__build_info` metadata into linked config output, including engine version and per-resource timestamps.
- **Important symbols/config:** `RIME_VERSION`, optional `RIME_NO_TIMESTAMP`, `__build_info/timestamps`, `filesystem::last_write_time`.
- **Dependencies:** `ConfigCompiler::EnumerateResources`, `ConfigResource::loaded`, `ConfigData::file_path()`, C++ `<filesystem>`.
- **Integration role:** Link-phase plugin enrichment step for diagnostics/reproducibility metadata.
- **Risks:** Explicit TODO: casts timestamps to `int` (year-2038 risk); missing/unpersisted resources silently mapped to `0`.
- **Study notes:** Useful for cache invalidation/debug tools; timestamp availability depends on backing files.

### `sources/input/librime/src/rime/config/config_compiler.cc`
- **Purpose:** Core compile/link engine for config resources with dependency graph resolution (`__include`, `__patch`, literal patching, COW edits).
- **Important symbols/config:** `ConfigDependencyGraph`, `Reference`, `Dependency` subclasses (`IncludeReference`, `PatchReference`, `PatchLiteral`, `PendingChild`), directives (`__include/__patch/__append/__merge`), operator suffixes (`/+`, `/=`), `ResolveDependencies()`.
- **Dependencies:** `ConfigData` path split/join/index helpers, `config_compiler_impl.h` dependency interfaces, `config_data.cc` COW helpers (`TypeCheckedCopyOnWrite`, `TraverseCopyOnWrite`), Boost string helpers.
- **Integration role:** Converts parsed YAML trees plus directives into fully linked config trees; orchestrates plugin hooks at compile/link boundaries.
- **Risks:** Circular dependency detection is prefix/path-based and can be conservative; unresolved blocking deps can still allow subtree traversal (logged caveat); dependency mutation order is subtle.
- **Study notes:** Priority ordering is crucial: `PendingChild < Include < Patch`, enabling children to resolve before parent-level include/patch mutations.

### `sources/input/librime/src/rime/config/config_compiler.h`
- **Purpose:** Public interface for compiler lifecycle, dependency operations, and directive constants.
- **Important symbols/config:** `ConfigResource`, `Reference`, `ConfigCompiler::{Compile,Link,Parse,ResolveDependencies}`, directive constant strings.
- **Dependencies:** `ConfigData`, `ConfigItemRef` model, `ResourceResolver`, plugin interface.
- **Integration role:** Contract used by parser (`ConfigData`) and plugins to register/resolve config graph dependencies.
- **Risks:** Raw pointer ownership for resolver/plugin is external; behavior depends heavily on correct Push/Pop discipline.
- **Study notes:** `ConfigResource` is a writable root ref wrapper around `ConfigData`, enabling graph nodes to target resource roots like normal refs.

### `sources/input/librime/src/rime/config/config_compiler_impl.h`
- **Purpose:** Internal dependency abstraction layer and concrete dependency types.
- **Important symbols/config:** `DependencyPriority` enum (`kPendingChild`, `kInclude`, `kPatch`), `Dependency::blocking()`, structs `PendingChild`, `IncludeReference`, `PatchReference`, `PatchLiteral`.
- **Dependencies:** `ConfigItemRef` targeting, `Reference`, compiler resolve callback.
- **Integration role:** Encodes work units inserted into per-node dependency queues and resolved in priority order.
- **Risks:** Priority semantics are fragile if extended incorrectly; all mutation runs through `target` refs, so wrong targeting can misapply patches/includes.
- **Study notes:** `blocking()` excludes `PendingChild`, allowing dependency scheduling without immediate hard block at that level.

### `sources/input/librime/src/rime/config/config_component.cc`
- **Purpose:** Runtime-facing config object operations plus loader/builder component plumbing and plugin chaining.
- **Important symbols/config:** `Config` getters/setters/save/load, `ConfigComponentBase` cache (`map<string, weak<ConfigData>>`), `ConfigLoader`, `ConfigBuilder`, `MultiplePlugins`.
- **Dependencies:** `Service` resource resolvers, `ConfigData`, `ConfigCompiler`, plugin interface.
- **Integration role:** Bridges app components to shared config data; `ConfigBuilder` invokes compiler + plugins for compiled views.
- **Risks:** `IsValue/IsList/IsMap` return true on missing node (`!p || ...`) in this implementation, which may be surprising; weak-cache means reload if all handles drop.
- **Study notes:** `ConfigBuilder::LoadConfig()` compiles then links; plugin chain can short-circuit on first failure.

### `sources/input/librime/src/rime/config/config_component.h`
- **Purpose:** Declarations for `Config`, resolver providers, generic config component template, loader/builder APIs.
- **Important symbols/config:** `Config` API surface, `ConfigComponent<Loader, ResourceProvider>`, resource-provider defaults, `ConfigLoader::auto_save_`.
- **Dependencies:** Component framework (`Config::Component`), resource subsystem, config type model.
- **Integration role:** Defines injectable loader/provider architecture for normal, deployed, and user-specific config domains.
- **Risks:** Behavioral nuances (shared data, auto-save, missing-node type checks) are non-obvious from header alone.
- **Study notes:** Template component cleanly separates storage location (`ResourceProvider`) from build strategy (`Loader`).

### `sources/input/librime/src/rime/config/config_cow_ref.h`
- **Purpose:** Generic copy-on-write reference wrappers for map/list entries used during safe patch/include mutations.
- **Important symbols/config:** `ConfigCowRef<T>`, specializations for `ConfigMap` and `ConfigList`, helper `Cow(parent,key)`.
- **Dependencies:** `ConfigItemRef` polymorphism, `ConfigData::ResolveListIndex/IsListItemReference`.
- **Integration role:** Ensures node mutations clone containers before write, preventing unintended shared-structure side effects.
- **Risks:** COW happens once per ref (`copied_` flag); caller must scope refs correctly to avoid stale assumptions.
- **Study notes:** List key semantics (`@...`) are resolved centrally through `ConfigData`, so COW behavior follows same path grammar as traversal.

### `sources/input/librime/src/rime/config/config_data.cc`
- **Purpose:** YAML IO, path traversal/writes, list-index grammar, and parser-to-compiler bridge (directive parsing hooks via compiler).
- **Important symbols/config:** `LoadFromFile/SaveToFile`, `Traverse/TraverseWrite`, `SplitPath/JoinPath`, `ResolveListIndex` keywords (`next/before/after/last`), `ConvertFromYaml`, `EmitYaml`.
- **Dependencies:** `yaml-cpp`, C++ `<filesystem>`, compiler interface for directive handling (`compiler->Parse`, `Push/Pop`), COW utilities.
- **Integration role:** Materializes YAML as `ConfigItem` tree and emits YAML back; during compile, it delegates directive nodes into dependency graph instead of storing them literally.
- **Risks:** Nonexistent `.custom.yaml` is quietly tolerated (warning suppressed); list index parser accepts many forms and can insert null placeholders; scalar-quoting heuristics may alter formatting style.
- **Study notes:** Directive keys are removed from final map when `compiler->Parse()` handles them, which is key to understanding why `__include/__patch` don’t remain as ordinary config fields.

### `sources/input/librime/src/rime/config/config_data.h`
- **Purpose:** `ConfigData` storage and traversal API contract.
- **Important symbols/config:** `root`, file/modified/auto_save state, static path/index helpers.
- **Dependencies:** `ConfigItem`, optional compiler in load path.
- **Integration role:** Shared mutable backing object for `Config`, compiler resources, and reference wrappers.
- **Risks:** `auto_save_` triggers write in destructor; callers must ensure valid writable `file_path_`.
- **Study notes:** `TraverseWrite()` is the primary mutation entry for path-based writes outside compiler patch machinery.

### `sources/input/librime/src/rime/config/config_types.cc`
- **Purpose:** Implements scalar/list/map node behavior and `ConfigItemRef` typed conversion/access helpers.
- **Important symbols/config:** `ConfigValue` parsers/formatters (`GetBool/GetInt/GetDouble`), `ConfigList` vector ops, `ConfigMap` map ops, `ConfigItemRef::{ToX,AsList,AsMap}`.
- **Dependencies:** `boost::to_lower/starts_with`, `std::stoi/stod/strtoul`, `ConfigData` modified flag propagation.
- **Integration role:** Core data model semantics used by traversal, parsing, patching, and runtime reads/writes.
- **Risks:** Numeric parsing is permissive but silent on malformed cases (returns false/default); hex parsing supports `0x` only; type conversion failures degrade to defaults in `ToX`.
- **Study notes:** `ConfigItemRef::AsList/AsMap` auto-creates nodes, which can mutate tree shape implicitly during write-like access.

### `sources/input/librime/src/rime/config/config_types.h`
- **Purpose:** Type definitions for config AST (`ConfigItem`, `ConfigValue`, `ConfigList`, `ConfigMap`) and reference wrappers.
- **Important symbols/config:** `ValueType` enum, `ConfigItemRef` operator overloads (`operator[]`, assignment templating), `ConfigListEntryRef`, `ConfigMapEntryRef`.
- **Dependencies:** shared pointer aliases (`an/of`), exported ABI macros (`RIME_DLL`).
- **Integration role:** Foundation API for both internal compiler logic and external component consumers.
- **Risks:** Implicit conversions/operator overloading can hide mutation side effects; map keys are string-only by design.
- **Study notes:** `AsConfigItem` template allows assigning plain scalars directly through refs by wrapping into `ConfigValue`.

### `sources/input/librime/src/rime/config/default_config_plugin.cc`
- **Purpose:** Injects default UI sections (`menu`, `navigator`, `selector`) into schema resources from `default` config.
- **Important symbols/config:** schema suffix gate (`.schema`), `Cow(resource, "...")`, `IncludeReference{Reference{"default", section, true}}`.
- **Dependencies:** compiler include resolver and COW references.
- **Integration role:** Link-phase postprocessing to guarantee baseline schema sections when absent/partial.
- **Risks:** Optional includes can hide missing defaults; behavior only applies to schema resources.
- **Study notes:** Uses include merge semantics rather than hard overwrite, so local values can coexist with imported defaults.

### `sources/input/librime/src/rime/config/legacy_dictionary_config_plugin.cc`
- **Purpose:** Placeholder plugin for legacy dictionary config compatibility.
- **Important symbols/config:** `ReviewCompileOutput` and `ReviewLinkOutput` both TODO, currently pass-through `true`.
- **Dependencies:** plugin interface only.
- **Integration role:** Reserved extension point; currently no effect on compile/link outputs.
- **Risks:** Name implies expected migration behavior, but none is implemented.
- **Study notes:** If legacy dictionary issues exist, this file is likely intended future hook.

### `sources/input/librime/src/rime/config/legacy_preset_config_plugin.cc`
- **Purpose:** Backward-compat handling for `import_preset` fields in schema sections (`key_binder`, `punctuator`, `recognizer`).
- **Important symbols/config:** schema suffix gate, `resource->data->Traverse(".../import_preset")`, include of preset section, `bindings/+` append rewrite for key binder.
- **Dependencies:** COW refs, include dependency resolver, config map/list mutation semantics.
- **Integration role:** Link-phase migration shim translating legacy preset style into include/merge behavior.
- **Risks:** Strict type expectation (`ConfigValue`) causes hard failure otherwise; `bindings` rewrite logic is subtle and easy to regress.
- **Study notes:** `key_binder` path has special append preservation to avoid overwriting local bindings when preset imported.

### `sources/input/librime/src/rime/config/plugins.h`
- **Purpose:** Declares compiler plugin interface and built-in plugin classes.
- **Important symbols/config:** `ConfigCompilerPlugin` with two review hooks, concrete plugins (`AutoPatch`, `Default`, `LegacyPreset`, `LegacyDictionary`, `BuildInfo`, `SaveOutput`).
- **Dependencies:** compiler/resource types; `SaveOutputPlugin` keeps its own resolver.
- **Integration role:** Central extension surface for compile/link pipeline customization.
- **Risks:** Function-pointer-style typedef for virtual hooks is unusual and can reduce readability.
- **Study notes:** Plugin model is synchronous and boolean-return based; failure short-circuits builder pipeline.

### `sources/input/librime/src/rime/config/save_output_plugin.cc`
- **Purpose:** Persists linked compiled configs to staging `compiled_config` resource space.
- **Important symbols/config:** `kCompiledConfig` resource type, staging resolver from `Service`, `ReviewLinkOutput -> SaveToFile`.
- **Dependencies:** service/resource resolver APIs, `ConfigData::SaveToFile`.
- **Integration role:** Final output sink plugin after successful link/merge.
- **Risks:** No compile-phase validation; link-phase save failure is direct plugin failure; output path strategy is external to plugin.
- **Study notes:** Clean separation: build/merge is compiler responsibility, persistence is delegated here.

