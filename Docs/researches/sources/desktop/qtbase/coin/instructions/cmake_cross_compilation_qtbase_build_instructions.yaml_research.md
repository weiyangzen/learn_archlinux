# Research: sources/desktop/qtbase/coin/instructions/cmake_cross_compilation_qtbase_build_instructions.yaml

Source group: `group-013368-a731580d5a59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/coin/instructions/README.md`
- **Purpose & role:** Human reference for Coin instruction-template evolution (build/test v1→v3) and environment-variable contract used by Qt CI pipelines.
- **Key symbols/config:** Defines host/target arg families (`CONFIGURE_ARGS`, `CMAKE_ARGS`, `NON_QTBASE_*`, `<MODULE>_*`, `COMMON_*`, `COIN_CMAKE_ARGS`, `CONFIGURE_EXECUTABLE`, `CONFIGURE_ENV_PREFIX`, `INSTALL_DIR_SUFFIX`), plus `unixPathSeparators` rationale.
- **Dependencies/risks/study notes:** Assumes `prepare_building_env.yaml` populates common args; mismatch between documented variable behavior and template usage is a primary drift risk. Use as authoritative glossary when tracing arg composition.

## `sources/desktop/qtbase/coin/instructions/build_android_javadocs.yaml`
- **Purpose & role:** Builds Android-specific docs outputs (`docs_android`, `android_source_jars`) from an existing build tree.
- **Key symbols/config:** Uses `TARGET_ENV_PREFIX`, runs `cmake --build . --target ...` with long timeouts; hard fails with explicit messages.
- **Dependencies/risks/study notes:** Depends on targets existing in project CMake; integrated conditionally from cross-build templates. Risk: target-name drift or missing Java tooling breaks late in pipeline.

## `sources/desktop/qtbase/coin/instructions/call_cmake_for_standalone_examples.yaml`
- **Purpose & role:** Configures standalone examples using Qt’s internal helper executable.
- **Key symbols/config:** OS-split executable path (`bin\qt-internal-configure-examples` on Windows vs `libexec/...` elsewhere); consumes `EXAMPLES_ENV_PREFIX`, `INSTALL_DIR_FOR_EXAMPLES`, `COIN_CMAKE_ARGS`.
- **Dependencies/risks/study notes:** Requires prior install layout and env setup; path separator mistakes are the main portability risk.

## `sources/desktop/qtbase/coin/instructions/call_cmake_for_standalone_tests.yaml`
- **Purpose & role:** Configures standalone tests via `qt-internal-configure-tests`.
- **Key symbols/config:** Same host-OS split path strategy as examples; uses `TESTS_ENV_PREFIX`, `INSTALL_DIR_FOR_CMAKE_TESTS`, `COIN_CMAKE_ARGS`.
- **Dependencies/risks/study notes:** Coupled to install tree conventions; failures usually indicate wrong install dir or missing helper binary.

## `sources/desktop/qtbase/coin/instructions/call_configure_module.yaml`
- **Purpose & role:** Unified configure entrypoint for non-qtbase modules.
- **Key symbols/config:** Includes `prepare_configure_module_executable.yaml`; switches command shape by `UseConfigure` (`... -- COIN_CMAKE_ARGS` vs plain append).
- **Dependencies/risks/study notes:** Sensitive to argument splitting and feature flag consistency; wrong `UseConfigure` state can produce invalid CLI syntax.

## `sources/desktop/qtbase/coin/instructions/call_configure_qtbase.yaml`
- **Purpose & role:** Unified configure entrypoint for qtbase itself.
- **Key symbols/config:** Includes `prepare_configure_executable.yaml`; `UseConfigure` path omits `SourceDir` intentionally, cmake path includes `SourceDir`.
- **Dependencies/risks/study notes:** Assumes in-tree qtbase configure semantics; mixing module-style expectations here is a common misunderstanding risk.

