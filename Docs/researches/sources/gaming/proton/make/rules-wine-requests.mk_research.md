# Research: sources/gaming/proton/make/rules-wine-requests.mk

Source group: `group-018199-a116d5b821f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/make/rules-autoconf.mk`
- **Purpose:** Template macro `create-rules-autoconf` for packages built with autotools (`autoreconf` + `configure` + `make install`).
- **Important symbols/config:** `$(2)_SRC`, `$(2)_ORIGIN`, per-arch stamp targets `.$(1)-$(3)-configure/build`; configure args layering: `$(3)_AUTOCONF_ARGS`, `$(2)_AUTOCONF_ARGS`, `$(2)_$(3)_AUTOCONF_ARGS`.
- **Dependencies:** Calls `create-rules-common`; gated by `ARCHS` containing `$(3)-$(4)`; depends on `configure.ac` and post-source sync stamp.
- **Integration role:** Provides the autoconf-specific implementation while reusing common dependency graph/env from `rules-common.mk`.
- **Risks:** Double-injects `$(2)_$(3)_ENV` (once via `env`, once as configure args line), which is unusual and could leak env-like tokens into argv; removes only `config.cache`, so other stale configure artifacts may persist.
- **Study notes:** Compare against `rules-configure.mk` to see when autoreconf is conditional vs unconditional.

### `sources/gaming/proton/make/rules-cargo.mk`
- **Purpose:** Template macro `create-rules-cargo` for Rust crates using `cargo build --release`.
- **Important symbols/config:** `*_CARGO_TARGET` and `*_CARGO_ARGS` per unix arch; `CARGO_LINKERS` exports target-specific linker env vars for cargo.
- **Dependencies:** Calls `create-rules-common`; uses `$(2)_$(3)_ENV`, `MAKEFLAGS` for `-j`, and layered cargo args `$(3)-$(4)_CARGO_ARGS`, package/global overrides.
- **Integration role:** Fits cargo builds into same configure/build stamps; `CARGO_LINKERS` is consumed by `rules-common.mk` env block.
- **Risks:** No explicit `cargo install`/artifact copy stage here; correctness depends on downstream dist logic finding outputs in expected dirs. Host/target linker assumptions are tightly coupled to SteamRT toolchain.
- **Study notes:** Track how each Rust package maps output artifacts into `$(2)_$(3)_LIBDIR` or dst tree.

### `sources/gaming/proton/make/rules-cmake.mk`
- **Purpose:** Template macro for CMake projects (`cmake` configure + `make install`).
- **Important symbols/config:** Clears `CMakeCache.txt`; sets `CMAKE_INSTALL_PREFIX`, `CMAKE_INSTALL_LIBDIR`, `CMAKE_BUILD_TYPE=plain`; per-target defaults in `*_CMAKE_ARGS` (unix import/shared prefix tweaks, windows `CMAKE_SYSTEM_NAME=Windows`).
- **Dependencies:** Calls `create-rules-common`; source trigger is `CMakeLists.txt`; layered CMake args from target/package/arch-specific vars.
- **Integration role:** Standard CMake path in Proton make framework with shared env/dependency resolution.
- **Risks:** Partial cache cleanup may leave other stale CMake state; forcing `plain` build type can surprise projects expecting standard build types.
- **Study notes:** Check whether any packages override generator/toolchain file via `$(2)_CMAKE_ARGS`.

### `sources/gaming/proton/make/rules-common.mk`
- **Purpose:** Core rule generator for per-package, per-arch lifecycle: `configure -> build -> dist`, plus dependency wiring and toolchain env.
- **Important symbols/config:**  
  - Paths: `$(2)_$(3)_OBJ`, `DST`, `BINDIR/LIBDIR/INCDIR`.  
  - Dependency sets: `*_DEPS`, `*_HOST_DEPS`; include/lib flag synthesis.  
  - Environment contract: cross tools (`CC/CXX/AR/...`), pkg-config paths, CMake prefix path, C/C++/LD flags, `SOURCE_DATE_EPOCH`.  
  - Dist behavior toggled by `UNSTRIPPED_BUILD` (debug split vs strip-only).  
  - Target/libdir maps for unix/windows arches.
