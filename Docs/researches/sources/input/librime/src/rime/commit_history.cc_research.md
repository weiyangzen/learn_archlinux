# Research: sources/input/librime/src/rime/commit_history.cc

Source group: `group-022706-5a144f1c25c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/librime/src/rime/build_config.h.in`
- **Purpose:** CMake template generating compile-time feature/data-path macros.
- **Key symbols/config:** `RIME_ENABLE_LOGGING`, `RIME_ALSO_LOG_TO_STDERR`, `RIME_DATA_DIR`, `RIME_PLUGINS_DIR`.
- **Dependencies/integration:** Included by `common.h`, so these flags affect most of core runtime.
- **Risks/study notes:** Misconfigured paths or logging flags change global behavior; verify generated `build_config.h` in build artifacts.

### `sources/input/librime/src/rime/candidate.cc`
- **Purpose:** Implements candidate unwrapping and ordering logic.
- **Key symbols/config:** `UnpackShadowCandidate`, `Candidate::GetGenuineCandidate(s)`, `Candidate::compare`.
- **Dependencies/integration:** Works with `ShadowCandidate`/`UniquifiedCandidate`; `compare()` feeds translation/menu merge ordering.
- **Risks/study notes:** `UniquifiedCandidate::items().front()` assumes non-empty list.

### `sources/input/librime/src/rime/candidate.h`
- **Purpose:** Defines core candidate abstraction and concrete wrappers.
- **Key symbols/config:** `Candidate`, `SimpleCandidate`, `ShadowCandidate`, `UniquifiedCandidate`, `CandidateQueue/List`.
- **Dependencies/integration:** Used across translator/filter/menu/composition/engine pipeline.
- **Risks/study notes:** Wrapper candidates can hide original metadata; be explicit when consuming “genuine” candidate(s).

### `sources/input/librime/src/rime/commit_history.cc`
- **Purpose:** Maintains bounded commit/key-through history.
- **Key symbols/config:** `Push(record)`, `Push(KeyEvent)`, `Push(Composition,input)`, `repr()`.
- **Dependencies/integration:** Uses `KeyEvent`, `Composition`, `Segment`, selected `Candidate`.
- **Risks/study notes:** Clears history on Backspace/Return with no modifiers; grouped-by-type concatenation may hide segment boundaries.

### `sources/input/librime/src/rime/commit_history.h`
- **Purpose:** Declares `CommitRecord` and `CommitHistory` container API.
- **Key symbols/config:** `kMaxRecords=20`, `latest_text()`.
- **Dependencies/integration:** Embedded in `Context`, updated by engine commit flow.
- **Risks/study notes:** Inherits `list`, so external mutation is possible unless call sites are disciplined.

### `sources/input/librime/src/rime/common.h`
- **Purpose:** Shared foundation header (types, smart-pointer aliases, logging switch, `path` wrapper).
- **Key symbols/config:** `an/of/the/weak`, `As/Is/New`, `hash_map/set`, `path`.
- **Dependencies/integration:** Included by most files; central portability and conventions layer.
- **Risks/study notes:** `path` conversion behavior differs by platform (`_WIN32`); logging macros depend on build flags.

### `sources/input/librime/src/rime/component.h`
- **Purpose:** Generic component factory/registry interface helpers.
- **Key symbols/config:** `ComponentBase`, `Class<T,Arg>`, `Component<T>`.
- **Dependencies/integration:** Bridges concrete classes to `Registry` lookup and creation.
- **Risks/study notes:** Uses raw `new` from factory (`Create`); ownership expectations must be respected by callers.

### `sources/input/librime/src/rime/composition.cc`
- **Purpose:** Produces preedit/commit/script/debug text views from segmentation state.
- **Key symbols/config:** `GetPreedit`, `GetCommitText`, `GetScriptText`, `GetDebugText`, `GetTextBefore`.
- **Dependencies/integration:** Consumes selected candidates, segment tags (`phony`), candidate `preedit()` conventions (`\t` caret placeholder).
- **Risks/study notes:** Caret/selection offset adjustments are subtle; prompt insertion shifts indices.

