# Research: sources/input/fcitx5/test/testuserinterfacemanager.cpp

Source group: `group-022637-e1a39992f135`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: `group-022637-e1a39992f135`

### FILE: `sources/input/fcitx5/test/CMakeLists.txt`
- **Purpose:** Central test build/registration script for fcitx5 utils/config/core/modules.
- **Important symbols/config:** `FCITX_UTILS_TEST`, `FCITX_UTILS_DBUS_TEST`, `FCITX_CONFIG_TEST`, `FCITX_CORE_TEST`; platform gates (`WIN32`, `ENABLE_DBUS`, `ENABLE_KEYBOARD`, `ENABLE_X11`); imported wrappers `DBusWrapper`, `XvfbWrapper`; per-test `${TESTCASE}_LIBS` / `${TESTCASE}_ARGS`.
- **Dependencies:** `Fcitx5::Utils/Core/Config`, module targets (`TestFrontend`, `TestIM`, `QuickPhrase`, `Emoji`), `Pthread`, `Expat`, `nlohmann_json`, `XKBCommon`, `XCB` stack.
- **Integration role:** Defines executable targets, links, test commands, and dependency ordering (e.g., `copy-addon`, `dummyaddon`).
- **Risks:** Conditional tests silently skipped when tools missing (`dbus-daemon`, `Xvfb`); `testlibrary` uses `-rdynamic` linker-specific behavior.
- **Study notes:** This file is the test matrix manifest; start here to map which source file belongs to which feature bucket.

### FILE: `sources/input/fcitx5/test/dbus_wrapper.sh`
- **Purpose:** Launches isolated session D-Bus daemon for a test command.
- **Important symbols/config:** temp `ADDRESS_FILE`/`PID_FILE`; `DBUS_SESSION_BUS_ADDRESS`; `trap finish EXIT`.
- **Dependencies:** `mktemp`, provided `dbus-daemon` binary, POSIX shell utilities.
- **Integration role:** Used by DBus tests in CMake via `DBusWrapper`.
- **Risks:** `kill` failure exits `finish` with error; assumes writable `$PWD`.
- **Study notes:** Ensures DBus tests don’t depend on host session bus.

### FILE: `sources/input/fcitx5/test/eventlooptests.cpp`
- **Purpose:** Shared event-loop behavior test suite reused by multiple executables.
- **Important symbols/config:** `test_basic`, `test_source_deleted`, `test_post_time`, `test_post_io`; `runAllEventLoopTests()`.
- **Dependencies:** `EventLoop`, `EventDispatcher`, IO/time/async/post/exit events, `safePipe`, threads.
- **Integration role:** Backend-agnostic correctness contract for event loop implementations.
- **Risks:** Timing-based assertions (sleep/timeouts) can be flaky under load.
- **Study notes:** Good reference for expected lifecycle semantics when callbacks delete sources.

### FILE: `sources/input/fcitx5/test/eventlooptests.h`
- **Purpose:** Declares shared runner `runAllEventLoopTests`.
- **Important symbols/config:** header guard `_TEST_EVENTLOOPTESTS_H_`.
- **Dependencies:** none beyond C++ inclusion.
- **Integration role:** Enables both default loop test and custom poll-loop test reuse.
- **Risks:** Minimal.
- **Study notes:** Contract point between generic tests and loop backend executables.

### FILE: `sources/input/fcitx5/test/invalid_uuid`
- **Purpose:** Empty file used as invalid entropy/source input.
- **Important symbols/config:** none.
- **Dependencies:** consumed by fallback UUID test.
- **Integration role:** Negative fixture for `generateUUIDFallback`.
- **Risks:** Behavior may vary if fallback path handles empty file specially.
- **Study notes:** Fixture, not code.

### FILE: `sources/input/fcitx5/test/testaddon.cpp`
- **Purpose:** Validates addon loading, symbol dispatch, typed/meta calls, and log-rule side effects.
- **Important symbols/config:** `AddonManager`, `callWithSignature`, `callWithMetaString`, `IDummyAddon`, `setupTestingEnvironmentPath`.
- **Dependencies:** test addon fixtures (`dummyaddon`, `dummyaddon2`), logging.
- **Integration role:** Smoke/integration test for addon ABI and manager behavior.
- **Risks:** Depends on addon fixture layout and side-effecting addon log rules.
- **Study notes:** Demonstrates multiple addon invocation APIs and implicit conversion edge case (`5.3` to `int`).