## `sources/desktop/qtbase/coin/instructions/call_host_install.yaml`
- **Purpose & role:** Executes Qt private install script for host artifacts.
- **Key symbols/config:** Chooses script base dir using `TESTED_MODULE_COIN` (`COIN_CMAKE_BUILD_LIBEXEC_DIR` for qtbase, `COIN_CMAKE_INSTALL_LIBEXEC_DIR` otherwise); uses `ENV_PREFIX`.
- **Dependencies/risks/study notes:** Depends on prior env var wiring; wrong branch causes missing script path.

## `sources/desktop/qtbase/coin/instructions/call_target_install.yaml`
- **Purpose & role:** Target-side counterpart of host install execution.
- **Key symbols/config:** Same qtbase/non-qtbase split, but through `TARGET_ENV_PREFIX`.
- **Dependencies/risks/study notes:** Cross-toolchain prefix correctness is critical; malformed prefix can silently run host tools.

## `sources/desktop/qtbase/coin/instructions/cmake_build_and_upload_test_artifacts.yaml`
- **Purpose & role:** Creates standalone test build dir, configures/builds tests, uploads test artifact tarball.
- **Key symbols/config:** Initializes/extends `COIN_CMAKE_ARGS` with `-S/-B`; sets `QT_BUILD_ENVIRONMENT=ci`; feature-gates minimal test sets (`MinimalStaticTests`, `MinimalAndroidMultiABITests`); includes standalone-test configure helper.
- **Dependencies/risks/study notes:** Upload disabled for `INTEGRITY`/`DoNotUploadTests`/`BuildTestsInTest`; risk is arg accumulation order and large artifact handling.

## `sources/desktop/qtbase/coin/instructions/cmake_build_and_upload_test_artifacts_host.yaml`
- **Purpose & role:** Host wrapper around shared test-artifact build flow.
- **Key symbols/config:** Sets `TESTS_ENV_PREFIX=ENV_PREFIX`, `INSTALL_DIR_FOR_CMAKE_TESTS=InstallDir`, `COIN_CMAKE_ARGS=COMMON_TEST_CMAKE_ARGS`; disabled by `DisableTests`/`DoNotBuildTests`.
- **Dependencies/risks/study notes:** Thin adaptor; correctness mostly inherited from common file plus env-prep quality.

## `sources/desktop/qtbase/coin/instructions/cmake_build_and_upload_test_artifacts_target.yaml`
- **Purpose & role:** Target wrapper for standalone test artifact build.
- **Key symbols/config:** Uses `TARGET_ENV_PREFIX`; computes `INSTALL_DIR_FOR_CMAKE_TESTS` with Windows and Android-multi-ABI exceptions; seeds `COIN_CMAKE_ARGS=COMMON_TARGET_TEST_CMAKE_ARGS`.
- **Dependencies/risks/study notes:** Multi-ABI path routing is fragile; wrong artifact path breaks later test execution.

## `sources/desktop/qtbase/coin/instructions/cmake_build_standalone_examples.yaml`
- **Purpose & role:** Builds standalone examples in separate build tree.
- **Key symbols/config:** Ensures `COIN_CMAKE_ARGS` includes `-S/-B`; includes example configure helper; builds with `EXAMPLES_ENV_PREFIX`.
- **Dependencies/risks/study notes:** Relies on example helper installation and args from wrappers; same arg initialization edge cases as test artifact flow.

## `sources/desktop/qtbase/coin/instructions/cmake_build_standalone_examples_host.yaml`
- **Purpose & role:** Host adapter for standalone examples.
- **Key symbols/config:** Sets `EXAMPLES_ENV_PREFIX=ENV_PREFIX`, install dir root, `COIN_CMAKE_ARGS=COMMON_EXAMPLES_CMAKE_ARGS`; gated by `StandaloneExamples`.
- **Dependencies/risks/study notes:** Low complexity; primarily a feature-gated entrypoint.

