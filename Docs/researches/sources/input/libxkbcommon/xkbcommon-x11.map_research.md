# Research: sources/input/libxkbcommon/xkbcommon-x11.map

Source group: `group-022715-d658127a4ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/.clang-tidy`
- **Purpose:** Project-wide static analysis policy for C sources.
- **Important symbols/configuration:** Enables broad families (`clang-diagnostic`, `clang-analyzer`, `bugprone`, `modernize`, `performance`, `readability`, `google`, `misc`) with many targeted suppressions; forces `-std=c11` and `-D_GNU_SOURCE`; `SystemHeaders: false`; C headers/impl extensions configured.
- **Dependencies:** `clang-tidy` + checks from LLVM/clang-tidy versions installed.
- **Integration role:** Encodes lint contract for contributors/CI; tuned to reduce noisy findings while keeping bug/security coverage.
- **Risks:** Check availability/version drift can change findings; many exclusions can hide issues if overused.
- **Study notes:** Pay attention to explicit disabled checks; they show known style/legacy tradeoffs.

### `sources/input/libxkbcommon/.clangd`
- **Purpose:** Editor/IDE language-server behavior.
- **Important symbols/configuration:** Forces `-xc` (treat as C), ignores `config.h` “unused include” diagnostics.
- **Dependencies:** `clangd`.
- **Integration role:** Keeps local IDE diagnostics aligned with build conventions.
- **Risks:** If compile flags diverge from Meson-generated flags, editor diagnostics can still differ from real builds.
- **Study notes:** `config.h` ignore hints heavy use of generated configuration macros.

### `sources/input/libxkbcommon/.editorconfig`
- **Purpose:** Baseline formatting rules across file types.
- **Important symbols/configuration:** UTF-8, LF, trim trailing whitespace, final newline, default 4-space indent, max line length 80; YAML/Markdown 2-space; zsh tabs.
- **Dependencies:** EditorConfig-aware editors.
- **Integration role:** Prevents style churn in mixed-language repo.
- **Risks:** Line-length mismatch with other tools (e.g., Ruff format set to 88 in pre-commit for Python).
- **Study notes:** This is a soft policy layer; formatter/linter config may override per language.

### `sources/input/libxkbcommon/.git`
- **Purpose:** Declares this directory as a Git submodule/worktree link.
- **Important symbols/configuration:** `gitdir: ../../../.git/modules/sources/input/libxkbcommon`.
- **Dependencies:** Parent repository Git metadata layout.
- **Integration role:** Confirms `libxkbcommon` is vendored as a submodule-like nested repo.
- **Risks:** Broken relative gitdir path breaks Git operations in this subtree.
- **Study notes:** Source provenance and updates are likely managed from superproject.

### `sources/input/libxkbcommon/.pre-commit-config.yaml`
- **Purpose:** Pre-commit hook automation for hygiene and Python tooling.
- **Important symbols/configuration:** Uses `pre-commit-hooks` and `ruff`/`ruff-format`; ignores Ruff `E741,E501`; formatter checks with line length 88; placeholder TODO for C formatter/linter.
- **Dependencies:** `pre-commit`, network/tool install for hook repos, Python tooling.
- **Integration role:** Fast client-side gate before CI for whitespace/YAML/Python quality.
- **Risks:** No active C formatter/linter hook despite C-heavy codebase; may miss style regressions in C.
- **Study notes:** Comments show planned migration from old uncrustify-based style tooling.

### `sources/input/libxkbcommon/.uncrustify.cfg`
- **Purpose:** Legacy C/C++ formatting policy (very detailed).
- **Important symbols/configuration:** 4-space indentation, code width 78, many explicit spacing/newline/alignment rules, brace/one-liner preferences.
- **Dependencies:** `uncrustify`.
- **Integration role:** Historical formatter definition; currently not wired in pre-commit.
- **Risks:** Stale config vs current coding style/tooling; high rule complexity can cause surprising rewrites.
- **Study notes:** Presence plus commented pre-commit hook suggests transitional/optional status.

