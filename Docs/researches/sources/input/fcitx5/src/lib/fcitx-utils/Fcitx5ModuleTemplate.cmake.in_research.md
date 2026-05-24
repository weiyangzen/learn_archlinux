# Research: sources/input/fcitx5/src/lib/fcitx-utils/Fcitx5ModuleTemplate.cmake.in

Source group: `group-022570-685d31c09ef1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-utils/CMakeLists.txt`
- **Purpose:** Build/install recipe for `Fcitx5Utils` core utility library.
- **Key config/symbols:** `ENABLE_DBUS`, `FCITX_EVENT_LOOP_BACKEND` (`libuv`/`systemd`/`none`), platform split (`WIN32`), source/header sets, `ecm_setup_version`, `generate_export_header`.
- **Dependencies:** `DL::DL`, `LibIntl::LibIntl`, `Pthread::Pthread`, optional `PkgConfig::DBus`, `Systemd::Systemd`, `LIBUV_TARGET`, `LibKVM::LibKVM`.
- **Integration role:** Produces `Fcitx5Utils` target, alias `Fcitx5::Utils`, pkg-config file, CMake package files/macros for downstream addons/modules.
- **Risks/study notes:** Build matrix complexity is high (DBus backend + event loop backend combinations); deprecated files are intentionally still built with warning suppression.

### `sources/input/fcitx5/src/lib/fcitx-utils/Fcitx5Download.cmake.in`
- **Purpose:** Template script for verified download during build.
- **Key config/symbols:** `file(DOWNLOAD ...)`, `EXPECTED_HASH SHA256=...`, `TLS_VERIFY ON`, fallback hash recheck and removal.
- **Dependencies:** CMake script mode only.
- **Integration role:** Instantiated by `fcitx5_download()` macro into per-target download scripts.
- **Risks/study notes:** Existing bad files are removed but not re-downloaded in the same pass; next build invocation performs download.

### `sources/input/fcitx5/src/lib/fcitx-utils/Fcitx5Macros.cmake`
- **Purpose:** Shared CMake helper API for addon/module export, translation generation, download/extract helpers.
- **Key config/symbols:** `BUILD_SHARED_FCITX_ADDON`, `fcitx5_import_addons`, `fcitx5_get_addon_targets`, `fcitx5_download`, `fcitx5_extract`, `fcitx5_export_module`, `fcitx5_translate_desktop_file`, `fcitx5_install_translation`, `fcitx5_add_i18n_definition`, `add_fcitx5_addon`.
- **Dependencies:** `WriteBasicConfigVersionFile`, gettext `msgfmt`, CMake custom commands/targets.
- **Integration role:** Core developer-facing build API consumed by fcitx addons and modules.
- **Risks/study notes:** `fcitx5_add_i18n_definition` has `message(${FCITX5_AID_TARGETS})` debug noise; target-name uniqueness helper avoids duplicate custom target collisions.

### `sources/input/fcitx5/src/lib/fcitx-utils/Fcitx5ModuleTemplate.cmake.in`
- **Purpose:** Generated minimal CMake config for exported module interface target.
- **Key config/symbols:** Guard on `TARGET`, creates `@FEM_TARGET@-interface`, alias `Fcitx5::Module::@FEM_EXPORTNAME@`, sets include dirs.
- **Dependencies:** Consumed via `configure_file` in macro.
- **Integration role:** Lets downstream `find_package` expose module include-only contract.
- **Risks/study notes:** Pure interface export; no transitive link libs encoded here.

### `sources/input/fcitx5/src/lib/fcitx-utils/Fcitx5Utils.pc.in`
- **Purpose:** pkg-config metadata for C/C++ consumers.
- **Key config/symbols:** `prefix`, `libdir`, `includedir`, `Libs: -lFcitx5Utils`, `Cflags`.
- **Dependencies:** Installed by CMake configure/install.
- **Integration role:** Non-CMake consumption path.
- **Risks/study notes:** Version uses `@FCITX_VERSION@` (project-level), not library SONAME field.