## `sources/desktop/qtbase/coin/instructions/cmake_build_standalone_examples_target.yaml`
- **Purpose & role:** Target adapter for standalone examples.
- **Key symbols/config:** Uses target prefix; target install dir path split by OS; `COIN_CMAKE_ARGS=COMMON_TARGET_EXAMPLES_CMAKE_ARGS`.
- **Dependencies/risks/study notes:** Contains TODO for Android multi-ABI support, so current behavior may be incomplete for that config.

## `sources/desktop/qtbase/coin/instructions/cmake_build_tests_in_test_stage.yaml`
- **Purpose & role:** Moves test build into test stage (`BuildTestsInTest`) to avoid oversized artifact uploads.
- **Key symbols/config:** Re-runs env preparation, then chooses host or target test-artifact build based on target class and `UseToolchainFromTargetDir`.
- **Dependencies/risks/study notes:** Duplicates some build-stage responsibilities; risk of divergence between build-stage and test-stage configure options.

## `sources/desktop/qtbase/coin/instructions/cmake_cross_compilation_module_build_instructions.yaml`
- **Purpose & role:** Full cross-compile build/install/package flow for non-qtbase modules.
- **Key symbols/config:** Sets configurable build/output timeouts; composes `COIN_CONFIGURE_ARGS`/`COIN_CMAKE_ARGS` from non-qtbase target/common/module-specific vars; `CONFIGURE_ENV_PREFIX=TARGET_ENV_PREFIX`; dual install passes with/without `DESTDIR`; optional signing/upload/examples/qmake/examples+Android javadocs.
- **Dependencies/risks/study notes:** Heavy integration node; risks include path-branching (`libexec` vs `bin`), env-var precedence, and conditional branches by module/OS/features.

## `sources/desktop/qtbase/coin/instructions/cmake_cross_compilation_qtbase_build_instructions.yaml`
- **Purpose & role:** Cross-compile build/install flow specialized for qtbase.
- **Key symbols/config:** Appends `-DQT_HOST_PATH`; sets staging prefix with `unixPathSeparators`; Android Gradle dependency pre-step; dual install with `DESTDIR`; optional signing/docs upload/examples/qmake.
- **Dependencies/risks/study notes:** Must align with qtbase configure semantics; Android pre-resolution is a critical prerequisite for JAR/doc targets.

## `sources/desktop/qtbase/coin/instructions/cmake_documentation_build.yaml`
- **Purpose & role:** Builds and uploads module documentation artifacts.
- **Key symbols/config:** Copies top-level docs from product doc build via `rsync`, creates filter list from `doc/`, builds `docs` target, uploads filtered archive.
- **Dependencies/risks/study notes:** Requires `Documentation` feature and `BUILD_DOCUMENTATION`; missing upstream doc build quietly limits content by design.

## `sources/desktop/qtbase/coin/instructions/cmake_module_build_instructions.yaml`
- **Purpose & role:** Standard host build/install/package flow for non-qtbase modules.
- **Key symbols/config:** Sets module/global args, optional module-specific overrides, configure via `call_configure_module`, build with timeout vars, host install twice (normal + `DESTDIR`), optional signing/upload/examples/qmake.
- **Dependencies/risks/study notes:** Core path for most modules; potential issue: appends module-specific configure args to `CONFIGURE_ARGS` (not `COIN_CONFIGURE_ARGS`), worth validating intent.

## `sources/desktop/qtbase/coin/instructions/cmake_qtbase_build_instructions.yaml`
- **Purpose & role:** Standard host build/install/package flow for qtbase.
- **Key symbols/config:** `COIN_CMAKE_ARGS` includes install prefix; configure/build/install pattern mirrors module flow; sets `QT_CI_BUILD_DOC_TOOLS=1` then includes checked doc-tools build.
- **Dependencies/risks/study notes:** Central qtbase producer of artifacts/tools; doc-tools side effect is important dependency for downstream docs tests.

