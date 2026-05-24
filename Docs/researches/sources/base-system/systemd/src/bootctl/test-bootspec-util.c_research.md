# Research: sources/base-system/systemd/src/bootctl/test-bootspec-util.c

Source group: `group-008599-2b4435e33e2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/bootctl/bootctl.c`
- **Purpose:** Main `bootctl` entrypoint: owns global CLI state, option parsing/validation, command dispatch, ESP/XBOOTLDR discovery helpers, print-only utility paths, optional Varlink service mode, and disk-image mount flow for `--image=`.
- **Important symbols/config:**
  - Global `arg_*` variables define runtime behavior across submodules (`install`, `status`, `link`, `unlink`, `uki`, etc.).
  - `acquire_esp()` and `acquire_xbootldr()` encapsulate partition lookup with nuanced error handling (`ENOKEY`, unprivileged behavior, graceful mode).
  - `arg_graceful()` auto-forces graceful mode in chroot.
  - `parse_argv()` contains most policy gates (mutual exclusions, verb restrictions, secure-boot prerequisites, varlink detection).
  - `run()` handles special print modes, optional image mount (`mount_image_privately_interactively()`), then `dispatch_verb()`.
- **Dependencies:** Heavy coupling to systemd shared libs/utilities (`find-esp`, EFI var helpers, `OptionParser`, `verbs`, `sd-varlink`, image dissection, block device helpers).
- **Integration role:** Coordination layer between CLI/Varlink frontends and verb implementations in other `bootctl-*.c` units; central contract source for shared global flags used through `bootctl.h`.
- **Risks/edge cases:**
  - Global mutable state can make behavior order-sensitive and harder to reason about in future refactors.
  - Option compatibility aliases increase parser complexity and regression risk.
  - `--install-source` validation error string references `--install-from-host` (possible stale wording).
  - In discovery flows, behavior differs by privilege/chroot/`--graceful`, so user-visible outcomes can seem inconsistent if not documented.
- **Study notes:** Track call graph `parse_argv()` -> `run()` -> `dispatch_verb()` and separately Varlink path `parse_argv()` -> `vl_server()`; this clarifies all execution modes.

## `sources/base-system/systemd/src/bootctl/bootctl.h`
- **Purpose:** Shared interface for `bootctl` modules: enums, global arg declarations, helper API prototypes, and constants.
- **Important symbols/config:**
  - `InstallSource` (`IMAGE`, `HOST`, `AUTO`) and `GracefulMode`.
  - `arg_dollar_boot_path()` resolves `$BOOT` preference (`XBOOTLDR` else `ESP`).
  - `EFI_BOOT_OPTION_DESCRIPTION_MAX` and `KEEP_FREE_BYTES_DEFAULT`.
- **Dependencies:** Pulls shared forward declarations (`shared-forward.h`) and types used across bootctl units.
- **Integration role:** Single source of truth for runtime flags consumed by verb/source files.
- **Risks:** Broad `extern` surface encourages cross-module implicit coupling.
- **Study notes:** Useful to map which `arg_*` are write-once (CLI parse) vs mutated later (e.g., discovered paths).

## `sources/base-system/systemd/src/bootctl/bootspec-util.c`
- **Purpose:** Utilities around Boot Loader Specification data loading/selection and commit-based boot entry filename lifecycle (create, parse, select oldest removable commit).
- **Important symbols/config:**
  - `boot_config_load_and_select()` merges ESP/XBOOTLDR sources, avoids duplicate scanning when both map to same device, augments from EFI loader entries when not operating on alternate root.
  - `boot_entry_make_commit_filename()` format: `<token>-commit_<nr>[.<version>][@profile][+tries].conf` with validity checks.
  - `boot_entry_parse_commit_filename()` and `boot_entry_parse_commit()` recover token/commit with strict parsing.
  - `boot_config_find_oldest_commit()` picks deletion target while avoiding currently selected commit when possible; handles multi-profile same-commit entries.
- **Dependencies:** `boot-entry`, `bootspec`, EFI loader entry APIs, devno comparison, path/string/utf8 parsing utilities.
- **Integration role:** Shared logic used by cleanup/unlink/link/UKI workflows that need deterministic commit naming and retention.
- **Risks/edge cases:**
  - Parser assumes `-commit_` marker and `.conf` suffix rules; nonconforming filenames are skipped/fail.
  - Oldest-commit selection can return busy/no-entry conditions by design (`EBUSY`, `ENXIO`).
  - Filename validity depends on token/version/profile/tries composition and UTF-8/CC filtering.
- **Study notes:** This file encodes naming semantics; changes here must be synchronized with producer/consumer code and tests.

## `sources/base-system/systemd/src/bootctl/bootspec-util.h`
- **Purpose:** Public declarations for bootspec helper functions plus commit validity helper.
- **Important symbols/config:**
  - `entry_commit_valid(commit)` enforces `(0, UINT64_MAX)` range.
  - Prototypes for load/select, filename make/parse, oldest-commit selection.
- **Dependencies:** `bootspec.h` for `BootConfig`/`BootEntry` types.
- **Integration role:** Interface boundary used by bootctl command implementations and tests.
- **Risks:** Minimal; primary risk is API drift with `.c` behavior.
- **Study notes:** Fast reference for expected helper responsibilities and return contracts.

## `sources/base-system/systemd/src/bootctl/meson.build`
- **Purpose:** Build/test wiring for bootctl.
- **Important symbols/config:**
  - `bootctl_sources` list includes main and feature units, including `bootspec-util.c`.
  - `bootctl` executable is gated by `HAVE_BLKID`.
  - Links with `boot_link_with`; adds OpenSSL cflags dependency.
  - Registers `test-bootspec-util` unit test target.
- **Dependencies:** Meson templates (`executable_template`, `test_template`) and top-level vars from broader systemd build.
- **Integration role:** Ensures both production binary and focused bootspec utility tests are built.
- **Risks:** Feature gating (`HAVE_BLKID`, OpenSSL availability) can cause behavior/build differences across environments.
- **Study notes:** Good starting point to see which source files are in the bootctl compilation unit and what test coverage exists.

## `sources/base-system/systemd/src/bootctl/test-bootspec-util.c`
- **Purpose:** Unit tests for commit filename generation and parsing roundtrip/validation.
- **Important symbols/config:**
  - `test_one()` asserts `make` output string and `parse` roundtrip correctness.
  - `TEST(boot_entry_commit_filename)` covers combinations of version/profile/tries and invalid cases.
- **Dependencies:** `bootspec-util.h` API and systemd `tests.h` assertion macros.
- **Integration role:** Regression safety net for filename grammar used by commit-based entry management.
- **Risks/gaps:**
  - Focused only on filename helpers; does not test `boot_config_find_oldest_commit()` behavior.
  - Invalid parse coverage is basic; limited adversarial/pathological filename cases.
- **Study notes:** Expand tests around oldest-selection logic and current-entry blocking to protect cleanup behavior.