### `sources/input/fcitx5/src/lib/fcitx-utils/Fcitx5UtilsConfig.cmake.in`
- **Purpose:** Installed CMake package config defining fcitx install path scheme for downstream builds.
- **Key config/symbols:** `FCITX_INSTALL_USE_FCITX_SYS_PATHS` option, many `FCITX_INSTALL_*` variables.
- **Dependencies:** `GNUInstallDirs`, included `Fcitx5UtilsTargets.cmake` and `Fcitx5Macros.cmake`.
- **Integration role:** Controls where addons/modules install when built against Fcitx5Utils.
- **Risks/study notes:** Typo `CAMKE_INSTALL_FULL_SYSCONFDIR` likely bug (should be `CMAKE_...`), can break `FCITX_INSTALL_SYSCONFDIR` in non-system-path mode.

### `sources/input/fcitx5/src/lib/fcitx-utils/capabilityflags.h`
- **Purpose:** Bitflag enum for input-context capabilities.
- **Key config/symbols:** `enum class CapabilityFlag : uint64_t`, aliases like `PasswordOrSensitive`, `using CapabilityFlags = Flags<CapabilityFlag>`.
- **Dependencies:** `fcitx-utils/flags.h`.
- **Integration role:** Capability negotiation contract between frontend/client and IM framework.
- **Risks/study notes:** Typos preserved in ABI/API (`UppwercaseSentences`); bit positions split for fcitx4 compatibility and fcitx5 extensions.

### `sources/input/fcitx5/src/lib/fcitx-utils/charutils.h`
- **Purpose:** Locale-independent ASCII-only character helpers.
- **Key config/symbols:** `islower/isupper/tolower/toupper/isspace/isdigit/isprint/toHex/fromHex/isxdigit`.
- **Dependencies:** `<limits>`.
- **Integration role:** Used by parsers to avoid locale-sensitive libc behavior.
- **Risks/study notes:** `isprint` boundary is custom (not libc-compatible), suitable only for ASCII assumptions.

### `sources/input/fcitx5/src/lib/fcitx-utils/color.cpp`
- **Purpose:** `Color` implementation for parse/format and channel conversion.
- **Key config/symbols:** `setFromString`, `toString`, 8-bit external ↔ 16-bit internal channel mapping.
- **Dependencies:** `charutils`, STL, `<cmath>`.
- **Integration role:** Shared color utility for config/UI style representations.
- **Risks/study notes:** Hex digit scan uses bitwise `|` in condition (works on bools but atypical); parser accepts `#RRGGBB`/`#RRGGBBAA` or `r g b`.

### `sources/input/fcitx5/src/lib/fcitx-utils/color.h`
- **Purpose:** Public `Color` API and `ColorParseException`.
- **Key config/symbols:** constructors from channels/string, float/int setters/getters, `toString`, comparison operators.
- **Dependencies:** export macros, std headers.
- **Integration role:** ABI surface for color handling in fcitx utils.
- **Risks/study notes:** Non-const `operator!=` kept for compatibility (`FIXME` comment).

### `sources/input/fcitx5/src/lib/fcitx-utils/connectableobject.cpp`
- **Purpose:** Runtime signal registry/lifecycle management for `ConnectableObject`.
- **Key config/symbols:** map of signal name → `SignalBase`, `destroyed_` flag, `destroy()` flow emits `Destroyed`.
- **Dependencies:** `signals.h`, pimpl macros.
- **Integration role:** Base implementation used by signal-enabled utility classes.
- **Risks/study notes:** Correctness relies on registered signal names matching compile-time signature strings.

### `sources/input/fcitx5/src/lib/fcitx-utils/connectableobject.h`
- **Purpose:** Signal-capable base class and signal declaration macros.
- **Key config/symbols:** `FCITX_DECLARE_SIGNAL`, `SignalAdaptor`, `connect`, `emit`, `disconnectAll`, `Destroyed` signal.
- **Dependencies:** `signals.h`, `metastring.h`, `macros.h`.
- **Integration role:** Core event/callback plumbing across utility layer.
- **Risks/study notes:** `disconnectAll`/`emit` assume signal exists; misuse of undeclared signal type would crash via cast.

