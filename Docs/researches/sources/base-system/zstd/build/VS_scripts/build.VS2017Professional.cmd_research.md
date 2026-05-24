# Research: sources/base-system/zstd/build/VS_scripts/build.VS2017Professional.cmd

Source group: `group-009534-ef279809811f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/build/VS_scripts/README.md`
- **Purpose:** Usage guide for Windows command-line builds of zstd via Visual Studio scripts (without opening IDE).
- **Important symbols/configuration:** Documents script entrypoints (`build.VS2013.cmd`, `build.VS2015.cmd`, `build.VS2017*.cmd`) and `build.generic.cmd` arguments: VS version, platform (`Win32`/`x64`), config (`Release`/`Debug`), toolset (`v120`/`v140`/etc.).
- **Dependencies:** Assumes Visual Studio/MSBuild tooling is installed; output paths under `bin\Release\{ARCH}\` (or Debug analog).
- **Integration role:** Human-facing contract for how to invoke the batch wrappers; maps version-specific scripts to generic script parameters.
- **Risks:** Documentation is selective (older wrappers like VS2010/VS2012 and newer preview/latest modes are not fully described here); can drift from script behavior.
- **Study notes:** Treat this as invocation reference, not authoritative logic; the real behavior is in `build.generic.cmd`.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.VS2010.cmd`
- **Purpose:** Convenience wrapper to build Release binaries for VS2010 in both `Win32` and `x64`.
- **Important symbols/configuration:** Calls `build.generic.cmd VS2010 Win32 Release v100` and `... x64 ...`.
- **Dependencies:** `build.generic.cmd`, VS2010-compatible toolset `v100`, MSBuild availability.
- **Integration role:** Version-specific entrypoint that standardizes two-arch release builds.
- **Risks:** Hardcoded to Release only; no error handling between first and second call beyond child script exit behavior.
- **Study notes:** Minimal wrapper; all meaningful behavior is delegated.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.VS2012.cmd`
- **Purpose:** Wrapper for dual-arch Release build targeting VS2012.
- **Important symbols/configuration:** Uses toolset `v110`; invokes `Win32` then `x64`.
- **Dependencies:** `build.generic.cmd`, VS2012/MSBuild support.
- **Integration role:** Keeps per-version CI/manual commands short and consistent.
- **Risks:** Same hardcoded configuration limitations as other wrappers.
- **Study notes:** Mirrors VS2010/VS2013 script pattern exactly.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.VS2013.cmd`
- **Purpose:** Wrapper for VS2013 dual-arch Release build.
- **Important symbols/configuration:** Calls generic builder with `VS2013`, `Release`, toolset `v120`.
- **Dependencies:** `build.generic.cmd`, VS2013 MSBuild path resolution in generic script.
- **Integration role:** One-command build path for msvcr120-era outputs.
- **Risks:** No parameterization; requires separate manual calls for Debug/custom toolsets.
- **Study notes:** Aligns with README examples.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.VS2015.cmd`
- **Purpose:** Wrapper for VS2015 dual-arch Release build.
- **Important symbols/configuration:** Uses `VS2015 ... Release v140`.
- **Dependencies:** `build.generic.cmd`, VS2015 MSBuild location/toolchain.
- **Integration role:** Standard release build entrypoint for msvcr140 target.
- **Risks:** Same wrapper rigidity; no explicit environment validation here.
- **Study notes:** Symmetric with other version wrappers.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.VS2017.cmd`
- **Purpose:** Wrapper for generic VS2017 edition dual-arch Release build.
- **Important symbols/configuration:** Passes `VS2017 ... v141`; generic script resolves installation via `vswhere` with `-products *`.
- **Dependencies:** `build.generic.cmd`, `vswhere.exe`, installed VS2017 with MSBuild component.
- **Integration role:** Default VS2017 entrypoint when edition does not matter.
- **Risks:** If multiple qualifying installs exist, selected MSBuild path depends on `vswhere` result iteration.
- **Study notes:** Edition-specific wrappers exist to reduce ambiguity.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.VS2017Community.cmd`
- **Purpose:** Wrapper forcing VS2017 Community edition.
- **Important symbols/configuration:** Uses version key `VS2017Community` and toolset `v141`.
- **Dependencies:** `build.generic.cmd`, `vswhere` product filter `Community`.
- **Integration role:** Deterministic selection when multiple VS editions are installed.
- **Risks:** Fails if Community edition absent even if other editions are available.
- **Study notes:** Same build shape as other wrappers; only edition key differs.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.VS2017Enterprise.cmd`
- **Purpose:** Wrapper forcing VS2017 Enterprise edition.
- **Important symbols/configuration:** Uses `VS2017Enterprise ... v141`.
- **Dependencies:** `build.generic.cmd`, `vswhere` product filter `Enterprise`.
- **Integration role:** Enterprise-specific build entrypoint for controlled environments.
- **Risks:** Hard dependency on Enterprise install.
- **Study notes:** Useful where build reproducibility requires fixed SKU.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.VS2017Professional.cmd`
- **Purpose:** Wrapper forcing VS2017 Professional edition.
- **Important symbols/configuration:** Uses `VS2017Professional ... v141`.
- **Dependencies:** `build.generic.cmd`, `vswhere` product filter `Professional`.
- **Integration role:** Professional-specific deterministic build path.
- **Risks:** Same SKU-availability failure mode as other edition-specific wrappers.
- **Study notes:** Completes the VS2017 SKU matrix.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.VSPreview.cmd`
- **Purpose:** Wrapper for prerelease Visual Studio builds (preview channel).
- **Important symbols/configuration:** Calls `build.generic.cmd preview ... Release v143` for `Win32` and `x64`.
- **Dependencies:** `build.generic.cmd`, `vswhere -prerelease`, preview VS with MSBuild component.
- **Integration role:** Early validation path against upcoming toolchain versions.
- **Risks:** Preview toolchains may be unstable; fixed `v143` may mismatch future preview defaults.
- **Study notes:** Indicates project intent to track newer VS generations via generic script switches.

### FILE: `sources/base-system/zstd/build/VS_scripts/build.generic.cmd`
- **Purpose:** Central build orchestrator: resolves MSBuild executable, constructs solution/build parameters, runs clean+build, and sets output directory.
- **Important symbols/configuration:**  
- `msbuild_version` (`%1`) controls resolution mode (`VS2013`, `VS2015`, `VS2017*`, `VS2019`, `VS2022`, `latest`, `preview`).  
- `msbuild_platform` (`%2`, default `x64`) and `msbuild_configuration` (`%3`, default `Release`).  
- Optional `msbuild_toolset` (`%4`) appends `/p:PlatformToolset=...`.  
- Fixed solution target: `..\VS2010\zstd.sln`.  
- Output override: `/p:OutDir=.../bin/<Configuration>/<Platform>/`.  
- **Dependencies:** Windows batch runtime, MSBuild, `vswhere.exe` for newer VS discovery, zstd solution file layout.
- **Integration role:** Single source of truth for all wrapper scripts; abstracts VS version differences and unifies output pathing.
- **Risks:**  
- Uses `%~p0` (path without drive), which can be fragile if script drive differs from current drive.  
- No explicit check that `vswhere.exe` or resolved `MSBuild.exe` exists before invocation.  
- `FOR /F` assignment can overwrite with last matched MSBuild path if multiple results are returned.  
- Hardcoded project path (`VS2010\zstd.sln`) assumes stable repository structure.
- **Study notes:** This is the key file to modify for new Visual Studio versions/toolset policy; wrappers are thin aliases around it.