### `sources/input/librime/src/rime/composition.h`
- **Purpose:** `Segmentation` subclass for user-visible composition outputs.
- **Key symbols/config:** `Preedit` struct, text extraction APIs.
- **Dependencies/integration:** Used by `Context` and `Engine`.
- **Risks/study notes:** Output behavior depends on segment status/tag discipline.

### `sources/input/librime/src/rime/config.h`
- **Purpose:** Convenience umbrella include for config subsystem.
- **Key symbols/config:** Includes `config_component.h` and `config_types.h`.
- **Dependencies/integration:** Used by schema/core module/switcher/signature.
- **Risks/study notes:** Thin wrapper only; real behavior is in config submodule files.

### `sources/input/librime/src/rime/context.cc`
- **Purpose:** Owns mutable IME session state (input, caret, composition, options/properties) and emits signals.
- **Key symbols/config:** `Commit`, input edit methods, selection/highlight/confirm/reopen flows, transient option clearing.
- **Dependencies/integration:** Central hub between processors/translators/engine observers.
- **Risks/study notes:** Many side effects trigger `update_notifier_`; tag `selected_before_editing` guards reopen behavior.

### `sources/input/librime/src/rime/context.h`
- **Purpose:** Declares `Context` API and notifier signals.
- **Key symbols/config:** `Notifier` types, option/property access, composition lifecycle methods.
- **Dependencies/integration:** Owned by `Engine`, surfaced via `Session`.
- **Risks/study notes:** Option/property maps are mutable global-ish state within session; call order matters.

### `sources/input/librime/src/rime/core_module.cc`
- **Purpose:** Registers built-in core components in global registry during module init.
- **Key symbols/config:** `rime_core_initialize`, registrations for `config_builder`, `config`, `schema`, `user_config`.
- **Dependencies/integration:** Plug-in chain (`AutoPatch`, `Default`, `Legacy*`, `BuildInfo`, `SaveOutput`).
- **Risks/study notes:** Registry key collisions replace prior component; module load order affects available components.

### `sources/input/librime/src/rime/deployer.cc`
- **Purpose:** Task scheduler/runner for deployment/maintenance work, optionally async.
- **Key symbols/config:** task queue, `RunTask/ScheduleTask`, `StartWork`, `Run`, `maintenance_mode_`.
- **Dependencies/integration:** Uses component factory (`DeploymentTask::Require`), reports via `Messenger`.
- **Risks/study notes:** Double-check loop in `Run()` handles race of late enqueues; no task cancellation logic.

### `sources/input/librime/src/rime/deployer.h`
- **Purpose:** Declares deployment task interface and `Deployer` state/config.
- **Key symbols/config:** dirs (`shared/user/prebuilt/staging/sync`), distro/app metadata, `TaskInitializer=std::any`.
- **Dependencies/integration:** Used by `Service` and setup/bootstrap paths.
- **Risks/study notes:** Public mutable fields assume “initialize then read-only”; not enforced in type system.

### `sources/input/librime/src/rime/engine.cc`
- **Purpose:** Main IME pipeline orchestration (key processing, segmentation, translation, selection/commit handling, schema apply).
- **Key symbols/config:** `ConcreteEngine`, component vectors, `Compose`, `CalculateSegmentation`, `TranslateSegments`, `Initialize*`.
- **Dependencies/integration:** Integrates `Context`, `Schema`, processors/segmentors/translators/filters/formatters, `Switcher`.
- **Risks/study notes:** Behavior depends heavily on configuration lists and component availability; missing components degrade features with warnings.

### `sources/input/librime/src/rime/engine.h`
- **Purpose:** Abstract engine interface + base owned `Schema`/`Context`.
- **Key symbols/config:** `CommitSink`, `active_engine_`, static `Create()`.
- **Dependencies/integration:** Base for concrete engine and `Switcher` dual-role engine.
- **Risks/study notes:** `active_engine` indirection is critical for switcher mode routing.