### `sources/input/fcitx5/src/lib/fcitx-utils/cutf8.cpp`
- **Purpose:** C-style UTF-8 helpers (length, decode, validation, copy, convert).
- **Key config/symbols:** `fcitx_utf8_get_char(_validated)`, `fcitx_utf8_check_string`, `fcitx_ucs4_to_utf8`, `FCITX_UTF8_MAX_LENGTH`.
- **Dependencies:** `utf8.h`.
- **Integration role:** Legacy-compatible UTF-8 utility layer used by C and mixed C++ code.
- **Risks/study notes:** Supports historical 5/6-byte forms (not modern UTF-8); validated path rejects invalid Unicode via `UNICODE_VALID`.

### `sources/input/fcitx5/src/lib/fcitx-utils/cutf8.h`
- **Purpose:** Public C-style UTF-8 API declarations.
- **Key config/symbols:** exported functions and `FCITX_UTF8_MAX_LENGTH 6`.
- **Dependencies:** export macros, `<cstdint>`.
- **Integration role:** Stable header for older call sites and C-like interfaces.
- **Risks/study notes:** API semantics include sentinel values `(uint32_t)-1/-2`; callers must handle explicitly.

### `sources/input/fcitx5/src/lib/fcitx-utils/element.cpp`
- **Purpose:** Graph/hierarchy edge management for `Element`.
- **Key config/symbols:** ordered parent/child sets, `addEdge/removeEdge`, insertion with order preservation.
- **Dependencies:** `misc_p.h` (`OrderedSet`), `connectableobject`.
- **Integration role:** Reusable composition primitive for UI/object relationship modeling.
- **Risks/study notes:** Supports DAG-like multi-parent relations; no cycle prevention logic here.

### `sources/input/fcitx5/src/lib/fcitx-utils/element.h`
- **Purpose:** Public `Element` base API.
- **Key config/symbols:** `isChild/isParent`, protected parent/child access, edge mutation helpers.
- **Dependencies:** `connectableobject.h`, pimpl macros.
- **Integration role:** Extensible base for components needing ordered relation topology.
- **Risks/study notes:** Mutation API is protected but still low-level; subclass invariants must be enforced externally.

### `sources/input/fcitx5/src/lib/fcitx-utils/endian_p.h`
- **Purpose:** Internal cross-platform endianness and byte-swap abstraction.
- **Key config/symbols:** platform-specific `htobe/le` macros; `hostByteOrder()`, `isLittleEndian()`.
- **Dependencies:** `<endian.h>`/Apple `OSByteOrder`/Windows byte-swap intrinsics.
- **Integration role:** Private utility for binary serialization/parsing internals.
- **Risks/study notes:** Header defines macros globally; include-order conflicts are possible in mixed code.

### `sources/input/fcitx5/src/lib/fcitx-utils/environ.cpp`
- **Purpose:** Portable environment variable get/set wrappers with UTF-16 handling on Windows.
- **Key config/symbols:** `setEnvironment`, `getEnvironment`, `getEnvironmentOrEmpty`.
- **Dependencies:** `stringutils`, `utf8`; WinAPI on `_WIN32`.
- **Integration role:** Consistent env access for cross-platform fcitx code.
- **Risks/study notes:** On POSIX, null-variable checks are absent and delegated to libc behavior; Windows path expands `%VAR%` content.

### `sources/input/fcitx5/src/lib/fcitx-utils/environ.h`
- **Purpose:** Public declarations for environment helpers.
- **Key config/symbols:** optional-returning `getEnvironment`, `since 5.1.13`.
- **Dependencies:** `<optional>`, export macros.
- **Integration role:** Newer utility header for runtime config/env lookup.
- **Risks/study notes:** Include guard name `_FCITX_UTILS_SHIM_WIN32_H_` is misleading for a cross-platform header.