### FILE: `sources/input/fcitx5/test/testcandidatelist.cpp`
- **Purpose:** Extensive candidate list behavior validation (paging, cursor, labels, filters, tabbed/action support).
- **Important symbols/config:** `CommonCandidateList`, `CandidateWord`, `PlaceHolderCandidateWord`, `CursorPositionAfterPaging`, `setFilter/clearFilter`.
- **Dependencies:** candidate list/action core APIs, key parsing.
- **Integration role:** Behavioral spec for IM candidate UI model.
- **Risks:** Large stateful test; brittle if internal cursor semantics intentionally change.
- **Study notes:** Contains edge cases for placeholder entries and filter invalidation on mutating operations.

### FILE: `sources/input/fcitx5/test/testcolor.cpp`
- **Purpose:** Tests parsing/formatting and channel manipulation for `Color`.
- **Important symbols/config:** string forms (`"100 101 102"`, `#aabbccdd`), float/int channel setters, `ColorParseException`.
- **Dependencies:** `fcitx-utils/color.h`.
- **Integration role:** Ensures config/UI color serialization stability.
- **Risks:** float rounding checked with `ceil`, implementation-sensitive.
- **Study notes:** Confirms alpha `ff` omission in canonical string output.

### FILE: `sources/input/fcitx5/test/testcompose.cpp`
- **Purpose:** Integration test for keyboard compose processing inside `Instance`.
- **Important symbols/config:** custom `testCompose` table, static addon registry importing `keyboard`, expected commits (`ḙ`, `Ḅ`, etc.).
- **Dependencies:** `xkbcommon-compose`, instance internals (`instance_p.h`), test frontend.
- **Integration role:** Verifies compose-table injection and key event path to commit text.
- **Risks:** Touches private internals and timing/dispatch ordering.
- **Study notes:** Useful pattern for deterministic compose testing without system table reliance.

### FILE: `sources/input/fcitx5/test/testconfig.cpp`
- **Purpose:** Deep tests for config option constraints, RawConfig tree behavior, INI roundtrip, defaults sync, optional fields.
- **Important symbols/config:** `TestConfig`, `RawConfig`, `writeAsIni/readFromIni`, `syncDefaultValueToCurrent`.
- **Dependencies:** `fcitx-config` parser/model APIs, `I18NString`.
- **Integration role:** Core contract for config serialization/validation and copy/assign semantics.
- **Risks:** Dense recursive behavior; subtle changes in assignment/detach may break expectations.
- **Study notes:** `validate()` recursively checks parent pointers, useful for tree integrity debugging.

### FILE: `sources/input/fcitx5/test/testconfig.h`
- **Purpose:** Defines test config schemas using config macros.
- **Important symbols/config:** `FCITX_CONFIG_ENUM`, `FCITX_CONFIGURATION`, `FCITX_CONFIGURATION_EXTEND`; constraints (`IntConstrain`, `ListConstrain`, `OptionalConstrain`), `ExternalOption`.
- **Dependencies:** `fcitx-config` macro system and option types.
- **Integration role:** Schema fixtures consumed by config tests and DBus config dump.
- **Risks:** Macro-heavy definitions can hide ABI/behavior shifts.
- **Study notes:** Good reference for nested/sub-vector configuration declarations.

### FILE: `sources/input/fcitx5/test/testconfigdbus.cpp`
- **Purpose:** Tests RawConfig <-> DBus Variant conversion and config description dump.
- **Important symbols/config:** `rawConfigToVariant`, `variantToRawConfig`, `dumpDBusConfigDescription`.
- **Dependencies:** `fcitx-config/dbushelper`, DBus variant utilities.
- **Integration role:** Validates DBus configuration transport format fidelity.
- **Risks:** Signature/layout changes can break remote config tools.
- **Study notes:** Lightweight bridge test complementing full config tests.