### `sources/input/librime/src/rime/filter.h`
- **Purpose:** Filter plugin interface for candidate stream transformation.
- **Key symbols/config:** `Apply(translation,candidates)`, `AppliesToSegment`.
- **Dependencies/integration:** Invoked by `Menu`/engine translation stage.
- **Risks/study notes:** Filters can mutate ranking/visibility; order of filter application matters.

### `sources/input/librime/src/rime/formatter.h`
- **Purpose:** Formatter plugin interface for final commit text transformation.
- **Key symbols/config:** `Format(string*)`.
- **Dependencies/integration:** Called by engine before sink commit.
- **Risks/study notes:** Formatter chain can produce non-idempotent transformations if misordered.

### `sources/input/librime/src/rime/key_event.cc`
- **Purpose:** Parse/stringify single keys and key sequences.
- **Key symbols/config:** `KeyEvent::Parse/repr`, `KeySequence::Parse/repr`, brace syntax.
- **Dependencies/integration:** Uses key table lookup APIs and modifier masks.
- **Risks/study notes:** Parse rejects unknown modifiers/keys; sequence parser fails on unmatched `{}`.

### `sources/input/librime/src/rime/key_event.h`
- **Purpose:** Key event and sequence data types plus utility predicates.
- **Key symbols/config:** modifier helpers (`shift/ctrl/...`), ordering/comparison operators.
- **Dependencies/integration:** Used by processors, switcher, commit history.
- **Risks/study notes:** File starts with UTF-8 BOM; can matter for strict tooling.

### `sources/input/librime/src/rime/key_table.cc`
- **Purpose:** Static mapping between X11 keysyms/modifier names and textual names.
- **Key symbols/config:** huge `key_names`, `keys_by_keyval`, `keys_by_name`, lookup functions.
- **Dependencies/integration:** Backend for key parsing/display in `key_event`.
- **Risks/study notes:** Linear scans over large tables; generated/static data maintenance is error-prone.

### `sources/input/librime/src/rime/key_table.h`
- **Purpose:** Modifier mask enum and key lookup API declarations.
- **Key symbols/config:** `RimeModifier`, `kModifierMask`, `RimeGet*` functions.
- **Dependencies/integration:** Shared by key event logic and key handling components.
- **Risks/study notes:** X11-centric constants; portability to non-X11 stacks relies on compatibility layer.

### `sources/input/librime/src/rime/language.cc`
- **Purpose:** Utility to split language component from dotted name.
- **Key symbols/config:** `Language::get_language_component`.
- **Dependencies/integration:** Supports naming/intelligibility helpers.
- **Risks/study notes:** Only splits on first dot; leading-dot names are preserved.

### `sources/input/librime/src/rime/language.h`
- **Purpose:** Lightweight language identity wrapper.
- **Key symbols/config:** `name_`, equality, `intelligible()` template.
- **Dependencies/integration:** Generic compatibility checks for objects exposing `language()`.
- **Risks/study notes:** `intelligible()` assumes pointer-like `t/u` with truthiness and `language()` method.

### `sources/input/librime/src/rime/menu.cc`
- **Purpose:** Candidate menu assembly from translations + filters with lazy preparation.
- **Key symbols/config:** `merged_`, `result_`, `Prepare`, `CreatePage`, `GetCandidateAt`.
- **Dependencies/integration:** Fed by engine translation stage; consumed by context selection/UI.
- **Risks/study notes:** Candidate cache is incremental; page requests can trigger extra translation work.

### `sources/input/librime/src/rime/menu.h`
- **Purpose:** Menu/page structures and API.
- **Key symbols/config:** `Page`, `candidate_count()`, `empty()`.
- **Dependencies/integration:** Backing container for segment candidate access.
- **Risks/study notes:** `candidate_count()` is prepared count, not total available.

