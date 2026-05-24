# Research: sources/desktop/qtbase/coin/instructions/qmake/get_qmake_location_target.yaml

Source group: `group-013370-2fcf136d86ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/coin/instructions/qmake/call_make.yaml`

**Purpose**
- Dispatches the build tool for qmake-based builds in CI depending on host/compiler platform.

**Important symbols / configuration**
- `MAKEFLAGS` is explicitly cleared before `jom` to avoid inherited flag conflicts.
- Commands:
  - Windows + non-MinGW: `{{.Env.ENV_PREFIX}} {{.Env.CI_JOM_PATH}}\jom.exe`
  - Non-Windows target: `{{.Env.CALL_MAKE_ENV_PREFIX}} make -j {{.NumCPU}}`
  - Windows + MinGW: `{{.Env.CALL_MAKE_ENV_PREFIX}} mingw32-make -j {{.NumCPU}}`
- Time controls: `maxTimeInSeconds: 6000`, `maxTimeBetweenOutput: 1200`.
- Conditional routing uses `host.os`, `host.compiler`, and for one branch `target.os`.

**Dependencies**
- CI instruction engine supporting `Group`, `EnvironmentVariable`, `ExecuteCommand`, and conditional `enable_if`.
- Environment vars: `ENV_PREFIX`, `CI_JOM_PATH`, `CALL_MAKE_ENV_PREFIX`, plus `NumCPU`.
- Tool availability: `jom.exe`, `make`, `mingw32-make`.

**Integration role**
- Core execution step in qmake pipeline; ensures correct parallel-capable make frontend per toolchain/OS combination.

**Risks**
- Condition mismatch risk: comment says “host os is not Windows” but condition checks `target.os != Windows`, which may diverge in cross-build setups.
- Missing env/tool paths will hard-fail build.
- Clearing `MAKEFLAGS` may mask intended upstream tuning.

**Study notes**
- Verify whether `target.os` usage is intentional or a latent bug relative to comment intent.
- Check where `CALL_MAKE_ENV_PREFIX` injects wrappers (ccache/distcc/sanitizers).

---

### FILE: `sources/desktop/qtbase/coin/instructions/qmake/ensure_pro_file.cmake`

**Purpose**
- Guarantees a `.pro` file exists for qmake flows; creates a minimal placeholder when absent.

**Important symbols / configuration**
- Input contract: `-DPRO_FILE=/path/to/project.pro -P ensure_pro_file.cmake`.
- Logic:
  - If `PRO_FILE` missing, create parent directory if needed.
  - Write minimal content:
    - `TEMPLATE = aux`

**Dependencies**
- CMake script mode primitives: `if`, `get_filename_component`, `file(MAKE_DIRECTORY)`, `file(WRITE)`.

**Integration role**
- Defensive pre-step so downstream qmake commands don’t fail on missing project metadata in synthetic/minimal test contexts.

**Risks**
- Overwrites only when file is absent (safe), but generated stub may be semantically insufficient for builds expecting real targets.
- No explicit validation that `PRO_FILE` variable is provided/non-empty.

**Study notes**
- `TEMPLATE = aux` implies a non-building auxiliary project; useful as a structural placeholder only.

---

### FILE: `sources/desktop/qtbase/coin/instructions/qmake/get_qmake_location_host.yaml`

**Purpose**
- Sets `COIN_QMAKE_LOCATION` to the host-side qmake binary path.

**Important symbols / configuration**
- Windows: `{{.InstallDir}}\\bin\\qmake`
- Non-Windows: `{{.InstallDir}}/bin/qmake`
- Uses `enable_if`/`disable_if` on `host.os == Windows`.

**Dependencies**
- CI templating context must provide `InstallDir`.
- Consumer steps must read `COIN_QMAKE_LOCATION`.

**Integration role**
- Normalizes qmake lookup across OS path conventions for host tool invocation.

**Risks**
- Windows entry lacks `.exe`; relies on command resolution behavior.
- Incorrect `InstallDir` propagates failure to later qmake calls.

**Study notes**
- Compare with target-location variant to ensure host/target qmake isn’t confused in cross-compilation jobs.

---

### FILE: `sources/desktop/qtbase/coin/instructions/qmake/get_qmake_location_target.yaml`

**Purpose**
- Sets `COIN_QMAKE_LOCATION` for target-side qmake (including QEMU-special handling).

**Important symbols / configuration**
- Windows: `{{.InstallDir}}\\target\\bin\\qmake.bat`
- Non-Windows default: `{{.InstallDir}}/target/bin/qmake`
- Non-Windows + `target.osVersion == QEMU`: `{{.InstallDir}}/target/bin/host-qmake`
- Uses nested `Group` with host OS disable and target OS-version branching.

**Dependencies**
- CI context: `InstallDir`, `host.os`, `target.osVersion`.
- Presence of `qmake`, `qmake.bat`, or `host-qmake` in expected target paths.

**Integration role**
- Selects the executable appropriate for target-build context, especially emulator/QEMU flows where host-side qmake wrapper may be required.

**Risks**
- Path naming assumptions (`host-qmake`) may not hold across all packaging layouts.
- Ambiguity in `target.osVersion == QEMU` semantics could misroute in edge targets.

**Study notes**
- QEMU override is the key differentiator from host locator; validate where downstream instructions expect target vs host qmake semantics.