### FILE: `sources/input/fcitx5/test/testcustomeventloop.cpp`
- **Purpose:** Implements a poll-based custom event loop backend and re-runs common event-loop tests.
- **Important symbols/config:** `PollEventLoop`, `PollEventBase`, `PollEventSourceAsync`, `EventLoop::setEventLoopFactory`.
- **Dependencies:** `poll`, intrusive lists, trackable objects, unix fd wrappers.
- **Integration role:** Conformance test for alternate `EventLoopInterfaceV2` implementations.
- **Risks:** Subtle lifetime/reentrancy hazards in self-deleting callbacks and one-shot transitions.
- **Study notes:** Serves as executable reference implementation for third-party loop adapters.

### FILE: `sources/input/fcitx5/test/testdbus.cpp`
- **Purpose:** End-to-end DBus bus/object/method/signal/property/async/deferred-reply tests.
- **Important symbols/config:** `ObjectVTable`, `MethodCallError`, `MethodCallNoReply`, `MatchRule`, `ServiceWatcher` patterns.
- **Dependencies:** fcitx DBus wrappers + event loop + threads.
- **Integration role:** Primary behavioral suite for DBus abstraction layer.
- **Risks:** Timing and daemon behavior sensitivity; hardcoded service/interface names.
- **Study notes:** `test_defer` demonstrates deferred reply model clearly.

### FILE: `sources/input/fcitx5/test/testdbusmessage.cpp`
- **Purpose:** Validates DBus signature/type mapping templates and message serialization signatures.
- **Important symbols/config:** `DBusSignatureToType`, `FCITX_STRING_TO_DBUS_TYPE/TUPLE`, `Variant`, `UnixFD`.
- **Dependencies:** DBus message API, type traits.
- **Integration role:** Compile-time and runtime guard for DBus marshalling correctness.
- **Risks:** Template regressions can surface as compile errors rather than runtime failures.
- **Study notes:** Strong source for understanding macro-based signature bridging.

### FILE: `sources/input/fcitx5/test/testdir.h.in`
- **Purpose:** CMake template exposing source/binary root macros to tests.
- **Important symbols/config:** `FCITX5_SOURCE_DIR`, `FCITX5_BINARY_DIR`.
- **Dependencies:** `configure_file` generation.
- **Integration role:** Path fixture for environment/setup in many tests.
- **Risks:** Incorrect path substitution breaks many integration tests.
- **Study notes:** Central path indirection mechanism.

### FILE: `sources/input/fcitx5/test/testelement.cpp`
- **Purpose:** Tests parent/child graph operations in `Element`.
- **Important symbols/config:** exposed protected methods via test subclass (`addParent/addChild/insert/remove`).
- **Dependencies:** `fcitx-utils/element`.
- **Integration role:** Validates ownership/link cleanup across stack/heap object lifetimes.
- **Risks:** Cycles and dangling relationships if internals regress.
- **Study notes:** Includes deletion of parent object to confirm automatic detach.

### FILE: `sources/input/fcitx5/test/testemoji.cpp`
- **Purpose:** Integration test for emoji module query and dictionary loading.
- **Important symbols/config:** `IEmoji::query`, `IEmoji::check`, language queries (`zh`, `en`).
- **Dependencies:** emoji module, `StandardPaths`.
- **Integration role:** Confirms module can load dictionaries and return expected emojis.
- **Risks:** Data-file dependence; localization datasets may vary.
- **Study notes:** Iterates all `.dict` files as broad loadability smoke test.

### FILE: `sources/input/fcitx5/test/testenviron.cpp`
- **Purpose:** Tests environment getter/setter wrappers.
- **Important symbols/config:** `setEnvironment`, `getEnvironment` returning `std::optional`.
- **Dependencies:** `fcitx-utils/environ`.
- **Integration role:** Basic utility contract used by path/config logic.
- **Risks:** platform differences in env behavior.
- **Study notes:** Simple sanity check, includes missing-key case.

### FILE: `sources/input/fcitx5/test/testevent.cpp`
- **Purpose:** Runs shared default event-loop test suite.
- **Important symbols/config:** `runAllEventLoopTests()`.
- **Dependencies:** shared eventlooptests module.
- **Integration role:** Default backend conformance executable.
- **Risks:** inherits timing risks from shared tests.
- **Study notes:** Minimal harness.

