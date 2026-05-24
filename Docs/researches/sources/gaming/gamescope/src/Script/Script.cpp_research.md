# Research: sources/gaming/gamescope/src/Script/Script.cpp

Source group: `group-017872-5b069b15148f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/src/Script/Script.cpp`

- **Purpose**
  - Implements the Lua scripting runtime manager (`CScriptManager`) and script-facing `gamescope` API table wiring.
  - Loads scripts from configured directories, executes files/text, registers hooks, and resolves display config matches.

- **Important symbols / configuration**
  - `cv_script_use_local_scripts`: toggles local `../scripts` over system paths.
  - `cv_script_use_user_scripts`: toggles user scripts in `$XDG_CONFIG_DIR/gamescope/scripts`.
  - `GAMESCOPE_SCRIPT_PATH` env var: colon-separated override search paths.
  - `PanicFunction`, `ExceptionFunction`, `LuaErrorHandler`: Lua error/panic plumbing.
  - `CScriptManager::RunDefaultScripts`, `RunFolder`, `RunFile`, `RunScriptText`.
  - `gamescope` Lua table exports:
    - `gamescope.hook(name, fn)` for callback registration
    - enums `gamescope.eotf`, `gamescope.log_priority`
    - `gamescope.log(priority, text)`
    - `gamescope.convars`, `gamescope.config.known_displays`.

- **Dependencies**
  - `sol2` (`sol::state`, `sol::function`, tables, protected handler).
  - `ConVar` system (`convar.h`), logging (`log.hpp`), path/config helpers (`Utils/DirHelpers.h`), C++ filesystem.

- **Integration role**
  - Bridges C++ runtime and Lua scripts for extensibility.
  - Determines script load order (sorted filenames/directories, recursive traversal).
  - Tracks script ownership (`m_nCurrentScriptId`) so hooks can be invalidated per script.

- **Risks / edge cases**
  - `RunFolder` uses `is_regular_file(iter.status())`; symlinked scripts are excluded (explicit TODO comment).
  - `State().script` / `script_file` are called directly; failures rely on global/default error handler behavior.
  - Thread safety depends on external use of `CScriptScopedLock`; methods here don’t self-lock.
  - `LookupDisplay` typo variable `nMaxPrority` (spelling only), plus priority logic trusts script-returned integer.
  - Recursive folder traversal has no cycle defense beyond non-followed symlink behavior.

- **Study notes**
  - Script precedence: local/env/system dirs first, then user scripts (if enabled).
  - Hook invalidation strategy is key for hot-reload/unload behavior (`InvalidateHooksForScript` with `erase_if`).
  - `LookupDisplay` implements highest-priority match selection via per-display Lua `matches()`.

## `sources/gaming/gamescope/src/Script/Script.h`

- **Purpose**
  - Declares scripting API surface and synchronization primitives when `HAVE_SCRIPTING` is enabled.
  - Defines the C++ <-> Lua structure (`GamescopeScript_t`) and manager/lock utilities.

- **Important symbols / configuration**
  - Compile-time gate: `#if HAVE_SCRIPTING`.
  - `GamescopeScript_t`:
    - cached Lua tables: `Base`, `Convars.Base`, `Config.Base`, `Config.KnownDisplays`.
    - `Config_t::LookupDisplay(...)` declaration.
  - `CScriptManager`:
    - `CallHook(name, args...)` template for dispatch.
    - script loading/execution and hook invalidation methods.
    - `State()`, `Gamescope()`, `Mutex()`.
  - `CScriptScopedLock`:
    - RAII lock (`std::scoped_lock<std::mutex>`) around a manager.
    - default constructor binds global script scope singleton.
  - Helpers:
    - `TableToVec<T>` maps Lua keys `x/y/z/w` into fixed-size vector-like `T`.
    - `TableToVector<T>` extracts Lua sequence-like values into `std::vector<T>`.

- **Dependencies**
  - `sol2` for Lua bindings.
  - `MultiDict` from `Utils/Dict.h` for multi-hook storage.
  - STL threading/mutex and containers.

- **Integration role**
  - Central contract for all scripting-aware subsystems: locking discipline, hook call path, and Lua table conversion helpers.

- **Risks / edge cases**
  - `CallHook` mutates `m_nCurrentScriptId` per callback but has no internal lock; concurrent hook mutation/calls could race if caller doesn’t lock.
  - `TableToVec<T>` assumes `T::length()` and index operator exist; template misuse can fail at compile time with unclear diagnostics.
  - `TableToVector<T>` iteration order follows Lua table iteration semantics (not guaranteed sorted).

- **Study notes**
  - Global singleton access is intentionally mediated via `CScriptScopedLock`, suggesting expected serialized script interactions.
  - Helper templates are lightweight but shape assumptions (`x/y/z/w`, numeric conversion) should be validated at call sites.

