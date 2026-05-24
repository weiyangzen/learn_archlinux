# Research: sources/gaming/gamescope/src/Utils/DirHelpers.cpp

Source group: `group-017873-fa7bbcbb92ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/gamescope/src/Utils/Algorithm.h`
- **Purpose:** Small constexpr helpers for pointer-range access (`Begin`/`End`) and linear membership/search utilities (`Find*`, `Contains*`).
- **Important symbols/config:** `FindSimple` is the active search path; `FindByFour` exists but is not used by default; `Contains` routes to `ContainsNoShortcut` (full scan, no early return).
- **Dependencies:** `<span>`, `<vector>`, iterator arithmetic (`pEnd - pFirst`, `pFirst[i]`) implies random-access iterators/pointers.
- **Integration role:** Shared low-level utility for hot-path checks (e.g., FD exclusion checks in process code).
- **Risks:**  
  - `Find(std::span<...>)` / `Find(vector<...>)` templates declare `TIter` that cannot be deduced from arguments; likely unusable unless explicitly specified.  
  - `ContainsNoShortcut` intentionally does extra work after match; good for branch behavior, worse for average latency.  
  - `FindByFour` is effectively dead unless called directly.
- **Study notes:** Check call sites for attempted `Find(span,obj)` usage; confirm whether non-short-circuit scan was a benchmarking decision.

### `sources/gaming/gamescope/src/Utils/Defer.h`
- **Purpose:** Scope-exit execution helper (`defer(code)` macro) via RAII.
- **Important symbols/config:** `DeferHelper<Func>` executes stored callable in destructor; macro uniqueness via `__COUNTER__`.
- **Dependencies:** `<utility>`, lambda capture by reference (`[&]`).
- **Integration role:** Used for cleanup in C-style APIs (`closedir`, `fclose`, `cap_free`) to reduce leak/error paths.
- **Risks:** `DeferHelper` is copyable by default; accidental copies could trigger duplicate cleanup calls.
- **Study notes:** Consider making helper move-only to harden semantics.

### `sources/gaming/gamescope/src/Utils/Dict.h`
- **Purpose:** Heterogeneous string-key unordered map aliases with transparent hashing/equality.
- **Important symbols/config:** `StringHash` overloads for `const char*`, `string_view`, `string`; `Dict<T>`, `MultiDict<T>`.
- **Dependencies:** `std::unordered_map`, `std::equal_to<>` (transparent comparator), `std::hash`.
- **Integration role:** Common keyed container utility with efficient lookup using non-owning key forms.
- **Risks:** `const char*` hash assumes null-terminated strings; invalid/unbounded pointers would be unsafe.
- **Study notes:** Verify compiler/libstdc++ mode supports intended heterogeneous lookup behavior in all targets.

### `sources/gaming/gamescope/src/Utils/DirHelpers.cpp`
- **Purpose:** Resolve key filesystem directories (`HOME`, local user dir, config dir, `/usr`).
- **Important symbols/config:**  
  - `GetHomeDir()` caches first resolved home path.  
  - `GetConfigDir()` honors `XDG_CONFIG_HOME`, else `~/.config`.
- **Dependencies:** POSIX/user APIs (`getenv`, `getpwuid`, `getuid`), `<pwd.h>`, `<unistd.h>`.
- **Integration role:** Central path source for config/runtime file locations.
- **Risks:** `getpwuid(getuid())` result is not null-checked before dereference; could crash in edge environments.
- **Study notes:** Caching means env var changes after first call are ignored by design.

### `sources/gaming/gamescope/src/Utils/DirHelpers.h`
- **Purpose:** Public declarations for directory helper functions.
- **Important symbols/config:** Returns mix of `std::string_view` (cached storage-backed) and owned `std::string`.
- **Dependencies:** `<string>`.
- **Integration role:** Thin interface consumed across modules needing standard path roots.
- **Risks:** ABI/usage requires callers not persist assumptions beyond static lifetime semantics.
- **Study notes:** Header omits `<string_view>` include; may rely on transitive includes elsewhere.

### `sources/gaming/gamescope/src/Utils/NonCopyable.h`
- **Purpose:** Base class to disable copying.
- **Important symbols/config:** Deleted copy ctor and copy assignment.
- **Dependencies:** None beyond core language.
- **Integration role:** Mix-in for ownership-sensitive types.
- **Risks:** Copy assignment signature is `void operator=(...) = delete;` (works, but unconventional).
- **Study notes:** No move suppression; derived classes may still be movable unless explicitly restricted.

### `sources/gaming/gamescope/src/Utils/Process.cpp`
- **Purpose:** Process-management utilities: reaper/death-signal setup, child tracking, spawn/fork, FD hygiene, limits/scheduler/nice adjustments.
- **Important symbols/config:**  
  - Platform gates: Linux/FreeBSD/DragonFly sections (`prctl`, `procctl`, optional libcap).  
  - Global state: `g_oOriginalFDLimit`, `g_oOldNice/g_oNewNice`, `g_oOldSchedulerInfo`.  
  - Spawn paths: direct fork/exec and optional double-fork with PID pipe.  
  - `CloseAllFds` uses `/proc/self/fd` scan plus exclusion list.
