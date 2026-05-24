# Research: sources/input/fcitx5/src/lib/fcitx-utils/signals_details.h

Source group: `group-022573-b4351497ab81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/fcitx5/src/lib/fcitx-utils/keysymgen.h`
- **Purpose:** Generated canonical key symbol table (`enum FcitxKeySym`) for fcitx, mapping names to XKB/X11-style keysym numeric values.
- **Important symbols/config:** `FcitxKeySym`, `FcitxKey_*` constants, many compatibility aliases marked deprecated/non-deprecated; wrapped by `FCITX_C_DECL_BEGIN/END` for C ABI.
- **Dependencies:** Only `fcitx-utils/macros.h`; marked private include with IWYU pragma (intended public entry is likely `keysym.h`).
- **Integration role:** Shared key vocabulary across parsing, serialization, logging, hotkey handling, and IM engine logic.
- **Risks:** Very large enum increases compile/parsing cost; alias-heavy surface can hide duplicate values; consumer code may accidentally rely on deprecated spellings.
- **Study notes:** Treat as data source, not behavior. Verify any key-logic against numeric value identity (aliases intentionally collide).

## `sources/input/fcitx5/src/lib/fcitx-utils/library.cpp`
- **Purpose:** Runtime dynamic library loader wrapper around `dlopen/dlsym/dlclose` (+ optional `dlmopen` namespace isolation).
- **Important symbols/config:** `LibraryPrivate`, `Library::load/unload/resolve/findData`, flags from `LibraryLoadHint`; `hasRTLDNoDelete`; `HAS_DLMOPEN`, `RTLD_NODELETE`, `HAVE_SYS_MMAN_H`.
- **Dependencies:** POSIX loader APIs (`dlfcn.h`), file APIs (`fstat/read/mmap`), fcitx helpers (`Flags`, `StandardPaths`, `UnixFD`, `stringutils::backwardSearch`, `UniqueCPtr`).
- **Integration role:** Core plugin/module loading path and metadata extraction path (`findData`) for unloaded binaries.
- **Risks:** `findData` has sharp edges: no explicit null-check after `backwardSearch` before `pos += lenOfMagic`; `mmap` failure handling checks `!data` instead of `MAP_FAILED`; single `read` equality check ignores partial-read retry behavior.
- **Study notes:** Track behavior differences when `PreventUnloadHint` is set and `RTLD_NODELETE` is absent (intentional leak semantics).

## `sources/input/fcitx5/src/lib/fcitx-utils/library.h`
- **Purpose:** Public API for dynamic library operations.
- **Important symbols/config:** `enum class LibraryLoadHint`, `Library` class (`load`, `resolve`, `findData`, `error`, `isNewNamespaceSupported`), `toFunction<void*>` cast helper.
- **Dependencies:** `flags.h`, `macros.h`, STL path/string/function types, export macros.
- **Integration role:** Stable wrapper used by higher-level plugin managers and utility callers instead of raw `dl*` APIs.
- **Risks:** `toFunction` uses `reinterpret_cast` from `void*` to function pointer type (common in POSIX practice, not universally portable by strict C++ standard wording).
- **Study notes:** Default load hint is `PreventUnloadHint`, so unload semantics are intentionally conservative.

## `sources/input/fcitx5/src/lib/fcitx-utils/log.cpp`
- **Purpose:** Logging runtime: category registry, rule parsing, synchronized stream output, message prefix formatting.
- **Important symbols/config:** `LogRegistry`, `LogConfig`, `LogCategory`, `Log::setLogRule`, `Log::logStream`, `LogMessageBuilder`; supports `"notimedate"` rule token.
- **Dependencies:** `std::osyncstream`, `std::format`, chrono/time-zone support gates (`__cpp_lib_chrono`), `stringutils`.
- **Integration role:** Central logging backend used by macros in `log.h`; enforces fatal-abort semantics.
- **Risks:** Global `setLogStream` is documented non-thread-safe; rule parser does not trim whitespace; time formatting is exception-swallowed (silent fallback); changing stream after threads start relies on TLS stream rebinding.
- **Study notes:** Fatal behavior is two-phase via loop macros: may abort even when message is filtered out.