- **Dependencies:** Consumes package metadata vars (`*_DEPENDS`, flags, args), host arch vars, and helper macros from `utility.mk`.
- **Integration role:** Shared backbone used by all specialized rule files; ensures consistent stamping, dependency ordering, and install/strip policy.
- **Risks:** Complex env composition is fragile; small var mistakes can silently poison cross builds. Dist step mass-processes files with `find|xargs|objcopy`, so path/content edge cases can fail late.
- **Study notes:** This is the primary file to understand before any package-specific debugging; especially the `$(2)_$(3)_ENV` block and dist logic branches.

### `sources/gaming/proton/make/rules-configure.mk`
- **Purpose:** Generic autoconf `configure` path when upstream may already ship `configure`.
- **Important symbols/config:** Conditional autoreconf only if origin lacks `configure`; configure args layering via `$(2)_$(3)-$(4)_CONFIGURE_ARGS`, `$(2)_CONFIGURE_ARGS`, `$(2)_$(3)_CONFIGURE_ARGS`.
- **Dependencies:** Calls `create-rules-common`; source dependency on either generated `$(2)_SRC/configure` or none via `$(2)_CONFIGURE_DEPS`.
- **Integration role:** Less opinionated autotools route than `rules-autoconf.mk`; avoids unnecessary autoreconf when possible.
- **Risks:** If upstream `configure` exists but is stale relative to `configure.ac`, build may proceed with outdated scripts.
- **Study notes:** Use this path for packages where autoreconf can break vendored/autogen expectations.

### `sources/gaming/proton/make/rules-makedep.mk`
- **Purpose:** Specialized Wine-style build flow using Wine `tools/makedep` and a synthesized Makefile.
- **Important symbols/config:** Recomputes per-arch dep/include/lib flags for x86_64/i386/aarch64/arm64ec; heavy `sed` rewrite of Wine-generated Makefile; optional override `$(2)_$(3)_PE_ARCHS`.
- **Dependencies:** Requires host Wine tools stamp `$(OBJ)/.wine-$(HOST_ARCH)-tools`; inputs include `WINE_$(3)_OBJ)/Makefile`; built atop `create-rules-common`.
- **Integration role:** Bridges third-party source trees into Wine’s build system semantics for mixed PE/unix module builds.
- **Risks:** `sed`-based patching is brittle against upstream Makefile format changes; manual arch handling (including aarch64 arm64ec relocation) is easy to regress.
- **Study notes:** Key file for Wine module integration issues; validate generated `$(2)_$(3)_OBJ)/Makefile` when debugging.

### `sources/gaming/proton/make/rules-meson.mk`
- **Purpose:** Template macro for Meson cross builds with generated cross file.
- **Important symbols/config:** Dynamic `$(2)_$(3)_MESON_CROSS` heredoc; sets binaries from env (`AR/CC/CXX/...`), `needs_exe_wrapper=true`, arch/os mapping vars (`*_MESON_CPU`, `*_MESON_SYSTEM`).
- **Dependencies:** Calls `create-rules-common`; source trigger `meson.build`; runs `meson ... --cross-file=...` then `ninja install`.
- **Integration role:** Standardizes Meson cross setup using the same env/flags model as other rule types.
- **Risks:** Cross-file content depends on shell/env expansion trick (`echo "$$$$..." | sh`), which can be hard to reason about and debug.
- **Study notes:** If Meson misdetects tools/flags, inspect generated `cross.txt` first.