### FILE: `sources/input/fcitx5/test/testeventdispatcher.cpp`
- **Purpose:** Tests dispatcher scheduling, ordering, recursion, context invalidation, and null callbacks.
- **Important symbols/config:** `schedule`, `scheduleWithContext`, attach/detach semantics.
- **Dependencies:** `EventDispatcher`, `TrackableObject`, threads/atomics.
- **Integration role:** Contract for cross-thread callback dispatch layer.
- **Risks:** timing synchronization can be flaky if environment is slow.
- **Study notes:** `scheduleNull` validates acceptance of `nullptr` task.

### FILE: `sources/input/fcitx5/test/testfallbackuuid.cpp`
- **Purpose:** Tests UUID parsing and fallback generation paths without libuuid.
- **Important symbols/config:** `TEST_DISABLE_LIBUUID`, `parseUUID`, `generateUUIDFallback`.
- **Dependencies:** `uuid_p.h`, fixture files `uuid` and `invalid_uuid`.
- **Integration role:** Ensures deterministic fallback and non-collision behavior.
- **Risks:** randomness source differences may affect expectations except fixed fixture case.
- **Study notes:** Includes deterministic expected bytes from `test/uuid`.

### FILE: `sources/input/fcitx5/test/testfdstreambuf.cpp`
- **Purpose:** Tests fd-backed iostream buffers for read/write/seek behavior.
- **Important symbols/config:** `OFDStreamBuf`, `IFDStreamBuf`, fixed file path in build tree.
- **Dependencies:** `StandardPaths::openPath`, UnixFD, filesystem/iostream.
- **Integration role:** Verifies stream wrappers as std::fstream alternative.
- **Risks:** assumes filesystem semantics and exact resulting file size.
- **Study notes:** `TEST_USE_STD` switch allows behavior comparison.

### FILE: `sources/input/fcitx5/test/testflags.cpp`
- **Purpose:** Basic checks for typed `Flags` operations.
- **Important symbols/config:** `Flags<F>`, `test`, `testAny`.
- **Dependencies:** `fcitx-utils/flags`.
- **Integration role:** Utility-level bitmask correctness.
- **Risks:** minimal.
- **Study notes:** Good trivial example for enum-class flags usage.

### FILE: `sources/input/fcitx5/test/testfs.cpp`
- **Purpose:** Tests filesystem path normalization/helpers and directory creation/removal.
- **Important symbols/config:** `cleanPath`, `dirName`, `baseName`, `makePath`, `isdir`.
- **Dependencies:** `fcitx-utils/fs`, libc `dirname/basename`, POSIX fs calls.
- **Integration role:** Path utility contract used across config/resource location.
- **Risks:** platform-specific path behavior (`_WIN32` guards).
- **Study notes:** Macro-based table tests cover many normalization edge cases.

### FILE: `sources/input/fcitx5/test/testhandlertable.cpp`
- **Purpose:** Tests `HandlerTable` and `MultiHandlerTable` lifetime/key management.
- **Important symbols/config:** entry ownership reset, move behavior, key add/remove callbacks.
- **Dependencies:** handler table utilities, `std::function`.
- **Integration role:** Core subscription management primitive verification.
- **Risks:** self-removal within iteration is subtle; regression-prone.
- **Study notes:** Includes typed and type-erased entry ownership scenarios.

### FILE: `sources/input/fcitx5/test/testi18nstring.cpp`
- **Purpose:** Tests locale fallback matching for `I18NString`.
- **Important symbols/config:** variants `zh`, `zh_CN`, default string, locale suffix handling (`@`, `.UTF-8`).
- **Dependencies:** `fcitx-utils/i18nstring`.
- **Integration role:** Localization text resolution correctness.
- **Risks:** matching policy changes can alter fallback precedence.
- **Study notes:** Compact spec for locale parsing behavior.

### FILE: `sources/input/fcitx5/test/testicontheme.cpp`
- **Purpose:** Tests icon theme metadata and icon-name normalization.
- **Important symbols/config:** `IconTheme::iconName`, theme inheritance, `findIconPath`.
- **Dependencies:** `fcitx/icontheme`.
- **Integration role:** UI icon lookup behavior checks.
- **Risks:** host icon theme availability affects runtime findings.
- **Study notes:** Normalization to `org.fcitx.Fcitx5.*` namespace is key behavior.