### `sources/input/fcitx5/src/lib/fcitx-utils/event.cpp`
- **Purpose:** `EventLoop` facade wrapping selected `EventLoopInterface` backend.
- **Key config/symbols:** static factory (`setEventLoopFactory`), forwarding methods, V2 async support via `dynamic_cast`.
- **Dependencies:** `event_p.h`, `eventloopinterface.h`.
- **Integration role:** Public high-level event loop object used by components.
- **Risks/study notes:** `event_none` backend yields null impl and constructor throws runtime error.

### `sources/input/fcitx5/src/lib/fcitx-utils/event.h`
- **Purpose:** Public `EventLoop` API.
- **Key config/symbols:** `addIOEvent/addTimeEvent/addExitEvent/addDeferEvent/addPostEvent/addAsyncEvent`, deprecated `impl()`.
- **Dependencies:** `eventloopinterface.h`, `flags.h`.
- **Integration role:** Stable API boundary over pluggable loop backends.
- **Risks/study notes:** Async event has strict lifetime/thread rules documented; misuse can race.

### `sources/input/fcitx5/src/lib/fcitx-utils/event_libuv.cpp`
- **Purpose:** libuv backend implementation for event loop interfaces.
- **Key config/symbols:** `EventLoopLibUV`, `LibUVSource*`, callbacks (`IOEventCallback`, `TimeEventCallback`, etc.), default factory.
- **Dependencies:** `libuv`, `trackableobject`, logging.
- **Integration role:** One primary backend selected by build option.
- **Risks/study notes:** Handle lifecycle is manual (`calloc/free` + `uv_close`); callback exception handling aborts flow via fatal logs.

### `sources/input/fcitx5/src/lib/fcitx-utils/event_libuv.h`
- **Purpose:** libuv backend type definitions and source wrappers.
- **Key config/symbols:** `UVLoop`, `LibUVSourceBase`, templated `LibUVSource`, `EventLoopLibUV`.
- **Dependencies:** `uv.h`, `eventloopinterface.h`, `trackableobject`.
- **Integration role:** Internal contract between facade and libuv event primitives.
- **Risks/study notes:** State transitions trigger handle recreation; correctness depends on `resetEvent()` ordering.

### `sources/input/fcitx5/src/lib/fcitx-utils/event_none.cpp`
- **Purpose:** “no backend” stub.
- **Key config/symbols:** `createDefaultEventLoop() -> nullptr`, impl name `"none"`.
- **Dependencies:** event private headers.
- **Integration role:** Compile-time fallback when no event backend is enabled.
- **Risks/study notes:** Any runtime `EventLoop` construction fails by design.

### `sources/input/fcitx5/src/lib/fcitx-utils/event_p.h`
- **Purpose:** Internal backend factory declarations.
- **Key config/symbols:** `createDefaultEventLoop()`, `defaultEventLoopImplementation()`.
- **Dependencies:** `eventloopinterface.h`.
- **Integration role:** Bridge between public `EventLoop` and backend-specific TU.
- **Risks/study notes:** Build must ensure exactly one backend implementation is linked.

### `sources/input/fcitx5/src/lib/fcitx-utils/event_sdevent.cpp`
- **Purpose:** systemd `sd-event` backend implementation.
- **Key config/symbols:** `EventLoopSDEvent`, `SDEventSource*`, epoll flag conversion, async via self-pipe.
- **Dependencies:** `systemd/sd-event.h`, `epoll`, `UnixFD`, fs safe IO.
- **Integration role:** Alternative primary backend for Linux/systemd environments.
- **Risks/study notes:** Some callbacks call `std::abort()` on exception; self-pipe async relies on non-blocking-safe write/read behavior.

### `sources/input/fcitx5/src/lib/fcitx-utils/eventdispatcher.cpp`
- **Purpose:** Thread-safe task posting into an event loop.
- **Key config/symbols:** mutex-protected queue, `attach/detach`, `schedule`, internal `dispatchEvent`.
- **Dependencies:** `EventLoop::addAsyncEvent`.
- **Integration role:** Safer cross-thread dispatch wrapper over raw async event source.
- **Risks/study notes:** `schedule(nullptr)` intentionally wakes loop; calling `schedule` before `attach` is a no-op for non-null functors.

