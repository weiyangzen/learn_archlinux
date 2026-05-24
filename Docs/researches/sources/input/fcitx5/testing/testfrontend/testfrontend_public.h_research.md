# Research: sources/input/fcitx5/testing/testfrontend/testfrontend_public.h

Source group: `group-022644-2d43df5d0248`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/testing/testfrontend/CMakeLists.txt`
- **Purpose:** Builds and installs a test-only frontend addon named `testfrontend`.
- **Important symbols/config:** `add_fcitx5_addon(testfrontend testfrontend.cpp)`, link to `Fcitx5::Core`, install target to `${FCITX_INSTALL_ADDONDIR}`, install config to `${FCITX_INSTALL_PKGDATADIR}/testing/addon`.
- **Dependencies:** Requires Fcitx5 core CMake/package infrastructure and addon build macros.
- **Integration role:** `fcitx5_export_module(TestFrontend ...)` exports the module API using `testfrontend_public.h`, making callable addon functions visible to other test components.
- **Risks/study notes:** Module name, shared library name, and exported symbol set must stay aligned with `testfrontend.conf` and headers; install paths indicate this is part of the testing addon ecosystem, not runtime user-facing frontend deployment.

## FILE: `sources/input/fcitx5/testing/testfrontend/testfrontend.conf`
- **Purpose:** Declares addon metadata so Fcitx5 can load `testfrontend` as a frontend plugin.
- **Important symbols/config:** `Type=SharedLibrary`, `Library=libtestfrontend`, `Category=Frontend`.
- **Dependencies:** Declares dependency `core:@PROJECT_VERSION@` under `[Addon/Dependencies]`.
- **Integration role:** Connects built artifact to addon manager resolution/loading in test environment.
- **Risks/study notes:** `Library` value must match produced soname convention; dependency pinning to project version is strict and intended to avoid ABI/version mismatch in test runs.

## FILE: `sources/input/fcitx5/testing/testfrontend/testfrontend.cpp`
- **Purpose:** Implements a minimal frontend addon plus a synthetic `InputContext` used to drive and validate input behavior in tests.
- **Important symbols/config:** `TestInputContext` overrides `commitStringImpl`, `forwardKeyImpl`, `deleteSurroundingTextImpl`, `updatePreeditImpl`; `TestFrontend` methods `createInputContext`, `destroyInputContext`, `keyEvent`, `sendKeyEvent`, `pushCommitExpectation`, `commitString`; factory `FCITX_ADDON_FACTORY_V2`.
- **Dependencies:** Uses Fcitx core types (`InputContext`, `InputContextManager`, `KeyEvent`, `AddonFactory`, `AddonManager`, `InputPanel`) plus logging/assert macros.
- **Integration role:** Acts as a harness frontend: tests can create/destroy ICs, inject key events, and assert expected committed strings via expectation queue.
- **Risks/study notes:** Raw pointer lifecycle is manual (`new`/`delete`); expectation checks are assertion-driven (hard fail on mismatch/leftovers); `checkExpectation_` gate means commits are ignored unless expectations are enabled; focus is force-entered in `sendKeyEvent`, which may mask focus-state bugs in higher-level tests.

## FILE: `sources/input/fcitx5/testing/testfrontend/testfrontend.h`
- **Purpose:** Declares `TestFrontend` addon instance and its exported test control surface.
- **Important symbols/config:** Inherits `AddonInstance`; exported methods marked by `FCITX_ADDON_EXPORT_FUNCTION(...)`; internal state `checkExpectation_` and `commitExpectation_`.
- **Dependencies:** Depends on `fcitx/addoninstance.h`, `fcitx/instance.h`, and shared API declarations in `testfrontend_public.h`.
- **Integration role:** Defines callable addon entry points that test code can invoke through addon-function dispatch.
- **Risks/study notes:** `instance_` is non-owning raw pointer; destructor enforces full expectation consumption via assert, so tests must drain expected commits explicitly.

## FILE: `sources/input/fcitx5/testing/testfrontend/testfrontend_public.h`
- **Purpose:** Public declaration layer for addon function calls into `TestFrontend`.
- **Important symbols/config:** `FCITX_ADDON_DECLARE_FUNCTION(TestFrontend, ...)` for `createInputContext`, `destroyInputContext`, `keyEvent`, `sendKeyEvent`, `pushCommitExpectation`.
- **Dependencies:** Requires Fcitx addon/inputcontext/key headers and consistent function signatures with implementation/export macros.
- **Integration role:** Provides the ABI-facing function contracts used by external test modules to access `TestFrontend`.
- **Risks/study notes:** Signature drift between `DECLARE` and `EXPORT` sides will break integration; this header is the key contract surface to review first when extending test frontend capabilities.