## `sources/input/fcitx5/src/lib/fcitx-utils/log.h`
- **Purpose:** Public logging interface and macros.
- **Important symbols/config:** `LogLevel`, `LogCategory`, `Log`, `LogMessageBuilder`, macros `FCITX_LOG*`, `FCITX_ASSERT`, `FCITX_DEFINE_LOG_CATEGORY`.
- **Dependencies:** Many container headers for generic `operator<<`; `metastring.h` + `source_location` to emit basename-only file names at compile time.
- **Integration role:** Ubiquitous diagnostic layer across fcitx-utils and upper modules.
- **Risks:** Very broad templated stream operators can increase compile time and accidentally accept expensive-to-print types; macro-based control flow can be non-obvious in debugging.
- **Study notes:** `FCITX_LOGC_IF`/`FCITX_LOGC` are `for`-loop constructs enabling scoped builder lifetime and guaranteed newline/flush in destructor.

## `sources/input/fcitx5/src/lib/fcitx-utils/macros.h`
- **Purpose:** Core utility macro toolkit (PIMPL helpers, boilerplate generation, variadic preprocessor utilities, portability attributes).
- **Important symbols/config:** `FCITX_DECLARE_PRIVATE`, `FCITX_D/Q`, property declaration/definition macros, rule-of-five helpers, `FCITX_NODISCARD`, variadic `FCITX_FOR_EACH`.
- **Dependencies:** Minimal STL type traits + compiler feature checks.
- **Integration role:** Foundational header reused throughout fcitx-utils for style consistency and low boilerplate.
- **Risks:** Heavy macro metaprogramming is hard to debug; misuse can produce opaque compile errors; preprocessor recursion depth is fixed to 12 args in `FOR_EACH` utilities.
- **Study notes:** PIMPL and defaulted special-member macros define much of the class ABI conventions in this library.

## `sources/input/fcitx5/src/lib/fcitx-utils/metastring.h`
- **Purpose:** Compile-time string type and transformations (concat, trim, basename extraction).
- **Important symbols/config:** `MetaString<char...>`, `MetaStringBasenameType`, `fcitxMakeMetaString`, `ConcatMetaStringType`, `MetaStringTrimType`.
- **Dependencies:** Template metaprogramming only (`string_view`, `cstddef`).
- **Integration role:** Primarily used by logging macros to embed filename basename without full source path in binary.
- **Risks:** `fcitxMakeMetaString` is fixed-size expansion (256 chars); very long paths may be truncated at compile-time transformation boundary.
- **Study notes:** The trim logic removes trailing `'\0'` from generated char packs; basename helper splits on `'/'` only.

## `sources/input/fcitx5/src/lib/fcitx-utils/misc.cpp`
- **Purpose:** Process and platform misc utilities: detached process launch, process name lookup, `getline` wrapper, Flatpak detection.
- **Important symbols/config:** `startProcess`, `getProcessName`, non-Windows `getline(UniqueCPtr<...>)`, `isInFlatpak`; platform branches for BSD/macOS/Linux/Windows.
- **Dependencies:** POSIX process APIs (`fork`, `setsid`, `execvp`, `waitpid`), platform-specific proc/KVM APIs, fs/log helpers.
- **Integration role:** Shared OS-interaction helpers consumed by higher-level runtime code.
- **Risks:** `startProcess` doesn’t validate empty `args` before `execvp(argv[0], ...)`; macOS `proc_name` branch appears fragile (buffer sizing/return-value interpretation should be rechecked).
- **Study notes:** Double-fork daemonization pattern is intentional to avoid zombies and detach session.

## `sources/input/fcitx5/src/lib/fcitx-utils/misc.h`
- **Purpose:** Public misc helpers and lightweight generic utilities.
- **Important symbols/config:** member-offset helpers (`offsetFromPointerToMember`, `parentFromMember`), `KeyIterator`, `IterRange`, `EnumHash`, `UniqueCPtr`, platform probes (`isAndroid/isApple/isIOS/isEmscripten/isWindows`).
- **Dependencies:** STL templates, `macros.h`, export macros.
- **Integration role:** Header-only utility surface reused broadly (containers, ownership adapters, platform checks).
- **Risks:** `parentFromMember`/offset arithmetic assumes standard-layout-compatible usage patterns; misuse can yield UB.
- **Study notes:** `UniqueCPtr` static assert enforces raw-pointer-size equivalence (no deleter size overhead).