### FILE: `sources/input/fcitx5/test/testinputbuffer.cpp`
- **Purpose:** Tests ASCII/UTF-8 input buffer edit operations and cursor semantics.
- **Important symbols/config:** `InputBufferOption::AsciiOnly`, `cursorByChar`, `backspace`, `charAt`.
- **Dependencies:** `fcitx-utils/inputbuffer`, utf8 helpers.
- **Integration role:** Fundamental text-entry state machine used by IM logic.
- **Risks:** UTF-8 boundary handling regressions are high-impact.
- **Study notes:** Includes regression case `test_utf8_issue_965`.

### FILE: `sources/input/fcitx5/test/testinputcontext.cpp`
- **Purpose:** Comprehensive input-context manager tests: focus groups, properties, preedit policy, blocked events, custom UI callback, V2 commit-with-cursor.
- **Important symbols/config:** `InputContext`, `InputContextV2`, property factories, `PropertyPropagatePolicy`, `setBlockEventToClient`.
- **Dependencies:** core instance/inputcontext APIs, test frontend, dispatcher.
- **Integration role:** Defines expected runtime behavior for client contexts.
- **Risks:** complex state/event ordering; easy regression area.
- **Study notes:** Valuable for property propagation semantics (`None/Program/All`-like behavior via policy).

### FILE: `sources/input/fcitx5/test/testinstance.cpp`
- **Purpose:** Tests `Instance` event APIs, global config reload event, addon options parsing, modifier-only hotkey behavior.
- **Important symbols/config:** `checkUpdate`, `watchEvent`, `reloadConfig`, modifier key timing scenarios.
- **Dependencies:** instance/event/input-method manager/test frontend.
- **Integration role:** High-level runtime behavior validation.
- **Risks:** timing-sensitive hotkey tests (`sleep_until`) may be flaky.
- **Study notes:** Covers many realistic key sequence edge cases for modifier toggles.

### FILE: `sources/input/fcitx5/test/testisocodes.cpp`
- **Purpose:** Tests ISO language code JSON loader.
- **Important symbols/config:** `IsoCodes::read`, `entry("eng")`, compile-time `ISOCODES_ISO639_JSON`.
- **Dependencies:** keyboard `isocodes` implementation.
- **Integration role:** Validates language metadata used by keyboard module.
- **Risks:** external data file path/content assumptions.
- **Study notes:** Simple correctness smoke test.

### FILE: `sources/input/fcitx5/test/testkey.cpp`
- **Purpose:** Large validation suite for key symbol tables, parsing/formatting, normalization, classification, unicode conversion.
- **Important symbols/config:** static sort checks on tables, `Key::keyListFromString/toString`, modifier/release checks.
- **Dependencies:** key tables, keysym/unicode maps.
- **Integration role:** Core keyboard semantics contract.
- **Risks:** table ordering assertions tightly couple to generated data layout.
- **Study notes:** Strong reference for accepted key-string grammar.

### FILE: `sources/input/fcitx5/test/testlibrary.cpp`
- **Purpose:** Tests dynamic library self-load, symbol resolve, and embedded data scanning.
- **Important symbols/config:** exported `func`, `magic_test`; `Library::findData`.
- **Dependencies:** `fcitx-utils/library`, linker visibility attributes.
- **Integration role:** Validates plugin-style dynamic symbol/data lookup.
- **Risks:** linker/platform differences (`-rdynamic`, visibility) can break behavior.
- **Study notes:** Explains why `testlibrary` has special link flags in CMake.

### FILE: `sources/input/fcitx5/test/testlist.cpp`
- **Purpose:** Tests intrusive list operations, iterator properties, move semantics, const iteration.
- **Important symbols/config:** `IntrusiveList<Foo>`, `isInList`, insert/erase/pop/move.
- **Dependencies:** `fcitx-utils/intrusivelist`.
- **Integration role:** Core container utility verification used by event-loop internals.
- **Risks:** intrusive node ownership misuse can cause hard-to-debug corruption.
- **Study notes:** Move-assignment scenarios are explicitly covered.

