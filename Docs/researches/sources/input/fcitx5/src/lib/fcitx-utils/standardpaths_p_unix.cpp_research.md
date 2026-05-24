# Research: sources/input/fcitx5/src/lib/fcitx-utils/standardpaths_p_unix.cpp

Source group: `group-022574-1dfef3850294`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `standardpath.cpp`
- **Purpose:** Implements legacy `StandardPath` path resolution and file operations over XDG-style user/system directories, plus safe-write helpers.
- **Important symbols/config:** `StandardPathPrivate`, `defaultPath`, `defaultPaths`, `scanDirectories`, `open/openUser/openSystem/openAll`, `openUserTemp`, `safeSave`, `locateWithFilter`, `multiOpen*`, env toggles `SKIP_FCITX_PATH` / `SKIP_FCITX_USER_PATH`.
- **Dependencies:** `fs`, `stringutils`, `environ`, POSIX file APIs (`open`, `mkstemp`, `fsync`, `rename`, `stat`), Windows `_commit/_wchmod` branches.
- **Integration role:** Core legacy abstraction used by callers that still rely on string-based path APIs and deprecated filter helpers.
- **Risks:** Silent fallbacks (`{}` paths), runtime-dir permission checks can disable runtime path, callback exceptions are swallowed in `safeSave`, `locate` checks regular file but new API may differ.
- **Study notes:** Compare behavior against new `StandardPaths` (filesystem-based) to avoid semantic drift during migration.

## `standardpath.h`
- **Purpose:** Declares deprecated legacy path API and filter combinators.
- **Important symbols/config:** `StandardPath::Type`, `StandardPathFile`, `StandardPathTempFile`, `filter::Chainer/Not/Prefix/Suffix/User`, templated `locate/multiOpen/multiOpenAll`.
- **Dependencies:** `UnixFD`, `Flags`-style conversion bridge via `StandardPathsTypeConverter`.
- **Integration role:** Public compatibility surface for existing code while newer code moves to `StandardPaths`.
- **Risks:** Deprecated API still widely usable; template filters can hide expensive directory scans.
- **Study notes:** Header docs emphasize avoiding `locate+open` race by preferring `open`.

## `standardpaths.cpp`
- **Purpose:** Implements modern `StandardPaths` using `std::filesystem` and mode/options flags.
- **Important symbols/config:** global singleton with mutex, `StandardPathsMode` (`User/System`), options from env (`SKIP_FCITX_PATH`, `SKIP_FCITX_SYSTEM_PATH`, `SKIP_FCITX_USER_PATH`), `openPath`, `safeSave`.
- **Dependencies:** `StandardPathsPrivate`, `filesystem`, `UnixFD`, `fs`, `stringutils`.
- **Integration role:** New primary path/location/open API for fcitx utilities.
- **Risks:** `locate`/`locateAll` use `exists` (not necessarily regular files), callback-based scans depend on directory iterator error handling, `safeSave` rename semantics vary cross-filesystem.
- **Study notes:** `openPath` centralizes Unicode-safe open behavior on Windows.

## `standardpaths.h`
- **Purpose:** Public interface for modern path handling abstraction.
- **Important symbols/config:** `StandardPathsType`, `StandardPathsMode`, `StandardPathsOption`, `StandardPathsFilterCallback`, `pathfilter::extension`.
- **Dependencies:** `Flags`, `UnixFD`, `std::filesystem`, `std::span`.
- **Integration role:** Preferred replacement for `StandardPath`; cleaner API and explicit mode/option control.
- **Risks:** API allows broad `locate` predicates; careless filters may traverse large trees.
- **Study notes:** Docs note removed obsolete helpers and better composability with `std::filesystem`.

## `standardpaths_p.h`
- **Purpose:** Internal state/algorithms for `StandardPaths`.
- **Important symbols/config:** per-type directory vectors with user entry at index `0`, `directories()` mode slicing, `scanDirectories`, `openUserTemp`, symlink resolution (`symlinkTarget`), global singleton storage.
- **Dependencies:** `fs::makePath`, `mkstemp`, `UnixFD`, `std::filesystem`.
- **Integration role:** Shared private logic for platform-specific path initialization files.
- **Risks:** Implicit invariant “vector size >= 1” enforced by asserts; symlink resolution depth limit 128 can mask cyclic links by fallback.
- **Study notes:** `maybeUpdateModes` only unsets user mode; system/builtin filtering is handled during path construction.

## `standardpaths_p_unix.cpp`
- **Purpose:** Unix-specific initialization for `StandardPathsPrivate`.
- **Important symbols/config:** `defaultPaths()` XDG/env parsing, dedup+normalize, built-in injection (`configdir/pkgconfigdir/datadir/pkgdatadir/addondir`), `fcitxPath` map from compile-time install macros.
- **Dependencies:** XDG env vars, `stringutils::split`, ranges/views, `config.h` install constants.
- **Integration role:** Defines effective search order on Linux/Unix.
- **Risks:** Throws if `HOME` missing for relative fallbacks; built-in pkg-path injection gated by `isFcitx` and key prefix assumptions.
- **Study notes:** User path always inserted first; `SkipSystemPath` and `SkipBuiltInPath` act at list construction time.