### `sources/input/libxkbcommon/LICENSE`
- **Purpose:** Aggregated license texts and SPDX mapping for code and test data.
- **Important symbols/configuration:** Preferred new contributions under MIT; includes MIT, MIT-open-group, HPND variants, custom license refs; separate section for undistributed test/data licensing.
- **Dependencies:** Source file SPDX headers must map to entries here.
- **Integration role:** Compliance anchor for packaging and redistribution.
- **Risks:** Multi-license trees require careful file-level attribution; custom `LicenseRef-*` needs downstream handling.
- **Study notes:** Distinguishes installed library/test code vs bundled test data licensing scope.

### `sources/input/libxkbcommon/NEWS.md`
- **Purpose:** Canonical release history and change log.
- **Important symbols/configuration:** Tracks API breaks/deprecations/features/fixes, tool/build updates, and ecosystem links (xorgproto/xkeyboard-config/Unicode).
- **Dependencies:** Maintainer release discipline; linked issue/MR history.
- **Integration role:** Primary source for upgrade impact analysis and compatibility planning.
- **Risks:** Very large timeline; consumers may miss breaking details (format defaults, serialization behavior, path resolution changes).
- **Study notes:** Recent trajectory emphasizes keymap format v2, RMLVO/tooling expansion, and packaging path/versioning behavior.

### `sources/input/libxkbcommon/PACKAGING`
- **Purpose:** Distribution/packager guidance for splitting libs and dependencies.
- **Important symbols/configuration:** Describes three libraries (`libxkbcommon`, `-x11`, `xkbregistry`), toggles (`-Denable-x11`, `-Denable-xkbregistry`), optional build deps (bison/doxygen/gperf), runtime data deps.
- **Dependencies:** Meson options, distro packaging policies, XKB dataset availability.
- **Integration role:** Helps distros avoid unnecessary transitive deps (notably X11 for Wayland users).
- **Risks:** Contains minor typos/inconsistencies (`libxbkcommon`, “perferred”, “packages”) that can confuse automation/docs reuse.
- **Study notes:** Strong recommendation to package `-x11` and `xkbregistry` separately.

### `sources/input/libxkbcommon/README.md`
- **Purpose:** Project entrypoint for users/developers.
- **Important symbols/configuration:** Scope statement, build commands (Meson), tool list (`xkbcli` subcommands), dependency overview, links to docs/FAQ/release notes.
- **Dependencies:** Online docs (`xkbcommon.org`) and local docs tree.
- **Integration role:** Onboarding and high-level architecture framing.
- **Risks:** Can drift from actual build defaults/options if not updated with Meson changes.
- **Study notes:** Clarifies important boundary: layouts come from `xkeyboard-config`, not bundled here (except tests).

### `sources/input/libxkbcommon/RELEASING.md`
- **Purpose:** Maintainer release runbook.
- **Important symbols/configuration:** Checklist for milestone hygiene, version bump, `meson dist`, tagging, announcement email, website doc publish/symlink updates.
- **Dependencies:** GitHub permissions, mailing list, website repo, Doxygen output.
- **Integration role:** Operational control for consistent releases and communication.
- **Risks:** Manual process has typo risk (`xkbommon` path typo), missed checklist steps, and doc publication fragility.
- **Study notes:** Links release notes generation to `changes/README.md` and website synchronization.

### `sources/input/libxkbcommon/meson.build`
- **Purpose:** Core build orchestration and feature detection.
- **Important symbols/configuration:**  
  - Project version `1.13.0`, C11, Meson `>=1.4.0`.  
  - SONAME strategy: library SONAME major stays `0` across xkbcommon `1.x`.  
  - Probes for XKB roots/extensions paths via `xkeyboard-config-*` pkg-config variants.  
  - Generates `config.h` with platform/feature macros.  
  - Builds `libxkbcommon`, optional `libxkbcommon-x11`, optional `libxkbregistry`, tools/tests/fuzz/bench/docs.  
  - Handles linker version scripts or MSVC `.def` fallback.