### `sources/input/librime/src/rime/messenger.h`
- **Purpose:** Reusable message signal channel mixin.
- **Key symbols/config:** `MessageSink` signal of `(type,value)`.
- **Dependencies/integration:** Base for `Engine` and `Deployer`, bridged by `Service`.
- **Risks/study notes:** Signal handlers execute in caller context; threading implications depend on caller.

### `sources/input/librime/src/rime/module.cc`
- **Purpose:** Module registry/load lifecycle manager.
- **Key symbols/config:** `Register`, `Find`, `LoadModule`, `UnloadModules`, singleton `instance`.
- **Dependencies/integration:** Used by setup bootstrap to load named module sets.
- **Risks/study notes:** `loaded_` is unordered set; finalize order is unspecified.

### `sources/input/librime/src/rime/module.h`
- **Purpose:** Declares `ModuleManager`.
- **Key symbols/config:** registry map + loaded set.
- **Dependencies/integration:** Works with C `RimeModule` definitions/macros from API layer.
- **Risks/study notes:** Stores raw pointers to static modules; lifetime assumptions are external.

### `sources/input/librime/src/rime/no_logging.h`
- **Purpose:** No-op logging/check macro replacements when logging disabled.
- **Key symbols/config:** `VoidLogger`, `LOG/DLOG/CHECK` macro family.
- **Dependencies/integration:** Included via `common.h` when `RIME_ENABLE_LOGGING` unset.
- **Risks/study notes:** `CHECK` becomes no-op, so debug invariants vanish in non-logging builds.

### `sources/input/librime/src/rime/processor.h`
- **Purpose:** Processor plugin interface for key event handling.
- **Key symbols/config:** `ProcessResult` enum, `ProcessKeyEvent`.
- **Dependencies/integration:** Main and post processor chains in engine.
- **Risks/study notes:** Correct use of `kRejected/kAccepted/kNoop` is critical for event propagation semantics.

### `sources/input/librime/src/rime/registry.cc`
- **Purpose:** Global component registry implementation.
- **Key symbols/config:** `Register/Unregister/Clear/Find`, singleton.
- **Dependencies/integration:** Foundation for component lookup in engine/module/core setup.
- **Risks/study notes:** Re-register deletes previous component; raw-pointer ownership centralized here.

### `sources/input/librime/src/rime/registry.h`
- **Purpose:** Registry API declaration.
- **Key symbols/config:** `ComponentMap`, singleton accessor.
- **Dependencies/integration:** Used by `Class::Require()` in component framework.
- **Risks/study notes:** No explicit thread-safety guarantees for concurrent register/find.

### `sources/input/librime/src/rime/resource.cc`
- **Purpose:** Resource ID/path conversion and root/fallback resolution.
- **Key symbols/config:** `ToResourceId`, `ToFilePath`, `ResolvePath`, fallback resolver override.
- **Dependencies/integration:** Used by `Service` resource resolver factories and deploy/config loaders.
- **Risks/study notes:** String prefix/suffix handling is simple; unusual nested paths may need careful tests.

### `sources/input/librime/src/rime/resource.h`
- **Purpose:** Resource type and resolver interfaces.
- **Key symbols/config:** `ResourceType{name,prefix,suffix}`, `ResourceResolver`, `FallbackResourceResolver`.
- **Dependencies/integration:** Abstracts filesystem layout differences (user/shared/staging/prebuilt).
- **Risks/study notes:** Resolver returns absolute paths; existence checks only in fallback subclass.

### `sources/input/librime/src/rime/schema.cc`
- **Purpose:** Schema object construction and common config extraction.
- **Key symbols/config:** default schema `.default`, `FetchUsefulConfigItems`, `SchemaComponent::Create`.
- **Dependencies/integration:** Pulls config via registered config components.
- **Risks/study notes:** Missing config yields fallback names/default page size; `.default` special path handling.