### `sources/gaming/proton/make/rules-source.mk`
- **Purpose:** Source synchronization and change detection from origin tree into build-local source mirror.
- **Important symbols/config:** `$(2)_SRC`, `$(2)_ORIGIN`; dry-run `rsync` decides whether `$(1)-rebuild` becomes a dependency; excludes `.git`, `*~`, `compile_commands.json`.
- **Dependencies:** Optional `MAKEFILE_LIST` dependency unless `NO_MAKEFILE_DEPENDENCY`; relies on rsync and shell pipeline behavior.
- **Integration role:** Entry point for each package’s source lifecycle; all downstream configure/build depend on post-source stamp.
- **Risks:** Change detection uses command pipeline heuristics; false positives/negatives are possible with unusual rsync output.
- **Study notes:** Understand this file for incremental rebuild behavior and “why did this package rebuild?” questions.

### `sources/gaming/proton/make/rules-wine-requests.mk`
- **Purpose:** Handles Wine server request codegen dependencies and execution (`tools/make_requests`).
- **Important symbols/config:** Sync/copy of `server_protocol.h`, `request_handlers.h`, `request_trace.h`; stamp `.$(1)-wine-requests`; arch build rules depend on this stamp.
- **Dependencies:** Requires origin `protocol.def` and `tools/make_requests`; ordered after post-source.
- **Integration role:** Ensures generated request-related headers/sources are refreshed before Wine component builds on i386/x86_64/aarch64.
- **Risks:** Manual copy of generated-like files from origin to src can mask divergence if upstream generation flow changes.
- **Study notes:** Relevant when Wine server protocol edits do not propagate or builds fail on request tables.

### `sources/gaming/proton/make/rules-wine-tools.mk`
- **Purpose:** Manages Wine tool bootstrap and cross-arch tool usage.
- **Important symbols/config:** Target `.$(1)-$(3)-tools`; for non-host arch, injects `--with-wine-tools=$(host obj)` into `*_AUTOCONF_ARGS`.
- **Dependencies:** Gated on `$(3)-unix`; depends on source + configure; host tools prerequisite for non-host builds.
- **Integration role:** Prevents rebuilding toolchain tools for every target and enforces host-tools reuse where required.
- **Risks:** Assumes host Wine tools are compatible with target build steps; host tool build target `__tooldeps__` contract is upstream-sensitive.
- **Study notes:** First place to inspect for failures like missing `winebuild/winemaker` during cross builds.

### `sources/gaming/proton/make/rules-winemaker.mk`
- **Purpose:** Builds modules via Wine `winemaker`, then emits both unix `.so` and fake windows module artifacts.
- **Important symbols/config:** Rebinds `$(2)_$(3)_OBJ` to module subdir `.../$(4)`; winemaker args include module-kind mapping (`.dll`/`.exe`); post-build generates `.fake` via `winebuild --fake-module`.
- **Dependencies:** Calls `create-rules-common`; requires host Wine tools stamp; uses `WINE_SRC`, `WINE_$(3)_DST` include paths.
- **Integration role:** Adapter for non-Wine sources that need Wine-compatible module outputs/layout.
- **Risks:** Overwriting `$(2)_$(3)_OBJ` inside rule scope can be confusing; repeated rsync in both configure/build may hide source of stale artifacts.
- **Study notes:** Useful for custom DLL/EXE integration paths; verify output placement under `lib/wine/<arch>-{unix,windows}`.

### `sources/gaming/proton/make/utility.mk`
- **Purpose:** Shared make macro utilities for string/list processing and case conversion.
- **Important symbols/config:** `list-join`, `list-quote`, `list-double-quote`, `translate`, `reverse`, `toupper`, `tolower`; char maps `[lower]/[upper]` with `-` to `_` mapping.
- **Dependencies:** Pure GNU make function logic; no external tools.
- **Integration role:** Foundational helper layer used across rule files (arg quoting, env/path list composition, variable name transforms).
- **Risks:** Recursive macro style is dense and hard to debug; subtle quoting issues can cascade into broken command lines.
- **Study notes:** Essential for decoding dynamic variable naming patterns and generated env/value lists in `rules-common.mk`.