## `standardpaths_p_win.cpp`
- **Purpose:** Windows-specific path policy and built-in path derivation.
- **Important symbols/config:** known-folder retrieval (`RoamingAppData`, `LocalAppData`/`LocalAppDataLow`), `builtinPath` from executable layout (`.../bin` parent), `getTempPath` (`GetTempPath2W` fallback), `getPath` per `StandardPathsType`.
- **Dependencies:** Win32 APIs (`GetModuleFileNameW`, `SHGetKnownFolderPath`, token integrity APIs), UTF/path normalization helpers.
- **Integration role:** Provides Windows-equivalent user/system/builtin directory layering.
- **Risks:** Assumes executable is under `bin`; throws if layout unexpected. Addon/data path behavior differs from Unix (not XDG-like).
- **Study notes:** Normalizes slashes and deduplicates; low-integrity process gets `LocalAppDataLow`.

## `stringutils.cpp`
- **Purpose:** Implements string utilities: split/join helpers, replace, trim, escaping, backward search, parsing helpers.
- **Important symbols/config:** `details::concatPieces`, `concatPathPieces`, `split` with `SplitBehavior`, `replaceAll`, `backwardSearch`, `unescape`, `escapeForValue`, `consumeMaybeEscapedValue`.
- **Dependencies:** `charutils`, `FCITX_WHITESPACE`, STL containers/string_view.
- **Integration role:** Foundational helper layer used heavily by path/config parsing code.
- **Risks:** `split` treats `delim` as a character set (`find_first_of`), not full-token separator; callers may misread semantics.
- **Study notes:** Escape/unescape tables are constexpr and intentionally limited to a small set of escape sequences.

## `stringutils.h`
- **Purpose:** Public declarations and templates for string utility toolkit.
- **Important symbols/config:** `split`, `trim*`, `replaceAll`, `backwardSearch`, `concat`, `joinPath`, `consumePrefix`, `consumeMaybeEscapedValue`.
- **Dependencies:** `stringutils_details.h` for zero-copy piece handling.
- **Integration role:** Cross-cutting utility header used by many fcitx modules.
- **Risks:** Template `joinPath` assumes non-empty path pieces after normalization (`assert` in detail layer).
- **Study notes:** Contains modern `string_view` overloads plus deprecated compatibility exports.

## `stringutils_details.h`
- **Purpose:** Internal template machinery for efficient concat/joinPath argument normalization.
- **Important symbols/config:** `UniversalPiece`, `UniversalPieceHelper`, numeric-to-string conversions via fixed buffer, `toPathPair` slash trimming rules.
- **Dependencies:** C stdio (`snprintf`), type traits, string views.
- **Integration role:** Powers variadic `concat`/`joinPath` API ergonomics without many overloads.
- **Risks:** `toPathPair` uses `assert(size > 0)`; empty segments can trip debug builds.
- **Study notes:** Handles C arrays, pointers, `std::string`, numeric primitives uniformly.

## `testing.cpp`
- **Purpose:** Test harness utility to configure deterministic addon/data path environment.
- **Important symbols/config:** `setupTestingEnvironment*`, env mutations (`SKIP_FCITX_PATH`, `SKIP_FCITX_USER_PATH`, `FCITX_ADDON_DIRS`, `FCITX_DATA_DIRS`, invalid user homes), `StandardPathsPrivate::setGlobal`.
- **Dependencies:** `StandardPaths`, `environ`, `stringutils`, filesystem/ranges.
- **Integration role:** Makes integration tests load test artifacts instead of host-installed resources.
- **Risks:** Global singleton override can leak across tests if process reuses state; Windows branch skips env rewrites.
- **Study notes:** Explicitly injects built-in testing data dir `pkgdatadir/testing`.

## `testing.h`
- **Purpose:** Declares test environment setup helpers.
- **Important symbols/config:** string-based and filesystem-based overloads for setup.
- **Dependencies:** none beyond STL/filesystem and export macros.
- **Integration role:** Public utility for test targets needing fcitx runtime path setup.
- **Risks:** Contract relies on caller-provided directory structure matching fcitx data layout.
- **Study notes:** Header docs provide concrete CMake/layout usage pattern.

## `textformatflags.h`
- **Purpose:** Defines bit flags for text styling/behavior markers.
- **Important symbols/config:** `TextFormatFlag` (`Underline`, `HighLight`, `DontCommit`, `Bold`, `Strike`, `Italic`, `NoFlag`) and `TextFormatFlags`.
- **Dependencies:** `Flags` utility.
- **Integration role:** Shared enum for text rendering/input behavior metadata.
- **Risks:** Non-zero bit positions start at bit 3; compatibility depends on preserving values.
- **Study notes:** Pure declaration header, no runtime logic.