### FILE: `sources/input/fcitx5/test/testlog.cpp`
- **Purpose:** Tests logging levels, lazy expression side-effects, stream redirection, container formatting.
- **Important symbols/config:** `Log::setLogRule`, `FCITX_DEBUG/INFO`, `setLogStream`.
- **Dependencies:** logging subsystem.
- **Integration role:** Ensures diagnostics pipeline and level gating work.
- **Risks:** formatting output differences across stdlib versions.
- **Study notes:** Side-effect check (`a = 2` not executed under disabled level) is important.

### FILE: `sources/input/fcitx5/test/testmenu.cpp`
- **Purpose:** Tests menu/action lifetime coupling.
- **Important symbols/config:** `Menu`, `SimpleAction`, `setMenu`, automatic unregistration.
- **Dependencies:** `fcitx/menu`.
- **Integration role:** UI action graph ownership safety.
- **Risks:** dangling pointer risk if lifecycle hooks regress.
- **Study notes:** Covers both menu-owning-action and action-owning-menu unlink paths.

### FILE: `sources/input/fcitx5/test/testmetastring.cpp`
- **Purpose:** Compile-time tests for `MetaString` trimming, construction, basename extraction.
- **Important symbols/config:** `fcitxMakeMetaString`, `MetaStringBasenameType`.
- **Dependencies:** metastring template utilities.
- **Integration role:** Ensures constexpr string meta-programming helpers stay correct.
- **Risks:** compile-time heavy; failure blocks build.
- **Study notes:** Mostly static assertions, minimal runtime behavior.

### FILE: `sources/input/fcitx5/test/testquickphrase.cpp`
- **Purpose:** Integration tests for quickphrase module providers, candidate actions, restore callbacks, provider v2.
- **Important symbols/config:** `IQuickPhrase::addProvider/addProviderV2`, actions (`Commit`, `TypeToBuffer`, `AutoCommit`, `AlphaSelection`).
- **Dependencies:** instance/addon manager/testfrontend/quickphrase module.
- **Integration role:** End-user phrase expansion workflow verification.
- **Risks:** depends on keybinding behavior and addon data files (`QuickPhrase.mb`, test files).
- **Study notes:** Demonstrates dynamic provider registration/unregistration and fallback behavior.

### FILE: `sources/input/fcitx5/test/testrect.cpp`
- **Purpose:** Tests rectangle geometry ops: size/position/intersection/containment.
- **Important symbols/config:** `Rect::intersected`, `translated`, boundary getters.
- **Dependencies:** `fcitx-utils/rect`.
- **Integration role:** Geometry utility correctness for UI positioning.
- **Risks:** coordinate-inclusivity semantics are easy to regress.
- **Study notes:** Negative-coordinate and edge-touch cases included.

### FILE: `sources/input/fcitx5/test/testsemver.cpp`
- **Purpose:** Semantic version parser/comparator validation (pre-release/build metadata).
- **Important symbols/config:** `SemanticVersion::parse`, `PreReleaseId`, ordering assertions.
- **Dependencies:** `fcitx-utils/semver`.
- **Integration role:** Version compatibility logic guard.
- **Risks:** parser strictness changes can alter accepted/rejected forms.
- **Study notes:** Confirms build metadata does not affect precedence.

### FILE: `sources/input/fcitx5/test/testservicewatcher.cpp`
- **Purpose:** Tests DBus service watcher notification on name release.
- **Important symbols/config:** `ServiceWatcher::watchService`, `requestName/releaseName`.
- **Dependencies:** dbus bus + event loop.
- **Integration role:** Verifies service lifecycle monitoring utility.
- **Risks:** requires functioning session bus.
- **Study notes:** Straight-line smoke test of watch callback path.

### FILE: `sources/input/fcitx5/test/testsignals.cpp`
- **Purpose:** Tests signal/connection APIs including combiner behavior, connectable-object destroy signal, move semantics, self-disconnect.
- **Important symbols/config:** `Signal<>`, `Connection`, custom combiner `MaxInteger`, `FCITX_DECLARE_SIGNAL`.
- **Dependencies:** signal/connectable utilities.
- **Integration role:** Event callback framework correctness.
- **Risks:** reentrancy/disconnect-during-emit edge cases.
- **Study notes:** `test_self_removal` and move tests are key robustness checks.

