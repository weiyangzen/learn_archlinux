# Research: sources/gaming/proton/compatibilitytool.vdf.template

Source group: `group-017914-e4b32814c8e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/.git`
- **Purpose:** Declares this directory as a Git working tree that uses gitdir indirection.
- **Important symbols/config:** `gitdir: ../../../.git/modules/sources/gaming/proton`.
- **Dependencies:** Superproject Git metadata at `.git/modules/...`.
- **Integration role:** Enables Proton to be tracked as a submodule inside a larger repo.
- **Risks:** Relative `gitdir` can break if directory layout changes.
- **Study notes:** Verify with `git submodule status` in the superproject when troubleshooting.

## FILE: `sources/gaming/proton/.gitattributes`
- **Purpose:** Adjusts GitHub Linguist behavior.
- **Important symbols/config:** `*.sc` and `*.SC` marked `linguist-detectable=false`.
- **Dependencies:** GitHub Linguist tooling.
- **Integration role:** Prevents `.sc` files from affecting language stats/detection.
- **Risks:** Relevant source may be hidden from repo language insights.
- **Study notes:** Check if `.sc` contains build/runtime logic that still needs manual review.

## FILE: `sources/gaming/proton/.gitignore`
- **Purpose:** Ignores local/generated build artifacts.
- **Important symbols/config:** `/dist`, `/dist-*`, `/obj-*`, `/syn-*`, `/build`, Vagrant dirs.
- **Dependencies:** Proton build outputs and local dev environments.
- **Integration role:** Keeps generated artifacts out of version control.
- **Risks:** Broad patterns can hide unintended files during debugging.
- **Study notes:** Compare ignored paths with `Makefile` output dirs (`build/`, `dist/`, `obj-*`).

## FILE: `sources/gaming/proton/.gitmodules`
- **Purpose:** Declares Proton’s submodule dependency graph.
- **Important symbols/config:** Core submodules include `wine`, `dxvk`, `vkd3d-proton`, `gstreamer`, `ffmpeg`, `OpenXR-SDK`, `FEX`, `piper`, `kaldi`, `vosk-api`, etc.
- **Dependencies:** External upstream repos (GitHub/GitLab) and local relative submodule (`wine` via `../wine`).
- **Integration role:** Pins major build/runtime components consumed by `Makefile.in`.
- **Risks:** Mixed hosting and branch overrides (`piper`/`kaldi`) increase update/reproducibility complexity.
- **Study notes:** Correlate each submodule with its corresponding build rules in `Makefile.in`.

## FILE: `sources/gaming/proton/FEX_Config.json`
- **Purpose:** Default FEX emulator runtime configuration.
- **Important symbols/config:** `TSOEnabled=1`, `X87ReducedPrecision=1`, `Multiblock=1`, profiling and barrier toggles.
- **Dependencies:** FEX integration path in `Makefile.in` and runtime handling in `proton` script.
- **Integration role:** Installed as `share/fex-emu/Config.json` for ARM64/FEX scenarios.
- **Risks:** Aggressive perf/consistency toggles can cause app-specific behavior regressions.
- **Study notes:** Compare with per-app overrides generated in `Session.generate_fex_app_config()`.

## FILE: `sources/gaming/proton/LICENSE`
- **Purpose:** Top-level license routing notice.
- **Important symbols/config:** Points readers to `LICENSE.proton` and per-directory licenses.
- **Dependencies:** Presence of license files in each component/submodule.
- **Integration role:** Explains mixed-license distribution model.
- **Risks:** Easy to miss obligations if downstream packs only top-level text.
- **Study notes:** Treat as index; legal detail lives in `LICENSE.proton` and `dist.LICENSE`.

## FILE: `sources/gaming/proton/LICENSE.proton`
- **Purpose:** License for Proton’s top-level project code.
- **Important symbols/config:** 3-clause BSD-style terms and warranty disclaimer.
- **Dependencies:** Applies to project-owned code, not all bundled subcomponents.
- **Integration role:** Baseline redistribution terms for Proton-specific sources.
- **Risks:** Can be misread as covering all bundled third-party code.
- **Study notes:** Cross-check with `dist.LICENSE` for shipped aggregate obligations.