## `sources/desktop/qtbase/coin/instructions/cmake_regular_test_instructions.yaml`
- **Purpose & role:** Main test execution path using prebuilt standalone test artifacts (unless built-in-test-stage).
- **Key symbols/config:** Installs `tests.tar.gz` conditionally; contains targeted override to force significant tests (`COIN_CTEST_IGNORE_EXIT_CODE=0`) for specific macOS configs unless explicitly forced.
- **Dependencies/risks/study notes:** Behavior depends on significance flags and per-config IDs; hidden policy logic can surprise maintainers.

## `sources/desktop/qtbase/coin/instructions/cmake_run_ctest.yaml`
- **Purpose & role:** Comprehensive CTest runner orchestration, results capture, and special-platform hooks.
- **Key symbols/config:** Sets `TESTRUNNER`, `CTEST_ARGS`, `COIN_CTEST_RESULTSDIR`; supports ASAN override runner, Android emulator start include, optional ignore-exit-code dual path, copies `LastTest.log`, optional BIC postbuild tests.
- **Dependencies/risks/study notes:** High-complexity control plane; risk areas are long timeouts, environment leakage, and platform-specific runner scripts.

## `sources/desktop/qtbase/coin/instructions/cmake_setup_running_qnxqemu_tests_env_vars.yaml`
- **Purpose & role:** Writes QNX QEMU remote test runner script.
- **Key symbols/config:** Script computes test dir, shell-quotes args via Python `shlex`, executes over SSH with `QNX_QEMU_SSH` and `QNX_TEST_ENV`.
- **Dependencies/risks/study notes:** Depends on SSH reachability and Python presence; quoting approach is robust but shell-context dependent.

## `sources/desktop/qtbase/coin/instructions/cmake_setup_running_tests_env_vars.yaml`
- **Purpose & role:** Normalizes test-stage environment prefix and platform runner setup.
- **Key symbols/config:** Sets `QTEST_ENVIRONMENT=ci`; selects `TESTS_ENV_PREFIX` host vs target; conditionally includes QNX and VxWorks runner setup.
- **Dependencies/risks/study notes:** Prefix selection logic drives all subsequent test commands; incorrect branch gives host/target tool mismatch.

## `sources/desktop/qtbase/coin/instructions/coin_build_custom_cmake.yaml`
- **Purpose & role:** Builds custom CMake from `kitware/cmake` sources and publishes it as artifact; prepends built CMake to `PATH`.
- **Key symbols/config:** `QT_CI_CUSTOM_CMAKE_INSTALL_DIR`; executes `QtBuildCMakeFromSourcesScript.cmake`; Windows PATH handling with forced drive letter.
- **Dependencies/risks/study notes:** Network/source availability and build duration are key risks; PATH precedence can affect unrelated steps if scoped poorly.

## `sources/desktop/qtbase/coin/instructions/coin_build_custom_cmake_checked.yaml`
- **Purpose & role:** Gatekeeper deciding whether to build custom CMake.
- **Key symbols/config:** Sets `QT_CI_SHOULD_BUILD_CUSTOM_CMAKE` via feature (`BuildCMakeFromSources`) or runtime force flag; host==target only.
- **Dependencies/risks/study notes:** Explicit COIN-1189 workaround splits conditions; keep in sync with fetch-side checked logic.

## `sources/desktop/qtbase/coin/instructions/coin_build_doc_tools.yaml`
- **Purpose & role:** Builds static documentation tools and uploads artifact.
- **Key symbols/config:** Prepares build env, sets `QT_CI_DOC_TOOLS_INSTALL_DIR`, updates multiple Qt repos, runs build script from source (qtbase) or installed path (non-qtbase).
- **Dependencies/risks/study notes:** Multi-repo update adds volatility; path differences between qtbase/non-qtbase are common failure points.