### `sources/input/librime/src/rime/schema.h`
- **Purpose:** Schema metadata/config wrapper and schema config component adapter.
- **Key symbols/config:** `schema_id/name`, `page_size`, `select_keys`, `page_down_cycle`.
- **Dependencies/integration:** Consumed by engine/switcher/session.
- **Risks/study notes:** `SchemaComponent` keeps non-owning pointer to config component; lifetime contract must hold.

### `sources/input/librime/src/rime/segmentation.cc`
- **Purpose:** Segment lifecycle operations and segmentation container mechanics.
- **Key symbols/config:** `Segment::Close/Reopen`, `Segmentation::Reset/AddSegment/Forward/Trim`.
- **Dependencies/integration:** Core step before translation; used heavily by engine composition flow.
- **Risks/study notes:** `AddSegment` enforces left-aligned, longest-match preference; behavior defines segmentation strategy.

### `sources/input/librime/src/rime/segmentation.h`
- **Purpose:** Segment data model and segmentation API.
- **Key symbols/config:** `Segment::Status`, tags/menu/selection fields, helper getters.
- **Dependencies/integration:** Base class for `Composition`.
- **Risks/study notes:** `length` is initialized at construction and used in reopen logic; edits must keep invariants.

### `sources/input/librime/src/rime/segmentor.h`
- **Purpose:** Segmentor plugin interface.
- **Key symbols/config:** `Proceed(Segmentation*)`.
- **Dependencies/integration:** Engine calls segmentors iteratively per segmentation round.
- **Risks/study notes:** Segmentor cooperation must avoid non-advancing loops.

### `sources/input/librime/src/rime/service.cc`
- **Purpose:** Top-level runtime service managing sessions, notifications, and deployer/resource helpers.
- **Key symbols/config:** `Session`, `CreateSession/GetSession/DestroySession`, `Notify`, resolver factories.
- **Dependencies/integration:** Bridges engine messages to external notification callback; owns global `Deployer`.
- **Risks/study notes:** Session ID is pointer-cast; cleanup must avoid stale external IDs.

### `sources/input/librime/src/rime/service.h`
- **Purpose:** Declares `Session` and singleton `Service`.
- **Key symbols/config:** `SessionId`, `NotificationHandler`, `disabled()` (service stopped or maintenance mode).
- **Dependencies/integration:** External API-facing lifecycle control.
- **Risks/study notes:** Thread safety mostly around notifications mutex; session map operations are not explicitly synchronized.

### `sources/input/librime/src/rime/setup.cc`
- **Purpose:** Bootstrap helpers for module loading, deployer trait wiring, logging initialization.
- **Key symbols/config:** module lists/groups, `LoadModules`, `SetupDeployer`, `SetupLogging`.
- **Dependencies/integration:** Consumes `RimeTraits`, `ModuleManager`, `Service::deployer`.
- **Risks/study notes:** Logging init is conditional and global; repeated init logs warning.

### `sources/input/librime/src/rime/setup.h`
- **Purpose:** Public declarations for bootstrap functions and module lists.
- **Key symbols/config:** `kDefaultModules`, `kDeployerModules`, `Setup*`.
- **Dependencies/integration:** Entry point for embedders.
- **Risks/study notes:** Module list symbols are part of ABI surface (`RIME_DLL`).

### `sources/input/librime/src/rime/signature.cc`
- **Purpose:** Writes build/deploy metadata signature into config.
- **Key symbols/config:** `Signature::Sign`, keys for generator/time/distribution/rime version.
- **Dependencies/integration:** Uses `Config` mutators and `Deployer` metadata.
- **Risks/study notes:** Uses `ctime()` formatted local time string; format locale-dependent and not machine-normalized.

### `sources/input/librime/src/rime/signature.h`
- **Purpose:** Signature helper declaration.
- **Key symbols/config:** configurable `generator_` and root `key_`.
- **Dependencies/integration:** Called by deploy/build tasks that stamp outputs.
- **Risks/study notes:** Depends on caller passing valid `Deployer*`; null not guarded in implementation.