## FILE: `sources/gaming/proton/Makefile`
- **Purpose:** Developer-facing entrypoint for configure/build/install/deploy/redist workflows.
- **Important symbols/config:** `build_name` sanitization, `BUILD_DIR`, `DEPLOY_DIR`, `protonsdk_version`, `UNSTRIPPED_BUILD`, module-target mapping (`MODULE_PEFILE`/`MODULE_SOFILE`).
- **Dependencies:** Git metadata (`symbolic-ref`, `describe`), `configure.sh`, generated build dir Makefile, Steam path `~/.steam/root`.
- **Integration role:** Thin orchestration layer; delegates heavy build logic to generated build tree (`Makefile.in` output).
- **Risks:** Branch-name-derived defaults can fail in detached HEAD; path assumptions around Steam install; module copy paths are fragile to layout changes.
- **Study notes:** Use `make help` target behavior as canonical quick-start UX and debug target map.

## FILE: `sources/gaming/proton/Makefile.in`
- **Purpose:** Main build graph for Proton (containerized + in-container phases).
- **Important symbols/config:** `TARGET_ARCH`, `STEAMRT_IMAGE`, per-arch `SOURCE_DATE_EPOCH`, toolchain switching (GCC/Clang), strip/unstripped controls, massive component rules (`rules-*` includes).
- **Dependencies:** Submodules/tools (meson/cmake/autoconf/cargo/fontforge/afdko/wget/unzip), SteamRT container runtime, host Docker/Podman.
- **Integration role:** Builds and assembles distribution artifacts: Wine, DXVK, vkd3d-proton, media stack, fonts, Mono/Gecko/Xalia, manifests, default prefixes, deploy/redist outputs.
- **Risks:** Very large cross-arch DAG with conditional branches (ARM64/FEX/EAC/BattlEye); concurrency hazards (explicit Kaldi serialization); external downloads affect reproducibility/availability.
- **Study notes:** Start from `all-dist`, then trace critical aggregations: `default_pfx`, manifest generation, license/patent copying, deploy/redist.

## FILE: `sources/gaming/proton/README.md`
- **Purpose:** User/dev documentation for obtaining, building, installing, debugging Proton.
- **Important symbols/config:** Build modes (`make install`, `redist`, `deploy`), `configure.sh` options, runtime config variable table.
- **Dependencies:** Steam client layout, container engine setup, branch/submodule workflow.
- **Integration role:** Operational guide bridging source tree and runtime usage.
- **Risks:** Docs can drift from build scripts (for example image naming/version examples).
- **Study notes:** Use as intent/spec reference; verify behavior against `configure.sh`, `Makefile`, and `proton` script for authoritative current behavior.

## FILE: `sources/gaming/proton/compatibilitytool.vdf.template`
- **Purpose:** Template for Steam compatibility tool registration manifest.
- **Important symbols/config:** Placeholders `##INTERNAL_TOOL_NAME##` and `##BUILD_NAME##`, `install_path "."`, `from_oslist windows`, `to_oslist linux`.
- **Dependencies:** `Makefile.in` substitution step creating `dist/compatibilitytool.vdf`.
- **Integration role:** Makes built Proton discoverable/selectable by Steam.
- **Risks:** Incorrect substitutions break tool registration visibility.
- **Study notes:** Ensure `BUILD_NAME` and `INTERNAL_TOOL_NAME` logic in `configure.sh` aligns with Steam UI expectations.