## `sources/desktop/qtbase/coin/instructions/coin_build_doc_tools_checked.yaml`
- **Purpose & role:** Conditional wrapper for doc-tools build.
- **Key symbols/config:** Runs only when host==target, `DocsGenerationV2`, and either `QT_CI_BUILD_DOC_TOOLS=1` or `QT_CI_BUILD_REPO_DOC_TOOLS=1`.
- **Dependencies/risks/study notes:** Acts as coordination contract between build templates and docs test flows.

## `sources/desktop/qtbase/coin/instructions/coin_fetch_custom_cmake.yaml`
- **Purpose & role:** Downloads and activates previously built custom CMake archive.
- **Key symbols/config:** Sets install dir (Windows absolute-path workaround), archive name `custom_cmake_qtbase.tar.gz`, installs binary archive, prepends PATH.
- **Dependencies/risks/study notes:** Assumes artifact availability/name stability; path oddities on Windows are explicitly handled but still fragile.

## `sources/desktop/qtbase/coin/instructions/coin_fetch_custom_cmake_checked.yaml`
- **Purpose & role:** Gatekeeper deciding whether to fetch custom CMake.
- **Key symbols/config:** Mirrors build-checked logic using `QT_CI_SHOULD_FETCH_CUSTOM_CMAKE`.
- **Dependencies/risks/study notes:** Must stay semantically aligned with producer conditions to avoid fetch-missing-artifact failures.

## `sources/desktop/qtbase/coin/instructions/coin_fetch_doc_tools.yaml`
- **Purpose & role:** Fetches doc-tools artifact and exposes it to docs configure via extra CMake arg.
- **Key symbols/config:** Chooses archive name by `QT_CI_FETCH_REPO_DOC_TOOLS`; appends `-DQT_OPTIONAL_TOOLS_PATH=...` to `COIN_TEST_DOCS_CONFIGURE_EXTRA_CMAKE_ARGS`.
- **Dependencies/risks/study notes:** Works only when docs tools were produced with expected names; feature-gated by `DocsGenerationV2`.

## `sources/desktop/qtbase/coin/instructions/coin_module_axivion_template_v2.yaml`
- **Purpose & role:** Specialized Axivion static-analysis flow including fresh clone/build and analysis execution.
- **Key symbols/config:** Defines reusable anchors for build env and analysis; sets chainload toolchain vars; mounts NFS; clones/fetches specific revision; dispatches qtbase vs module build; runs `start_analysis.sh`.
- **Dependencies/risks/study notes:** Heavy external dependencies (NFS, daemon git, sudo/mount); destructive `rm -rf SourceDir` is intentional but high-risk operationally.

## `sources/desktop/qtbase/coin/instructions/coin_module_build_template_v2.yaml`
- **Purpose & role:** Top-level build template for non-qtbase modules across host/cross/debian/axivion/docs-tools paths.
- **Key symbols/config:** Includes env prep, optional custom cmake fetch, source SBOM prep, host build+tests/docs branch, Axivion branch, cross branch, Debian branch, optional doc-tools build.
- **Dependencies/risks/study notes:** Orchestration hub with dense conditions; correctness depends on mutually exclusive branch assumptions.

## `sources/desktop/qtbase/coin/instructions/coin_module_test_android_start_emulator.yaml`
- **Purpose & role:** Starts Android emulator for test runs when needed.
- **Key symbols/config:** Clears `QT_IM_MODULE` to avoid input-test interference; runs `ANDROID_EMULATOR_RUNNER`; gated by `AndroidTestRun`.
- **Dependencies/risks/study notes:** Emulator startup stability is a common flaky point; logs/testresults are primary diagnostics.

## `sources/desktop/qtbase/coin/instructions/coin_module_test_docs.yaml`
- **Purpose & role:** Module docs test wrapper (non-qtbase configure path).
- **Key symbols/config:** Sets `COIN_TEST_DOCS_CALL_QTBASE_CONFIGURE=0`; passes `COIN_DOC_CMAKE_ARGS`; includes shared docs-common flow.
- **Dependencies/risks/study notes:** Host==target and `TestDocs` only; relies on doc-tools availability path from common include.