### FILE: `sources/input/fcitx5/test/testspell.cpp`
- **Purpose:** Integration test for spell addon candidate completion/commit flow.
- **Important symbols/config:** static addon registry for `keyboard`, simulated key sequence, expected commit `"apple-green"`.
- **Dependencies:** spell module, keyboard module, test frontend/ui.
- **Integration role:** Validates spell trigger and selection in realistic instance context.
- **Risks:** depends on dictionary fixture (`spell_en_dict`) and module wiring.
- **Study notes:** Explicitly forces layout `us` to avoid custom xkb side effects.

### FILE: `sources/input/fcitx5/test/teststandardpath.cpp`
- **Purpose:** Tests legacy `StandardPath` (string-based) XDG path resolution and file discovery.
- **Important symbols/config:** env vars `XDG_CONFIG_HOME/DIRS`, `XDG_DATA_DIRS`; filters (`Suffix`, `Not(User)`).
- **Dependencies:** `fcitx-utils/standardpath`, env utils.
- **Integration role:** Ensures path ordering/de-dup and locate/open semantics.
- **Risks:** API coexists with newer `StandardPaths`; divergence risk.
- **Study notes:** Includes no-user mode and custom package override tests.

### FILE: `sources/input/fcitx5/test/teststandardpaths_unix.cpp`
- **Purpose:** Tests modern filesystem-based `StandardPaths` behavior on Unix.
- **Important symbols/config:** `StandardPathsOption::{SkipBuiltInPath,SkipUserPath}`, modes (`Default`, `System`), `locate/open/openAll`.
- **Dependencies:** env vars + `std::filesystem`.
- **Integration role:** Current path resolution contract for Unix builds.
- **Risks:** environment-dependent and platform-path normalization differences.
- **Study notes:** Verifies directory dedupe while preserving first-seen order.

### FILE: `sources/input/fcitx5/test/teststandardpaths_win.cpp`
- **Purpose:** Windows-specific `StandardPaths` expectations and override tests.
- **Important symbols/config:** `SkipSystemPath`, `pkgdatadir` override, `ends_with("/Fcitx5/config")`.
- **Dependencies:** `StandardPaths`, filesystem.
- **Integration role:** Ensures Windows default/override search roots are correct.
- **Risks:** relies on Windows path formatting assumptions.
- **Study notes:** Mirrors Unix test intent with Windows-specific defaults.

### FILE: `sources/input/fcitx5/test/teststringutils.cpp`
- **Purpose:** Broad tests for string utilities: trim/split/join/replace/search/escaping.
- **Important symbols/config:** `trimInplace/trimView`, `replaceAll`, `backwardSearch`, `consumeMaybeEscapedValue`.
- **Dependencies:** `stringutils`, `charutils`.
- **Integration role:** Shared text utility correctness used in parsers/config.
- **Risks:** many edge-case parsing contracts; regressions can be subtle.
- **Study notes:** Case table for escaped value consumption is especially useful.

### FILE: `sources/input/fcitx5/test/testsurroundingtext.cpp`
- **Purpose:** Tests `SurroundingText` validity, delete operations, cursor/anchor invariants, copy assignment.
- **Important symbols/config:** `setText`, `deleteText`, `invalidate`, `setCursor`.
- **Dependencies:** `fcitx/surroundingtext`.
- **Integration role:** Surrounding-text editing contract for IM client integrations.
- **Risks:** UTF-8 cursor unit assumptions can cause invalid-state regressions.
- **Study notes:** invalid cursor positions intentionally tested.

### FILE: `sources/input/fcitx5/test/testtext.cpp`
- **Purpose:** Tests segmented `Text` formatting, commit-string projection, line splitting, normalization.
- **Important symbols/config:** `TextFormatFlag::{DontCommit,HighLight,Bold,Italic,Underline}`.
- **Dependencies:** `fcitx/text`, text format flags.
- **Integration role:** Core rendering/commit text model for preedit/UI.
- **Risks:** segment merging and invalid UTF-8 replacement behavior can regress.
- **Study notes:** `normalize()` expectations define segment coalescing rules.