### `sources/input/fcitx5/src/lib/fcitx-utils/eventdispatcher.h`
- **Purpose:** Public API for `EventDispatcher`.
- **Key config/symbols:** `scheduleWithContext` using `TrackableObjectReference`.
- **Dependencies:** `trackableobject.h`, functionals.
- **Integration role:** Common primitive for worker-thread → loop-thread handoff.
- **Risks/study notes:** `attach/detach` must run on loop thread; contract is documented but not runtime-enforced.

### `sources/input/fcitx5/src/lib/fcitx-utils/eventloopinterface.cpp`
- **Purpose:** Shared event-loop utilities and base destructors.
- **Key config/symbols:** `now(clockid_t)`, `timespec_load`, `EventLoopException` message formatting, `EventSourceTime::setNextInterval`.
- **Dependencies:** `<format>`, `clock_gettime`.
- **Integration role:** Backend-agnostic implementation helpers.
- **Risks/study notes:** Uses C++20 `std::format`; toolchain/library support required.

### `sources/input/fcitx5/src/lib/fcitx-utils/eventloopinterface.h`
- **Purpose:** Abstract event loop/source interfaces and callback types.
- **Key config/symbols:** `IOEventFlag`, `EventSource*` hierarchy, `EventLoopInterface`, `EventLoopInterfaceV2`.
- **Dependencies:** `flags.h`, export macros.
- **Integration role:** Backend contract implemented by libuv/systemd backends and consumed by `EventLoop`.
- **Risks/study notes:** Async callback coalescing behavior is documented (“multiple send may trigger once”).

### `sources/input/fcitx5/src/lib/fcitx-utils/fdstreambuf.cpp`
- **Purpose:** `std::streambuf` adapters for file descriptors (read/write).
- **Key config/symbols:** `IFDStreamBuf`, `OFDStreamBuf`, buffering, `xwrite/xwritev`, seek support.
- **Dependencies:** POSIX IO (`read/write/lseek`), `fs::safeRead/safeWrite`, `UnixFD`.
- **Integration role:** Bridges low-level fd IO with iostream APIs.
- **Risks/study notes:** `xwritev` pointer update for second buffer appears error-prone (`s2 += bytesToWrite2` after decrement) and merits close audit/testing.

### `sources/input/fcitx5/src/lib/fcitx-utils/fdstreambuf.h`
- **Purpose:** Public declarations for fd-based stream buffers.
- **Key config/symbols:** owning vs non-owning constructors, `is_open/close/fd`, virtual overrides.
- **Dependencies:** `unixfd.h`, `streambuf`.
- **Integration role:** New utility API (`since 5.1.13`) for stream-style fd access.
- **Risks/study notes:** Header lacks include guard in snippet; likely protected by project include discipline but should be verified.

### `sources/input/fcitx5/src/lib/fcitx-utils/flags.h`
- **Purpose:** Type-safe enum bitflag wrapper template.
- **Key config/symbols:** `Flags<Enum>` operators, `test/testAny`, `unset`, integer conversion.
- **Dependencies:** `<type_traits>`.
- **Integration role:** Core foundation used across key states, capabilities, IO flags, etc.
- **Risks/study notes:** Explicit integer constructor is non-constexpr; implicit `operator storage_type` can enable accidental arithmetic.

### `sources/input/fcitx5/src/lib/fcitx-utils/fs.cpp`
- **Purpose:** Filesystem/path/FD helper implementations.
- **Key config/symbols:** `isdir/isreg/isexe/islnk`, `cleanPath`, recursive `makePath`, `dirName/baseName`, `safeRead/safeWrite`, `readlink`, `modifiedTime`, `openFD`.
- **Dependencies:** POSIX syscalls + C++ `std::filesystem`.
- **Integration role:** Low-level file/path utility layer reused throughout project.
- **Risks/study notes:** `cleanPath` is custom algorithm (not equivalent to full path canonicalization); Windows behavior differs for symlink helpers.

### `sources/input/fcitx5/src/lib/fcitx-utils/fs.h`
- **Purpose:** Public filesystem helper API.
- **Key config/symbols:** exported utility functions and deprecated overloads.
- **Dependencies:** `misc.h` for `UniqueFilePtr`.
- **Integration role:** Shared convenience layer for path checks and safe FD operations.
- **Risks/study notes:** Mixed deprecated/new signatures can cause overload ambiguity in transitional code.