## `sources/desktop/qtbase/coin/instructions/coin_module_test_qemu_env_vars.yaml`
- **Purpose & role:** Minimal QEMU test runtime env setup.
- **Key symbols/config:** Sets `QEMU_LD_PREFIX` and `QT_QPA_PLATFORM=offscreen` for `target.osVersion=QEMU`.
- **Dependencies/risks/study notes:** Small but critical for headless runtime/linker behavior.

## `sources/desktop/qtbase/coin/instructions/coin_module_test_qnx_start_emulator.yaml`
- **Purpose & role:** Provisions and starts QNX QEMU VM prior to tests.
- **Key symbols/config:** Writes `start_qnx_qemu.sh` with startup and SSH readiness loops; executes script (non-Windows only); gated by QNX + tests enabled.
- **Dependencies/risks/study notes:** Timeout/ssh polling logic is robust but can still fail on infra jitter.

## `sources/desktop/qtbase/coin/instructions/coin_module_test_release_imx8_hw.yaml`
- **Purpose & role:** IMX8 post-test cleanup/release workflow.
- **Key symbols/config:** Unmounts NFS, unexports shares, copies testresults back, removes remote work dir, ends reservation script; always-run semantics.
- **Dependencies/risks/study notes:** Many remote operations over SSH/SCP; partial cleanup failures can leak reserved hardware state.

## `sources/desktop/qtbase/coin/instructions/coin_module_test_start_imx8qmek_hw.yaml`
- **Purpose & role:** IMX8 hardware reservation/startup workflow.
- **Key symbols/config:** Clones `rta_hw`, writes helper Python scripts, derives QBSP version from `.cmake.conf`, reserves device and parses `IMX8_ID/IP`.
- **Dependencies/risks/study notes:** External repo/service dependency and dynamic version parsing are brittle points.

## `sources/desktop/qtbase/coin/instructions/coin_module_test_template_common.yaml`
- **Purpose & role:** Shared pre-test setup sequence across test templates.
- **Key symbols/config:** Includes build env prep, eLinux prep, QNX emulator start, IMX8 reservation, generic test env prefix setup, QEMU env vars.
- **Dependencies/risks/study notes:** Establishes all platform preconditions; broad includes mean failures can occur before any tests run.

## `sources/desktop/qtbase/coin/instructions/coin_module_test_template_v2.yaml`
- **Purpose & role:** Legacy module test template with optional license-check mode.
- **Key symbols/config:** Optional custom CMake fetch and license check; normal path sets `COIN_CTEST_IGNORE_EXIT_CODE=1` then runs regular tests for host/QEMU/QNX.
- **Dependencies/risks/study notes:** Exit-code ignore by default reduces strictness; superseded behavior is documented in README (v3 tightened pass/fail semantics).

## `sources/desktop/qtbase/coin/instructions/coin_module_test_template_v3.yaml`
- **Purpose & role:** Current module test template with stricter pass/fail behavior and optional build-tests-in-test stage.
- **Key symbols/config:** Adds `cmake_build_tests_in_test_stage.yaml`; runs regular tests plus IMX8 release cleanup; broader enable set includes IMX8/IOS/AndroidTestRun.
- **Dependencies/risks/study notes:** Better CI enforcement than v2; still condition-heavy and platform-flaky where emulators/hardware are involved.

## `sources/desktop/qtbase/coin/instructions/coin_qtbase_build_template_v2.yaml`
- **Purpose & role:** Top-level build template for qtbase across host/cross/debian/axivion paths.
- **Key symbols/config:** Host branch can build custom cmake then qtbase+tests; cross branch may fetch custom cmake, handles Android multi-ABI prep and target tests; Axivion and Debian conditional branches.
- **Dependencies/risks/study notes:** Central qtbase orchestration; host/cross branch conditions must remain mutually coherent.