## `trackableobject.h`
- **Purpose:** Lightweight non-thread-safe lifetime tracking via weak token.
- **Important symbols/config:** `TrackableObject<T>`, `TrackableObjectReference<T>`, `watch()`, `isValid()/isNull()/get()/unwatch()`.
- **Dependencies:** `shared_ptr/weak_ptr`, CRTP-style inheritance.
- **Integration role:** Avoids dangling callbacks/references in object graphs without full shared ownership.
- **Risks:** Not thread-safe; `get()` returns raw pointer and still requires caller discipline.
- **Study notes:** Uses heap-held `shared_ptr<bool>` token to keep reference identity stable across moves.

## `tuplehelpers.h`
- **Purpose:** Template metaprogramming helpers for tuple concatenation and tuple-call dispatch.
- **Important symbols/config:** `CombineTuplesType`, `Sequence/MakeSequence`, `callWithTuple`.
- **Dependencies:** `<tuple>`.
- **Integration role:** Utility for generic code assembling parameter packs/tuples.
- **Risks:** Uses `int` for sequence indices (not `size_t`), potentially limiting very large tuple arity.
- **Study notes:** Pre-C++14 style index sequence reimplementation.

## `unixfd.cpp`
- **Purpose:** Implements RAII file descriptor wrapper with dup semantics.
- **Important symbols/config:** move ops, `set(fd,min)` via `F_DUPFD_CLOEXEC` (`_dup` on Windows), `own`, `give`, `reset`, `release`.
- **Dependencies:** POSIX `close/fcntl`, Windows `_dup`, errno retry on `EINTR`.
- **Integration role:** Core safety primitive for fd lifecycle across path/open APIs.
- **Risks:** `give()` overwrites without auto-close when `fd != -1`; intended ownership-transfer semantics require careful caller usage.
- **Study notes:** `set()` duplicates; `own()`/`give()` transfer raw ownership directly.

## `unixfd.h`
- **Purpose:** Declares `UnixFD` RAII wrapper and logging formatter.
- **Important symbols/config:** constructors (`dup`-based), `own`, `set`, `give`, `reset`, `release`.
- **Dependencies:** logging/macros/export headers.
- **Integration role:** Public low-level utility used across fcitx-utils for robust fd management.
- **Risks:** API exposes both duplicate (`set`) and transfer (`give`) paths; misuse can double-close/leak.
- **Study notes:** Move-only type by design (`FCITX_DECLARE_MOVE`).

## `update-keydata.py`
- **Purpose:** Codegen script that converts `keylist` into `keysymgen.h` and `keynametable.h`.
- **Important symbols/config:** license/header guard emitters, parsed tuples `(name,value,comment)`, sorted name/value tables, value-to-offset index.
- **Dependencies:** Python `fileinput`; expects `keylist` input file in working dir.
- **Integration role:** Maintains generated key symbol/value metadata used by key handling code.
- **Risks:** No robust input validation beyond tab-split length; output paths fixed; Python script mutates generated headers unconditionally.
- **Study notes:** Preserves original input order for enum, alphabetical order for name lookup table.

## `utf8.cpp`
- **Purpose:** Implements UTF-8/UCS4 helpers and invalid-byte replacement; Windows UTF16 conversion helpers.
- **Important symbols/config:** `UCS4IsValid`, `UCS4ToUTF8`, `replaceInvalidInplace`, `replaceInvalid`, `UTF16ToUTF8`, `UTF8ToUTF16`.
- **Dependencies:** `cutf8` C helpers, iterator utilities from `utf8.h`.
- **Integration role:** Core encoding utility for text pipelines and Windows boundary conversions.
- **Risks:** `UTF16ToUTF8` returns empty on malformed surrogate sequences; replacement keeps byte length but may not preserve semantics.
- **Study notes:** Invalid/incomplete sequence handling differs intentionally (`INVALID_CHAR` vs `NOT_ENOUGH_SPACE`).

## `utf8.h`
- **Purpose:** Public UTF-8 utility API with validation, iteration, conversion, and replacement tools.
- **Important symbols/config:** `length/lengthValidated/validate`, `getChar/getNextChar`, iterator types `UTF8CharIterator` and `UTF8StringViewIter`, `replaceInvalid*`, Windows conversion declarations.
- **Dependencies:** `cutf8`, generic iterator helpers, STL.
- **Integration role:** Shared text-processing foundation for UTF-8-aware components.
- **Risks:** Iterators throw on invalid UTF-8; callers must validate beforehand for exception-free iteration.
- **Study notes:** Provides both codepoint iteration and per-character byte-slice iteration.

## `uuid_p.h`
- **Purpose:** Internal UUID parse/generate helpers with optional libuuid and fallback strategy.
- **Important symbols/config:** `parseUUID`, `generateUUIDFallback`, `generateUUID`, compile switches `ENABLE_LIBUUID` / `TEST_DISABLE_LIBUUID`.
- **Dependencies:** `charutils`, `eventloopinterface::now`, `fs::safeRead`, `UnixFD`, `/proc/sys/kernel/random/uuid` (Linux fallback source).
- **Integration role:** Supplies UUID bytes for components needing identifiers without hard runtime dependency on libuuid.
- **Risks:** Fallback generator is explicitly non-spec-compliant and mostly monotonic/thread-local; unsuitable for strong uniqueness/security guarantees.
- **Study notes:** Parser enforces canonical 36-char dashed hex format before decoding 16 bytes.