- **Dependencies:** Meson, C compiler, pkg-config, optional bison/libxml2/xcb/xcb-xkb/ICU/etc.
- **Integration role:** Single source of truth for compile flags, exported pkg-config vars, feature gates, install artifacts.
- **Risks:** Complex path/version fallback logic can mis-detect roots; cross builds depend on `can_run_host_binaries`; option interactions can produce subtle feature differences.
- **Study notes:** Key file for understanding runtime defaults (`DFLT_XKB_*`) and ABI/export mechanics.

### `sources/input/libxkbcommon/meson.options`
- **Purpose:** Declares user-facing Meson configuration knobs.
- **Important symbols/configuration:** Path options (`xkb-config-root`, extensions paths, locale root), defaults for RMLVO (`evdev/pc105/us`), feature toggles (`enable-tools/x11/docs/wayland/xkbregistry/completions`), parser autogeneration toggle.
- **Dependencies:** Consumed by `meson.build` logic.
- **Integration role:** Stable configuration interface for packagers and integrators.
- **Risks:** Misconfigured path options can break runtime keymap/Compose lookup.
- **Study notes:** Good map of supported build matrix and optional footprint reductions.

### `sources/input/libxkbcommon/towncrier.toml`
- **Purpose:** Automated release-note assembly config.
- **Important symbols/configuration:** Writes to `NEWS.md`; fragment dir `changes`; section taxonomy (Keymap text format, Rules text format, API, Tools, Build system); types (breaking/deprecated/feature/bugfix); GitHub issue link format.
- **Dependencies:** `towncrier` workflow and fragment discipline.
- **Integration role:** Standardizes changelog structure and formatting.
- **Risks:** Section/type mismatches or missing fragments can produce incomplete release notes.
- **Study notes:** `start_string` marks managed insertion boundary in `NEWS.md`.

### `sources/input/libxkbcommon/xkbcommon-x11.map`
- **Purpose:** ELF symbol version script for `libxkbcommon-x11`.
- **Important symbols/configuration:** Exports only four X11 entry points under `V_0.5.0`; all others local.
- **Dependencies:** Linker support for version scripts (or Meson MSVC conversion path).
- **Integration role:** ABI surface control and symbol hiding.
- **Risks:** Export mistakes become ABI breaks or inaccessible APIs.
- **Study notes:** Very small, intentionally narrow addon API.

### `sources/input/libxkbcommon/xkbcommon.map`
- **Purpose:** Versioned public symbol map for main `libxkbcommon`.
- **Important symbols/configuration:** Incremental symbol blocks from `V_0.5.0` through `V_1.14.0`, each inheriting previous; strict global/local export lists.
- **Dependencies:** Linker version-script behavior and release discipline.
- **Integration role:** Defines ABI contract over time; drives compatibility and packaging.
- **Risks:** Notable version skew signal: map already includes `V_1.14.0` while `meson.build` version is `1.13.0`; if uncoordinated, this can confuse ABI expectations.
- **Study notes:** Best source to trace exactly when each API symbol became public.

### `sources/input/libxkbcommon/xkbregistry.map`
- **Purpose:** Versioned symbol map for `libxkbregistry`.
- **Important symbols/configuration:** Base exports in `V_1.0.0`; later addition `rxkb_option_is_layout_specific` in `V_1.11.0`; local wildcard hiding.
- **Dependencies:** Built only when `enable-xkbregistry=true`; linker/MSVC conversion path.
- **Integration role:** ABI boundary for registry sublibrary that enumerates RMLVO metadata.
- **Risks:** Registry ABI must stay synchronized with docs/headers and package splits.
- **Study notes:** Comment indicates intended version-sync policy with main library.