## `sources/desktop/qtbase/coin/instructions/coin_qtbase_test_docs.yaml`
- **Purpose & role:** qtbase-specific docs test wrapper.
- **Key symbols/config:** Sets `COIN_TEST_DOCS_CALL_QTBASE_CONFIGURE=1`; injects install-prefix arg with `unixPathSeparators`; includes docs-common flow.
- **Dependencies/risks/study notes:** Distinct from module docs by configure entrypoint selection.

## `sources/desktop/qtbase/coin/instructions/coin_test_docs_common.yaml`
- **Purpose & role:** Shared documentation test execution pipeline.
- **Key symbols/config:** Sets qdoc warning env vars, fetches/links doc tools (`coin_fetch_doc_tools` or legacy cp path), prepares env, configures (qtbase or module), builds `generate_docs`.
- **Dependencies/risks/study notes:** Bridges old/new docs-tool provisioning; mis-set `COIN_TEST_DOCS_CALL_QTBASE_CONFIGURE` yields wrong configure command.

## `sources/desktop/qtbase/coin/instructions/imx8_test_env_setup.yaml`
- **Purpose & role:** Prepares host+remote environment for IMX8 test execution with NFS and remote runner script.
- **Key symbols/config:** Archives/copies `work/`, exports/mounts NFS on helper and DUT, mounts testresults locally, writes `coin_imx8_runner.sh` using SSH + environment sourcing.
- **Dependencies/risks/study notes:** High operational complexity; failures in NFS/exportfs/mount cleanup can destabilize subsequent runs.

## `sources/desktop/qtbase/coin/instructions/prepare_android_multi_abi_env.yaml`
- **Purpose & role:** Configures test-time CMake paths for Android multi-ABI artifacts.
- **Key symbols/config:** Sets `INSTALL_DIR_FOR_CMAKE_TESTS` and appends per-ABI `QT_PATH_ANDROID_ABI_*` plus `QT_HOST_PATH` into `COMMON_TARGET_TEST_CMAKE_ARGS`.
- **Dependencies/risks/study notes:** Depends on artifact ID environment indirection being valid for each ABI.

## `sources/desktop/qtbase/coin/instructions/prepare_building_env.yaml`
- **Purpose & role:** Global CI environment initializer for compilers, paths, toolchains, platform specifics, and feature-driven CMake/Configure flags.
- **Key symbols/config:** Defines generator/path separator/prefix scripts (`ENV_PREFIX`, `TARGET_ENV_PREFIX`), compiler selections, QNX/VxWorks/WASM/Windows-cross setup, SBOM flags, sccache/vcpkg/examples/doc/packaging toggles, install-dir variables (`HOST_INSTALL_DIR`, `TARGET_INSTALL_DIR`, `LIBEXEC_INSTALL_DIR`), plus diagnostics commands.
- **Dependencies/risks/study notes:** Most critical integration file; high chance of side-effect interactions and branch complexity bugs. Study with variable lineage tracing (who reads each `COMMON_*` and prefix var).

## `sources/desktop/qtbase/coin/instructions/prepare_configure_executable.yaml`
- **Purpose & role:** Chooses configure executable for qtbase (`configure(.bat)` vs `cmake`) based on `UseConfigure`.
- **Key symbols/config:** Sets `CONFIGURE_EXECUTABLE` with OS split.
- **Dependencies/risks/study notes:** Transitional compatibility layer; eventual removal of non-`UseConfigure` path is implied.

## `sources/desktop/qtbase/coin/instructions/prepare_configure_module_executable.yaml`
- **Purpose & role:** Chooses module configure executable (`qt-configure-module` vs `qt-cmake-private`) based on `UseConfigure`.
- **Key symbols/config:** Uses `InstallDir + INSTALL_DIR_SUFFIX + CI_PATH_SEP`; OS-specific executable names/locations.
- **Dependencies/risks/study notes:** Depends on correct host/target suffix setup; wrong suffix points to missing tools.

