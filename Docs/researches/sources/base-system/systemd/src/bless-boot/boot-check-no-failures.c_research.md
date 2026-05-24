# Research: sources/base-system/systemd/src/bless-boot/boot-check-no-failures.c

Source group: `group-008591-fc30061d8630`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/bless-boot/bless-boot-generator.c`

- **Purpose:** systemd generator that conditionally pulls `systemd-bless-boot.service` into boot if EFI boot-counting is active (`LoaderBootCountPath` exists).
- **Important symbols/configuration:**
  - `run(dest, dest_early, dest_late)` is the only logic entrypoint.
  - Guard checks: `in_initrd()`, `detect_container()`, `generator_soft_rebooted()`, `is_efi_boot()`.
  - EFI probe: `access(EFIVAR_PATH(EFI_LOADER_VARIABLE_STR("LoaderBootCountPath")), F_OK)`.
  - Unit wiring: `generator_add_symlink(dest_early, SPECIAL_BASIC_TARGET, "wants", "systemd-bless-boot.service")`.
- **Dependencies:** generator framework, EFI variable helpers, initrd/container/virtualization detection, systemd special targets.
- **Integration role:** ensures boot-marking runs during normal boot (`basic.target`) only when relevant, avoiding rescue/emergency/initrd/container/non-EFI paths.
- **Risks:** behavior depends on EFI variable filesystem visibility and permissions; non-`ENOENT` access errors become hard failures.
- **Study notes:** this file is activation policy only; state mutation is implemented in `bless-boot.c`.

## `sources/base-system/systemd/src/bless-boot/bless-boot.c`

- **Purpose:** CLI/service backend to inspect and mutate boot entry naming for boot-counting state (`good`, `bad`, `indeterminate`, plus `status`).
- **Important symbols/configuration:**
  - Global path list: `arg_path` (`--path` repeatable), auto-discovered via `find_esp_and_warn_full()` / `find_xbootldr_and_warn_full()`.
  - EFI state read: `acquire_boot_count_path()` loads `LoaderBootCountPath`, validates normalized absolute path, extracts counter from last component.
  - Counter parser: `parse_counter()` parses `+<left>` and optional `-<done>`.
  - Name transforms:
    - `make_good(prefix, suffix)` => remove counter entirely.
    - `make_bad(prefix, done, suffix)` => force `+0` (and keep done if nonzero).
  - Verbs:
    - `verb_status`: reports `clean`, `indeterminate`, `dirty`, `good`, `bad`.
    - `verb_set` (`good`/`bad`/`indeterminate`): idempotent rename flow via `rename_in_dir_idempotent()`, then `fsync_parent_at()` and `syncfs()`.
  - Platform guards in `run()`: reject containers and non-EFI.
- **Dependencies:** EFI variable access, boot partition discovery, path/string parsing helpers, filesystem ops (`rename_noreplace`, `faccessat`, `open`), sync primitives, verb/option frameworks.
- **Integration role:** operational core invoked by boot-time services to finalize boot health in bootloader-consumable filename state.
- **Risks:**
  - Multi-path ambiguity across ESP/XBOOTLDR can produce “not found”/`EBUSY` outcomes if files are inconsistent.
  - TOCTOU around existence checks/renames is mitigated by `rename_noreplace`, but concurrent actors could still affect outcomes.
  - Strict path normalization/absolute checks intentionally fail suspicious EFI values.
  - `indeterminate` reset blocked when `left == 0` (already terminal bad).
- **Study notes:** trace lifecycle as `current path` -> renamed to `good` or `bad`; `status` inference depends on which filename exists under discovered boot roots.

## `sources/base-system/systemd/src/bless-boot/boot-check-no-failures.c`

- **Purpose:** health-check utility/service that returns failure if systemd has failed units.
- **Important symbols/configuration:**
  - D-Bus query: `org.freedesktop.systemd1.Manager` property `NFailedUnits`.
  - Exit semantics: returns `n > 0`; compiled with `DEFINE_MAIN_FUNCTION_WITH_POSITIVE_FAILURE(run)` so positive return is treated as service failure signal.
  - CLI supports common `--help`/`--version`.
- **Dependencies:** `sd-bus` system bus connection, systemd manager D-Bus API, logging/options/table helpers.
- **Integration role:** gate/check primitive likely used in boot validation policy before marking boot good.
- **Risks:** transient D-Bus unavailability causes immediate error; health criterion is coarse (`NFailedUnits` only, no severity filtering).
- **Study notes:** useful to pair with unit definitions to see where this command influences bless/boot success policy.

## `sources/base-system/systemd/src/bless-boot/meson.build`

- **Purpose:** build wiring for bless-boot components.
- **Important symbols/configuration:**
  - Link strategy toggled by `get_option('link-boot-shared')`:
    - true: `boot_link_with = [libshared]`
    - false: static link set `[libshared_static, libsystemd_static]`
  - Targets:
    - `systemd-bless-boot` (`bless-boot.c`) as `libexec_template`, `public: true`.
    - `systemd-bless-boot-generator` (`bless-boot-generator.c`) as `generator_template`.
    - `systemd-boot-check-no-failures` (`boot-check-no-failures.c`) as `libexec_template`.
  - Conditional build for first two: `HAVE_BLKID` and `ENABLE_BOOTLOADER`.
- **Dependencies:** Meson templates and systemd internal libs; feature flags gate install/build presence.
- **Integration role:** determines whether boot-marking stack is produced on a given build config and whether shared/static linking is used.
- **Risks:** feature-gated binaries may be absent in builds without blkid/bootloader support; runtime expectations must match these build-time conditions.
- **Study notes:** verify corresponding unit files/installation logic in adjacent Meson and service definitions to complete integration mapping.