## `sources/input/fcitx5/src/lib/fcitx-utils/misc_p.h`
- **Purpose:** Internal/private helpers for containers, env handling, endian read, and safe pipe creation.
- **Important symbols/config:** `findValue`, `containerContains`, `OrderedSet`, `OrderedMap`, `safePipe`, `checkBoolEnvVar`, `FromLittleEndian32`.
- **Dependencies:** internal headers (`endian_p.h`, `environ.h`), platform IO APIs (`pipe2`, `_pipe`, `fcntl`), config macros.
- **Integration role:** Internal building blocks for predictable-order data structures and cross-platform low-level utilities.
- **Risks:** `OrderedMap::operator[](key_type&&)` uses `emplace(std::move(k), value_type())` pattern that deserves careful audit for correctness/efficiency; `safePipe` fallback doesn’t handle all `fcntl` failure paths explicitly.
- **Study notes:** `OrderedSet` and `OrderedMap` preserve insertion order while allowing hash lookup, useful for deterministic behavior.

## `sources/input/fcitx5/src/lib/fcitx-utils/rect.h`
- **Purpose:** Simple rectangle geometry helper.
- **Important symbols/config:** `Rect` setters/getters, `intersected`, `translated`, `contains`, `distance`, `isEmpty`, stream `operator<<`.
- **Dependencies:** `<algorithm>`, `<ostream>`.
- **Integration role:** Shared geometry primitive for UI/input positioning logic.
- **Risks:** Boundary semantics are mixed: width/height use `x2-x1` (half-open style), but `contains` uses inclusive comparisons (`<= x2`), which can create off-by-one inconsistencies.
- **Study notes:** Non-const `intersected` is a compatibility wrapper marked `FIXME` to remove.

## `sources/input/fcitx5/src/lib/fcitx-utils/semver.cpp`
- **Purpose:** Semantic Versioning 2.0 parsing, formatting, and comparison implementation.
- **Important symbols/config:** `PreReleaseId` variant (numeric/string), `SemanticVersion::parse/toString/compare`; helper consumers for numeric, prerelease, build sections.
- **Dependencies:** `charutils`, `stringutils`, STL parsing (`from_chars`), formatting (`std::format`), `MakeIterRange`.
- **Integration role:** Version negotiation/compat checks in plugin or component compatibility paths.
- **Risks:** Strict parser by design; rejects leading-zero numeric identifiers and malformed separators; callers must handle `std::nullopt` instead of partial acceptance.
- **Study notes:** Comparison correctly ignores build metadata and applies prerelease precedence rules (numeric < alphanumeric, shorter prerelease list wins only after equal prefix).

## `sources/input/fcitx5/src/lib/fcitx-utils/semver.h`
- **Purpose:** Public SemVer API and relational operators.
- **Important symbols/config:** `PreReleaseId`, `SemanticVersion`, property-style accessors via macros, comparison operators, log streaming overload.
- **Dependencies:** `macros.h`, `log.h`, STL optional/variant/vector.
- **Integration role:** Exposes stable value object for semantic versions in higher-level code.
- **Risks:** `SemanticVersion` default is `0.1.0`; code assuming `0.0.0` default may misbehave if it skips explicit initialization.
- **Study notes:** Inline operators all delegate to `compare`, keeping ordering semantics centralized.

## `sources/input/fcitx5/src/lib/fcitx-utils/signals.h`
- **Purpose:** Lightweight signal-slot system with connection tracking and optional return-value combiners.
- **Important symbols/config:** `Signal<Signature, Combiner>`, `Connection`, `ScopedConnection`, `LastValue<T>`, `SignalBase`.
- **Dependencies:** `handlertable`, intrusive list, trackable object refs, tuple helpers, `<functional>`.
- **Integration role:** Event dispatch primitive across fcitx components without hard coupling between producers/consumers.
- **Risks:** No explicit thread-safety guarantees; lifetime management depends on `ConnectionBody` ownership discipline; move-only semantics of `ScopedConnection` can surprise if copied patterns are expected.
- **Study notes:** `Signal` move is cheap via `unique_ptr` to internal `SignalData`; destructor disconnects all live connections.

## `sources/input/fcitx5/src/lib/fcitx-utils/signals_details.h`
- **Purpose:** Internal machinery for invoking slot tables and managing connection bodies.
- **Important symbols/config:** `Invoker`, `SlotInvokeIterator`, `MakeSlotInvokeIterator`, `ConnectionBody`.
- **Dependencies:** handler table view iterators, intrusive list, trackable object.
- **Integration role:** Bridges `Signal` runtime call path (`operator()`) to lazy iterator-based combiner consumption.
- **Risks:** Iterator dereference executes callbacks, so side effects happen during iteration; reentrancy/mutation behavior depends on `HandlerTableView` guarantees.
- **Study notes:** `ConnectionBody` owns `HandlerTableEntryBase` and removes itself from intrusive list on destruction, making `Connection::disconnect()` a `delete`-driven operation.

