# Research: sources/gaming/wine/programs/winevdm/winevdm.manifest

Source group: `group-020458-bc621148179b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/winevdm/Makefile.in`
- **Purpose:** Build definition for `winevdm.exe`, Wine’s virtual DOS/16-bit launcher binary.
- **Important symbols/config:**
  - `MODULE = winevdm.exe`
  - `IMPORTS = user32 kernel` (Win32 API dependencies linked at build time)
  - `EXTRADLLFLAGS = -mwindows` (GUI subsystem style build, no console by default)
  - `SOURCES = winevdm.c winevdm.rc`
- **Dependencies:** Wine build system rules, Win32 import libs (`user32`, `kernel`), resource compiler path through `winevdm.rc`.
- **Integration role:** Minimal wiring layer that pulls C logic + resources/manifest into one executable.
- **Risks:** Build flags and imports are sparse; if runtime behavior expands (console/other DLL usage), this file must stay aligned or linking/runtime assumptions may drift.
- **Study notes:** Good entry point for understanding module boundaries; confirms all behavior is effectively in `winevdm.c` plus manifest resource.

### `sources/gaming/wine/programs/winevdm/winevdm.c`
- **Purpose:** Runtime entrypoint for WineVDM; tries to launch Win16 modules, and falls back to DOS execution via DOSBox (including `.pif` handling).
- **Important symbols/config:**
  - `DOSBOX "dosbox"` hardcodes executable name expected in `PATH`.
  - Packed PIF structs: `pifhead_t`, `recordhead_t`, `pif386rec_t` for legacy `.pif` parsing.
  - Key functions:
    - `start_dosbox(appname, args)`: generates temp DOSBox config/autoexec, mounts Wine drives, spawns DOSBox via `__wine_unix_spawnvp`.
    - `read_pif_file(...)`: validates/parses `.pif`, extracts program/title/params/startdir/mode flags.
    - `pif_cmd(...)`: resolves `.pif` target, optional console allocation for text mode, then dispatches to DOSBox.
    - `build_command_line(argv)`: builds Win16-style command line buffer with quoting/escaping logic.
    - `main(...)`: option parsing (`--app-name`), `LoadModule16` path, fallback logic for invalid program file (`instance == 11`).
- **Dependencies:**
  - Win32 APIs: file/path/process/console/message box.
  - Wine internals: Win16 thunking (`MapLS`, `RestoreThunkLock`, `ReleaseThunkLock`), `LoadModule16`, `LoadLibrary16`, Unix bridge helpers (`wine_get_unix_file_name`, `__wine_unix_spawnvp`).
  - Environment: `WINECONFIGDIR`, DOSBox availability.
- **Integration role:** Compatibility bridge between modern Wine process startup and legacy Win16/DOS app execution models; sits on failure path of normal Win16 module load and routes DOS workloads out to DOSBox.
- **Risks:**
  - **Security/sanitization:** `.pif` fields and paths influence process launch/mount behavior; malformed inputs rely on defensive checks that are partial.
  - **Robustness:** some `ReadFile`/size checks are minimal; truncated/odd PIF records may produce weak diagnostics or undefined data use.
  - **Operational dependency:** hard failure path when DOSBox missing (`MESSAGE` then `ExitProcess(ret)`).
  - **Behavior gaps:** explicit `FIXME` for close-on-exit, graphics modes, hotkeys; incomplete fidelity to original PIF semantics.
- **Study notes:** Core control flow to trace is `main -> LoadModule16 -> (instance 11) -> pif_cmd/start_dosbox`. Legacy interop hinges on Win16 lock/thunk calls and custom command-line encoding.

### `sources/gaming/wine/programs/winevdm/winevdm.manifest`
- **Purpose:** Embedded application manifest metadata for `Wine.Winevdm`.
- **Important symbols/config:**
  - `assemblyIdentity name="Wine.Winevdm" version="0.0.0.0"`
  - `dpiAware` explicitly set to `false`.
- **Dependencies:** Consumed by Windows/Wine loader behavior through RT_MANIFEST resource.
- **Integration role:** Declares process-level compatibility metadata; DPI awareness choice affects UI scaling behavior for any surfaced windows/dialogs.
- **Risks:** `dpiAware=false` may produce blurry scaling on HiDPI setups, but may be intentional for legacy app compatibility.
- **Study notes:** Small but important for runtime UX characteristics; linked via `.rc` file.

### `sources/gaming/wine/programs/winevdm/winevdm.rc`
- **Purpose:** Resource script embedding manifest into executable resources.
- **Important symbols/config:**
  - `1 RT_MANIFEST winevdm.manifest`
  - `/* @makedep: winevdm.manifest */` ensures build dependency tracking.
- **Dependencies:** Resource compiler, `windef.h`, `winuser.h`, and presence of `winevdm.manifest`.
- **Integration role:** Binds manifest into final PE so loader sees declared metadata at runtime.
- **Risks:** Low; mostly build-time coupling risk if manifest path/name changes without updating this script.
- **Study notes:** Confirms manifest is not external-only; it is embedded and versioned with binary.