## FILE: `sources/gaming/proton/configure.sh`
- **Purpose:** Generates an out-of-tree Makefile with resolved build config and container engine.
- **Important symbols/config:** Argument parser (`--build-name`, `--target-arch`, `--container-engine`, `--enable-ccache`, `--relabel-volumes`, `--proton-sdk-image`), `check_container_engine`, `escape_for_make`.
- **Dependencies:** `make`, Docker/Podman, selected SteamRT image, host UID mapping behavior.
- **Integration role:** Front door into `Makefile.in`; writes concrete variables then `include $(SRCDIR)/Makefile.in`.
- **Risks:** Engine detection/permission checks can fail on SELinux/rootless mismatch; escaping is explicitly not hardened for untrusted input.
- **Study notes:** Critical for reproducible local setup; inspect generated `Makefile` when build behavior differs across machines.

## FILE: `sources/gaming/proton/default_pfx.py`
- **Purpose:** Creates/sanitizes distributable default Wine prefix contents.
- **Important symbols/config:** Builtin-DLL detection (`Wine placeholder DLL`/`Wine builtin DLL` tags), symlink rewrite logic, registry filtering keys, drive-link colon cleanup, `make_default_pfx(..., arm64)`.
- **Dependencies:** Wine binaries (`wineboot`, `wineserver`), dist library layout, filesystem semantics/symlinks.
- **Integration role:** Called from `Makefile.in` `default_pfx` target to prebuild prefix shipped in Proton.
- **Risks:** Binary-header heuristics and registry filtering are format-sensitive; failures can yield broken defaults or leaked build-machine paths.
- **Study notes:** Compare with runtime prefix update logic in `proton` for lifecycle consistency.

## FILE: `sources/gaming/proton/dist.LICENSE`
- **Purpose:** Distribution-time aggregate legal notice covering bundled components.
- **Important symbols/config:** Enumerates licenses/attributions for Wine, DXVK, vkd3d-proton, media/font stacks, Rust deps, OpenVR, AV1 patent note, etc.
- **Dependencies:** Actual shipped third-party content and versions.
- **Integration role:** Copied into dist output as primary legal artifact for redistribution.
- **Risks:** Staleness if dependency set changes without updating this file.
- **Study notes:** Validate against current submodule list and produced artifacts during release/legal review.

## FILE: `sources/gaming/proton/filelock.py`
- **Purpose:** Vendored cross-platform file-lock utility used by Proton runtime scripts.
- **Important symbols/config:** `BaseFileLock`, `UnixFileLock` (`fcntl.flock`), `WindowsFileLock` (`msvcrt.locking`), `SoftFileLock`, timeout/reentrant counter semantics.
- **Dependencies:** Platform modules (`fcntl`/`msvcrt`), filesystem lock behavior.
- **Integration role:** Provides inter-process serialization (`dist.lock`, `pfx.lock`) in `proton` script.
- **Risks:** Soft-lock fallback is weaker; lockfile semantics differ by platform; stale lock expectations can confuse debugging.
- **Study notes:** Key for race-condition analysis around prefix creation/upgrade and dist fixups.

## FILE: `sources/gaming/proton/proton`
- **Purpose:** Main runtime launcher/orchestrator for Proton sessions and prefix lifecycle.
- **Important symbols/config:** `CURRENT_PREFIX_VERSION`, classes `Proton`, `CompatData`, `Session`; environment parsing (`STEAM_COMPAT_CONFIG`, many `PROTON_*` knobs), DLL override synthesis, prefix upgrade/migration, logging, FEX config generation.
- **Dependencies:** Wine binaries/files from dist tree, Steam environment variables, `filelock.py`, Linux proc/sys interfaces, optional NVIDIA libs, OpenVR config.
- **Integration role:** Runtime control plane that maps Steam launch context into Wine/DXVK/vkd3d behavior and maintains per-game compat data.
- **Risks:** Large amount of app-specific conditionals and mutable env behavior; prefix mutation is complex and concurrency-sensitive; typo-level config issues can silently alter compatibility behavior.
- **Study notes:** For behavior debugging, trace in order: `init_wine()` -> `init_session()` -> `setup_prefix()` -> `run()`, and inspect generated `config_info`, `tracked_files`, and log headers.