### `sources/input/librime/src/rime/switcher.cc`
- **Purpose:** Interactive schema/switch option processor with its own temporary engine context.
- **Key symbols/config:** activation via hotkeys, `RefreshMenu`, schema list parsing, option persistence, `SwitcherCommand`.
- **Dependencies/integration:** Inherits both `Processor` and `Engine`; uses user config + translators/processors (`schema_list_translator`, `switch_translator`, `selector`, `key_binder`).
- **Risks/study notes:** Complex mode switching via `engine_->set_active_engine(this)`; state restoration and deactivation correctness are high-impact.

### `sources/input/librime/src/rime/switcher.h`
- **Purpose:** Switcher and switcher-command interfaces.
- **Key symbols/config:** schema traversal utilities, option autosave checks, active/deactivate APIs.
- **Dependencies/integration:** Plugged as first processor in engine initialization.
- **Risks/study notes:** Dual inheritance (`Processor`, `Engine`) is powerful but increases coupling/maintenance complexity.

### `sources/input/librime/src/rime/switches.cc`
- **Purpose:** Parses and manipulates `switches` config (toggle/radio options, cycling, reset, labels).
- **Key symbols/config:** `SwitchOption`, `FindOption`, `OptionByName`, `Cycle`, `Reset`, `GetStateLabel`.
- **Dependencies/integration:** Used by engine option initialization and UI/state presentation.
- **Risks/study notes:** Label abbreviation uses first UTF-8 codepoint via unchecked iterator; malformed UTF-8 could be problematic.

### `sources/input/librime/src/rime/switches.h`
- **Purpose:** Declares switch configuration query/manipulation API.
- **Key symbols/config:** `StringSlice`, `SwitchType`, `FindResult`.
- **Dependencies/integration:** Utility around config tree for switch semantics.
- **Risks/study notes:** `StringSlice` references backing config string memory; lifetime tied to config objects.

### `sources/input/librime/src/rime/ticket.cc`
- **Purpose:** Constructs component creation context (`engine/schema/namespace/class`).
- **Key symbols/config:** prescription parsing `klass@alias`.
- **Dependencies/integration:** Used per component instantiation in engine and switcher.
- **Risks/study notes:** Alias override rewrites namespace silently; callers should validate expected namespace behavior.

### `sources/input/librime/src/rime/ticket.h`
- **Purpose:** `Ticket` struct declaration.
- **Key symbols/config:** `engine`, `schema`, `name_space`, `klass`.
- **Dependencies/integration:** Common arg type for processor/segmentor/translator/filter/formatter factories.
- **Risks/study notes:** Raw pointers are non-owning; lifetime managed by engine/session.

### `sources/input/librime/src/rime/translation.cc`
- **Purpose:** Implements candidate-stream combinators and wrappers.
- **Key symbols/config:** `Unique`, `Fifo`, `Union`, `Merged`, `Cache`, `Distinct`, `Prefetch` translations.
- **Dependencies/integration:** Central to translator output composition and menu lazy consumption.
- **Risks/study notes:** `MergedTranslation::Elect` selection logic is subtle; comparator quality directly affects candidate ranking/fairness.

### `sources/input/librime/src/rime/translation.h`
- **Purpose:** Translation abstraction and concrete stream types.
- **Key symbols/config:** `Next/Peek/Compare`, `Cached<T>()` helper.
- **Dependencies/integration:** Backbone interface between translators, filters, and menu.
- **Risks/study notes:** `exhausted_` contract must be maintained exactly by subclasses to avoid infinite loops or dropped candidates.

### `sources/input/librime/src/rime/translator.h`
- **Purpose:** Translator plugin interface from input segment to translation stream.
- **Key symbols/config:** `Query(input,segment)`, namespace.
- **Dependencies/integration:** Called per segment in engine translation phase.
- **Risks/study notes:** Returned stream may be lazy/expensive; callers assume null means “no contribution.”