- **Dependencies:** Heavy POSIX stack (`fork`, `execvp`, `waitpid`, `kill`, `setrlimit`, `nice`, `pthread_setschedparam`, `/proc` parsing), internal logging/convar/algorithm/defer utilities.
- **Integration role:** Core runtime/process-control layer used by launcher/watchdog behavior and child lifecycle management.
- **Risks:**  
  - `SetDeathSignal(int nSignal)` ignores parameter, always uses `SIGTERM`.  
  - `SetNice(int nNice)` ignores parameter, always uses `nice(-20)`.  
  - `RestoreNice()` checks `g_oNewNice != -1` instead of checking the fresh `nNewNice` result (likely typo/logic bug).  
  - `SetRealtime()` has no non-Linux return path in this TU (potential compile/runtime portability issue).  
  - `CloseAllFds()` can close the directory FD it is iterating unless excluded.  
  - `SpawnProcess` child exits with `_exit(0)` even on `execvp` failure, reducing failure visibility.  
  - `/proc/<pid>/stat` parse uses `%d` for `pid_t` parent field; type mismatch risk on non-int `pid_t`.
- **Study notes:** High-value area for platform-hardening tests and failure-path validation (fork/exec errors, capability absence, FD-scan behavior).

### `sources/gaming/gamescope/src/Utils/Process.h`
- **Purpose:** Public API for process utilities implemented in `Process.cpp`.
- **Important symbols/config:** Spawn controls (`bDoubleFork`, watchdog respawn), signal/scheduler/nice/FD management, wait helpers.
- **Dependencies:** `<optional>`, `<functional>`, `<span>`, `<sys/types.h>`.
- **Integration role:** Interface boundary for process control throughout gamescope.
- **Risks:** API exposes stateful operations (`RaiseFdLimit`/restore, nice/scheduler restore) without explicit ownership model.
- **Study notes:** Compare declared semantics with implementation quirks (ignored parameters, platform conditionals).

### `sources/gaming/gamescope/src/Utils/TempFiles.cpp`
- **Purpose:** Create temporary files under `XDG_RUNTIME_DIR`, optionally deferring unlink to process teardown.
- **Important symbols/config:**  
  - `MakeTempFile` overloads return FD or `FILE*`.  
  - Uses `mkostemp(..., O_CLOEXEC)`.  
  - Deferred unlink implemented via global `CDeferUnlinks` holding RAII unlink objects.
- **Dependencies:** C/POSIX file APIs (`mkostemp`, `fdopen`, `unlink`, `close`, `getenv`), `<list>`, `<string>`.
- **Integration role:** Shared temp artifact creation for subsystems needing named temp paths and optional lifecycle control.
- **Risks:**  
  - If deferred-unlink list grows large, memory usage grows until exit.  
  - Global destruction-time unlink ordering may be fragile during shutdown edge cases.  
  - Returns `-1` when `XDG_RUNTIME_DIR` missing; callers must handle.
- **Study notes:** Clarify expected caller behavior for `bDeferUnlink=true` vs immediate unlink semantics.

### `sources/gaming/gamescope/src/Utils/TempFiles.h`
- **Purpose:** Declares temp-file helpers and common filename templates.
- **Important symbols/config:** `k_szGamescopeTemp*Template` constants and two `MakeTempFile` overloads.
- **Dependencies:** `<climits>`, `<cstdio>`.
- **Integration role:** Centralized naming conventions for temp artifacts (generic, shm, mangoapp, limiter).
- **Risks:** Template strings rely on `mkostemp`-style `XXXXXXXX` contract; misuse would fail file creation.
- **Study notes:** Track which template is used by which subsystem for cleanup/security review.

### `sources/gaming/gamescope/src/Utils/Version.cpp`
- **Purpose:** Emits version banner to console log.
- **Important symbols/config:** `PrintVersion()` logs `Process::GetProcessName()` + `k_szGamescopeVersion`.
- **Dependencies:** `Process.h`, generated/defined `GamescopeVersion.h`, logging via `convar.h` (`console_log`).
- **Integration role:** CLI/startup observability and diagnostic identity.
- **Risks:** Depends on external `__progname` plumbing from process layer.
- **Study notes:** Version source of truth is `GamescopeVersion.h`; confirm build pipeline generation.

### `sources/gaming/gamescope/src/Utils/Version.h`
- **Purpose:** Declaration for version-printing utility.
- **Important symbols/config:** `void PrintVersion();`
- **Dependencies:** None.
- **Integration role:** Minimal public interface for startup/version command paths.
- **Risks:** None notable in header alone.
- **Study notes:** Keep paired with `Version.cpp`/`GamescopeVersion.h` contract.