## `sources/desktop/qtbase/coin/instructions/prepare_elinux_build_environment.yaml`
- **Purpose & role:** Installs/adjusts Boot2Qt eLinux toolchain for ELINUX test configs.
- **Key symbols/config:** Writes installer script downloading QBSP based on module version, extracts/install toolchain, removes specific toolchain cmake directories/files.
- **Dependencies/risks/study notes:** External download and root-level mutations are risky; notable likely typo `ExcuteCommand` (missing “e”) may break execution unless engine tolerates it.

## `sources/desktop/qtbase/coin/instructions/prepare_install_dir_suffix_host.yaml`
- **Purpose & role:** Sets host install suffix for tool lookup in cross layouts.
- **Key symbols/config:** `INSTALL_DIR_SUFFIX` is `/host` or `\host` by host OS.
- **Dependencies/risks/study notes:** Used by configure-module executable resolution; simple but foundational.

## `sources/desktop/qtbase/coin/instructions/prepare_install_dir_suffix_target.yaml`
- **Purpose & role:** Sets target install suffix for tool lookup in cross layouts.
- **Key symbols/config:** `INSTALL_DIR_SUFFIX` is `/target` or `\target`.
- **Dependencies/risks/study notes:** Same role as host suffix, for target-side tools.

## `sources/desktop/qtbase/coin/instructions/prepare_license_test.yaml`
- **Purpose & role:** Prepares qtqa checkout and vars for license/SBOM-related prebuild checks.
- **Key symbols/config:** Derives `QTQA_LICHECK_BRANCH` from module branch (`tqtc/` handling), updates repo refs, clones `qtqa` with fallback to `dev`, sets `QT_MODULE_TO_TEST`.
- **Dependencies/risks/study notes:** Network/git-daemon dependency and branch naming assumptions are key failure vectors.

## `sources/desktop/qtbase/coin/instructions/prepare_source_sbom_check.yaml`
- **Purpose & role:** Prepares source-SBOM verification environment (and selectively disables verification on known-problem arches).
- **Key symbols/config:** Sets `VERIFY_SOURCE_SBOM=OFF` for Linux/MIPS64 and Windows/AARCH64; for `GenerateSBOM`, includes license-test prep and sets QA script path vars.
- **Dependencies/risks/study notes:** Encodes platform exceptions; important to revisit when toolchains improve.

## `sources/desktop/qtbase/coin/instructions/run_license_check.yaml`
- **Purpose & role:** Executes qtqa license check script.
- **Key symbols/config:** Includes license prep then runs `perl .../tst_licenses.pl`.
- **Dependencies/risks/study notes:** Requires Perl and qtqa checkout; used as alternative test mode (`LicenseCheckV2`).

## `sources/desktop/qtbase/coin/instructions/vxworks_test_env_setup.yaml`
- **Purpose & role:** Prepares VxWorks emulator and guest environment variables before tests.
- **Key symbols/config:** Permission/chown/fifo setup, emulator launch, writes and runs `coin_vxworks_vars.sh` to populate host mappings and env in guest.
- **Dependencies/risks/study notes:** Sensitive to emulator startup timing and privileged operations; broad `chmod -R 777` is operationally risky but pragmatic for NFS access.

## `sources/desktop/qtbase/coin/instructions/vxworks_testrunner.yaml`
- **Purpose & role:** Custom robust test runner for VxWorks QEMU via serial + SSH probing.
- **Key symbols/config:** Writes `coin_vxworks_qemu_runner.sh`; handles quoting, health checks, stuck-emulator restart, silence timeout logic, completion marker parsing, crash detection (`SIGSEGV/SIGABRT/...`).
- **Dependencies/risks/study notes:** Complex resilience logic is critical for flaky target; future maintenance should preserve probe semantics and completion-marker contract.