### `sources/input/fcitx5/src/lib/fcitx-utils/fs_deprecated.cpp`
- **Purpose:** Deprecated compatibility wrappers and `StandardPathFile` overload support.
- **Key config/symbols:** string-based `makePath/baseName/modifiedTime`, deprecated `openFD(StandardPathFile&)`.
- **Dependencies:** `standardpath.h`, `fs.h`.
- **Integration role:** ABI continuity for older consumers.
- **Risks/study notes:** Marked for removal in future releases; migration path should use `std::filesystem` and `UnixFD`.

### `sources/input/fcitx5/src/lib/fcitx-utils/gen-hotkey.sh`
- **Purpose:** Regenerate key symbol data from upstream `libxkbcommon` header.
- **Key config/symbols:** downloads `xkbcommon-keysyms.h`, transforms via `grep/sed`, runs `update-keydata.py`.
- **Dependencies:** `wget`, `grep`, `sed`, `python3`.
- **Integration role:** Maintainer tooling for key name tables.
- **Risks/study notes:** Script is network- and toolchain-dependent, uses mutable upstream `master` ref (non-reproducible unless pinned).

### `sources/input/fcitx5/src/lib/fcitx-utils/handlertable.h`
- **Purpose:** Callback handler table abstractions (single-list and keyed multi-list).
- **Key config/symbols:** `HandlerTable`, `MultiHandlerTable`, `add()`, `view()`, key add/remove hooks.
- **Dependencies:** intrusive list + details header.
- **Integration role:** Lightweight lifecycle-safe registration management.
- **Risks/study notes:** `view()` returns snapshot-like iterable over shared handler pointers, not direct structural iterator.

### `sources/input/fcitx5/src/lib/fcitx-utils/handlertable_details.h`
- **Purpose:** Internal storage/iterator mechanics for handler tables.
- **Key config/symbols:** `HandlerTableEntry`, `ListHandlerTableEntry`, `MultiHandlerTableEntry`, `HandlerTableView::iterator`.
- **Dependencies:** `intrusivelist.h`, shared_ptr/unique_ptr trick.
- **Integration role:** Enables entry destruction without invalidating existing views.
- **Risks/study notes:** Iterator constructor null-check condition is odd (`!*parentIter_ && !**parentIter_`), worth targeted test coverage.

### `sources/input/fcitx5/src/lib/fcitx-utils/i18n.cpp`
- **Purpose:** gettext domain registration and translation helpers.
- **Key config/symbols:** `translate*`, `translateCtx*`, `translateDomain*`, `registerDomain`, internal `GettextManager`.
- **Dependencies:** `libintl`, `StandardPaths`.
- **Integration role:** Runtime i18n facade used across fcitx utilities and UI strings.
- **Risks/study notes:** Domain set is process-global and mutex-protected; context translations use `ctx + '\004' + msgid` gettext convention.

### `sources/input/fcitx5/src/lib/fcitx-utils/i18n.h`
- **Purpose:** Public i18n API and translation macros (`_`, `C_`, `D_`, `N_`, `NC_`).
- **Key config/symbols:** C++20 formatted translate templates under `__cplusplus >= 202002L`.
- **Dependencies:** `<format>` conditionally.
- **Integration role:** Primary include for translatable string callsites.
- **Risks/study notes:** Macro behavior changes with `FCITX_GETTEXT_DOMAIN`; include-order/domain-definition discipline matters.

### `sources/input/fcitx5/src/lib/fcitx-utils/i18nstring.cpp`
- **Purpose:** Locale-specific string selection with system-locale normalization.
- **Key config/symbols:** `I18NString::match`, locale parsing (`language[_TERRITORY][.codeset][@modifier]`), fallback chain.
- **Dependencies:** `charutils`, `environ`, `setlocale`.
- **Integration role:** Lightweight localized-string container logic.
- **Risks/study notes:** Platform-specific locale probing differences (Android/macOS/Windows via `FCITX_LOCALE`) can produce surprising fallback behavior.