### FILE: `sources/input/fcitx5/test/testunicode.cpp`
- **Purpose:** Integration test for unicode input addon sequence handling and candidate commit.
- **Important symbols/config:** trigger keys (`Control+Alt+Shift+u`, `Control+Shift+u`), expected commits (`🍏`, `’`).
- **Dependencies:** unicode module + test frontend + instance.
- **Integration role:** Verifies unicode entry workflow and editing/backspace behavior.
- **Risks:** key interpretation/path differs across layouts if assumptions change.
- **Study notes:** Includes ignored invalid characters during codepoint entry.

### FILE: `sources/input/fcitx5/test/testunixfd.cpp`
- **Purpose:** Tests RAII ownership and duplication semantics of `UnixFD`.
- **Important symbols/config:** `set`, `release`, `own`, validity checks.
- **Dependencies:** OS fd APIs (`fcntl`/`_get_osfhandle`), temp file.
- **Integration role:** Ensures fd wrapper safety used across IO/event subsystems.
- **Risks:** platform-specific fd validity probes.
- **Study notes:** Confirms wrapper duplicates fd on construction unless `own()` used.

### FILE: `sources/input/fcitx5/test/testuserinterfacemanager.cpp`
- **Purpose:** Tests action registration/unregistration in UI manager.
- **Important symbols/config:** `registerAction`, `lookupAction`, `unregisterAction`.
- **Dependencies:** `UserInterfaceManager`, `SimpleAction`.
- **Integration role:** Global action namespace integrity.
- **Risks:** lifetime coupling between action objects and registry.
- **Study notes:** Duplicate-name and rebind rejection paths covered.

### FILE: `sources/input/fcitx5/test/testutf8.cpp`
- **Purpose:** Extensive UTF-8 C and C++ utility validation.
- **Important symbols/config:** `fcitx_utf8_strncpy/strnlen/get_char`, `utf8::validate`, range iterators, `replaceInvalid`.
- **Dependencies:** `cutf8` C helpers + C++ utf8 wrappers.
- **Integration role:** Fundamental text correctness/safety layer.
- **Risks:** very broad; performance-heavy UCS4 sweep loop may slow CI.
- **Study notes:** Includes invalid-sequence replacement behavior contract (`"?0万"`).

### FILE: `sources/input/fcitx5/test/testxim.cpp`
- **Purpose:** Full XIM client/server integration test against fcitx xim addon.
- **Important symbols/config:** `XMODIFIERS=@im=testxim`, `xcb-imdkit` callbacks, expected multilingual commit text.
- **Dependencies:** xcb/xcb-imdkit, instance/addons, separate thread, event loop watchdog.
- **Integration role:** Verifies XIM frontend interoperability and commit delivery.
- **Risks:** environment-dependent (X server/Xvfb), timing/network event sensitivity; watchdog abort on hang.
- **Study notes:** Test is conditionally disabled in CTest due known fragility.

### FILE: `sources/input/fcitx5/test/testxkbrules.cpp`
- **Purpose:** Smoke test loading/dumping XKB rules.
- **Important symbols/config:** `XkbRules::read` with `XKEYBOARDCONFIG_XKBBASE`, `DEFAULT_XKB_RULES`.
- **Dependencies:** keyboard module parser code and config constants.
- **Integration role:** Ensures parser can read system ruleset.
- **Risks:** depends on host/system xkeyboard config availability.
- **Study notes:** No assertions beyond successful execution/dump.

### FILE: `sources/input/fcitx5/test/uuid`
- **Purpose:** Static UUID fixture used by fallback UUID generation test.
- **Important symbols/config:** `42f9a33a-b4b8-43ca-ae70-6abb89d9340c`.
- **Dependencies:** consumed by `testfallbackuuid`.
- **Integration role:** deterministic entropy source for expected byte comparison.
- **Risks:** accidental edit breaks deterministic assertion.
- **Study notes:** Treat as test data artifact.

### FILE: `sources/input/fcitx5/test/xvfb_wrapper.sh`
- **Purpose:** Starts Xvfb, waits for availability, runs target command, then cleans up.
- **Important symbols/config:** fixed `XVFB_DISPLAY=:9345`, `xprop`-based readiness loop, `trap finish EXIT`.
- **Dependencies:** `Xvfb`, optionally `xprop`.
- **Integration role:** helper for X11-dependent tests in headless CI.
- **Risks:** hardcoded display may collide; readiness loop capped retries.
- **Study notes:** Pattern matches DBus wrapper approach for isolated environment setup.