### `sources/input/fcitx5/src/lib/fcitx-utils/i18nstring.h`
- **Purpose:** `I18NString` data structure for default + per-locale values.
- **Key config/symbols:** `set`, `clear`, `match`, equality ops, getters.
- **Dependencies:** STL only.
- **Integration role:** Used where serialized/user-provided localized strings are needed without gettext domain.
- **Risks/study notes:** Locale keys are raw strings; normalization only happens at lookup time.

### `sources/input/fcitx5/src/lib/fcitx-utils/inputbuffer.cpp`
- **Purpose:** UTF-8 aware editable input buffer with cursor and size constraints.
- **Key config/symbols:** options (`AsciiOnly`, `FixedCursor`), `type/erase/setCursor`, byte-index accelerator arrays (`sz_`, `acc_`).
- **Dependencies:** `utf8.h`, pimpl macros.
- **Integration role:** Core preedit/edit buffer primitive for input methods.
- **Risks/study notes:** `setCursor` range check appears to test `d->cursor_ > size()` instead of `cursor > size()` (likely bug); lazy index cache invalidation logic is nontrivial and worth tests.

### `sources/input/fcitx5/src/lib/fcitx-utils/inputbuffer.h`
- **Purpose:** Public API for editable preedit buffer.
- **Key config/symbols:** typing overloads, cursor APIs, deletion helpers (`del`, `backspace`), options flags.
- **Dependencies:** `flags.h`, export macros.
- **Integration role:** Consumer-facing text buffer abstraction used by engines/frontends.
- **Risks/study notes:** Throws exceptions on invalid UTF-8 and invalid cursor operations in some modes.

### `sources/input/fcitx5/src/lib/fcitx-utils/intrusivelist.h`
- **Purpose:** Generic intrusive doubly-linked list and iterator templates.
- **Key config/symbols:** `IntrusiveListNode`, `IntrusiveListBase`, node getter adapters, `IntrusiveList`.
- **Dependencies:** `misc.h` for `parentFromMember`.
- **Integration role:** Foundational container for handler tables and ordered sets.
- **Risks/study notes:** `erase(iterator start, iterator end)` appears to use `start->pointed_node()` (suspicious for iterator API); template paths may hide latent compile issues until instantiated.

### `sources/input/fcitx5/src/lib/fcitx-utils/key.cpp`
- **Purpose:** Key parsing, normalization, matching, localization, keysym/unicode conversion.
- **Key config/symbols:** `Key::check/normalize/toString`, modifier logic, `keySymFromString`, `keySymToUnicode`, `keyListFromString`, localized key-name map.
- **Dependencies:** generated key tables (`keynametable*.h`, `keydata.h`), `utf8`, `i18n`.
- **Integration role:** Central keyboard abstraction across input handling and config parsing.
- **Risks/study notes:** Backward-compatible parsing accepts legacy modifier notations; behavior for modifiers/release matching is intentionally complex and should be regression-tested heavily.

### `sources/input/fcitx5/src/lib/fcitx-utils/key.h`
- **Purpose:** Public `Key` API and key state aliases.
- **Key config/symbols:** `KeySym`, `KeyStates`, `KeyStringFormat`, static conversion helpers, list utilities.
- **Dependencies:** `keysym.h`, `flags.h`.
- **Integration role:** Stable keyboard event/config representation type.
- **Risks/study notes:** Normalization semantics intentionally rewrite case/modifier combinations; callers should normalize consistently before comparison.

### `sources/input/fcitx5/src/lib/fcitx-utils/keydata.cpp`
- **Purpose:** Builds unicode→keysym lookup table from generated keysym data.
- **Key config/symbols:** `unicode_to_keysym_tab()` static lazy-initialized sorted table.
- **Dependencies:** `keydata.h`, generated `keysym_to_unicode_tab`.
- **Integration role:** Performance helper for `Key::keySymFromUnicode`.
- **Risks/study notes:** One-time sort at static init; thread-safe since C++11 local static initialization semantics.

