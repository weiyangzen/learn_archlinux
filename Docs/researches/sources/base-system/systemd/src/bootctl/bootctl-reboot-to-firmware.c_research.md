# Research: sources/base-system/systemd/src/bootctl/bootctl-reboot-to-firmware.c

Source group: `group-008598-fdec0356af11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-cleanup.c`
- **Purpose:** Implements `bootctl cleanup` to remove orphaned files under the current entry-token directory on ESP/XBOOTLDR.
- **Important symbols/config:**
  - `list_remove_orphaned_file()` callback for `recurse_dir()`.
  - `cleanup_orphaned_files()` builds `known_files` via `boot_config_count_known_files()`.
  - `verb_cleanup()` loads boot config, cleans ESP, and XBOOTLDR when distinct device.
  - Honors `arg_dry_run`, `arg_entry_token`, `arg_esp_path`, `arg_xbootldr_path`.
- **Dependencies:** `bootspec` config loading, token resolution (`settle_entry_token`), safe path traversal (`chase_*`), and unlink logic from `bootctl-unlink`.
- **Integration role:** Garbage collector after link/unlink/install churn; removes unreferenced artifacts while preserving files referenced by parsed boot entries.
- **Risks:** Misresolved entry token or incomplete config parsing could classify files as orphaned; mitigated by symlink-prohibiting chase flags and dry-run mode.
- **Study notes:** Cleanup is reference-based (not pattern-based), so correctness hinges on `BootConfig` parsing fidelity.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-cleanup.h`
- **Purpose:** Declares cleanup verb entrypoint.
- **Important symbols/config:** `int verb_cleanup(...)`.
- **Dependencies:** `shared-forward.h` for forward declarations.
- **Integration role:** Command dispatch interface.
- **Risks:** None beyond ABI/signature consistency.
- **Study notes:** Thin header; behavior is entirely in `.c`.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-install.c`
- **Purpose:** Core implementation for `install`, `update`, `remove`, `is-installed`, and varlink install method.
- **Important symbols/config:**
  - `InstallOperation` (`NEW/UPDATE/REMOVE/TEST`) and `InstallContext` (paths, fds, UUIDs, token/layout settings, EFI var policy).
  - Token/layout resolution chain: `load_etc_machine_id()`, `load_etc_machine_info()` (compat), `load_kernel_install_layout()`, `settle_make_entry_directory()`.
  - Version-aware copy pipeline: `get_file_version()`, `version_check()`, `copy_file_with_version_check()`.
  - EFI variable management: `install_boot_option()`, `insert_into_order()`, remove counterparts.
  - Optional Secure Boot auto-enrollment (`HAVE_OPENSSL`).
  - Varlink API: `vl_method_install()` with JSON dispatch and fd-based root support.
- **Dependencies:** EFI APIs/variables, bootspec/token APIs, path chase helpers, kernel-install config parser, PE inspection, OpenSSL wrappers, varlink/json.
- **Integration role:** Main lifecycle manager for sd-boot artifacts, directories, loader config/spec files, entry token persistence, and EFI boot entries/order.
- **Risks:**
  - Firmware/NVRAM variability (BootOrder, variable write failures) handled with graceful mode.
  - Path-root mismatch protections can hard-fail when `--root` and discovered mount paths diverge.
  - Complex branching around fallback rotation/version ownership may be hard to reason about during regressions.
- **Study notes:** This file encodes policy, not just file ops. Focus on `run_install()` + operation-specific branches, then varlink wrapper.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-install.h`
- **Purpose:** Declares install/remove/test verbs and varlink install method.
- **Important symbols/config:** `verb_install`, `verb_remove`, `verb_is_installed`, `vl_method_install`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Public interface for CLI + RPC wiring.
- **Risks:** Signature drift would break dispatch.
- **Study notes:** Minimal API surface.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-link.c`
- **Purpose:** Implements `bootctl link` and varlink link method to install UKI-based Type#1 entries with commit/version naming and extras.
- **Important symbols/config:**
  - `LinkContext` tracks root/$BOOT locations, token, kernel/extras temp files, profiles, keep-free policy.
  - UKI-only validation (`inspect_kernel(...)=KERNEL_IMAGE_TYPE_UKI`).
  - `begin_write_entry_file()` builds loader entry `.conf` using UKI sections (`os-release`, profile metadata).
  - Two-phase materialization: temp creation (`begin_copy_file`) then atomic link (`finalize_file`).
  - Space policy: `verify_keep_free()` and retry loop in `run_link()` with GC via `link_context_unlink_oldest()`.
  - Varlink `vl_method_link()` supports fd-passed kernel and extra files/data blobs.
- **Dependencies:** bootspec parsing, boot entry filename helpers, UKI section parser (`pe_find_uki_sections`), directory recursion/readers, varlink/json/fd validators.
- **Integration role:** Commit-style boot entry publishing pipeline; cooperates with cleanup/unlink for lifecycle and storage pressure handling.
- **Risks:**
  - Multi-step writes on VFAT rely on cleanup of `.#[...]` temp files; interrupted runs may leave debris until next cleanup.
  - Keep-free checks are heuristic (not exact future usage estimation), so retries/GC are expected.
  - Entry naming collisions (`EEXIST`) are strict by design.
- **Study notes:** Read `run_link_now()` sequentially; it is the transactional core and documents failure mode transitions clearly.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-link.h`
- **Purpose:** Declares link CLI verb and varlink method.
- **Important symbols/config:** `verb_link`, `vl_method_link`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Interface boundary.
- **Risks:** None beyond wiring.
- **Study notes:** Thin declaration file.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-random-seed.c`
- **Purpose:** Manages `/loader/random-seed` refresh/install and optional EFI `LoaderSystemToken`.
- **Important symbols/config:**
  - `install_random_seed()` mixes fresh random + previous seed via SHA-256 to avoid entropy regression.
  - Permission checks via `random_seed_verify_permissions()` for mount and file exposure.
  - Atomic replace pattern using temp file + `renameat`.
  - `set_system_token()` gated by `touch_variables()` and `SYSTEMD_WRITE_SYSTEM_TOKEN`.
- **Dependencies:** crypto/random utilities, efivars, fs helpers, SHA256, ESP discovery.
- **Integration role:** Security-sensitive seed provisioning during install/new or explicit `random-seed` verb.
- **Risks:** World-accessible seed/token paths are security warnings; EFI variable writes may fail depending on firmware/policy.
- **Study notes:** Entropy handling is conservative and auditable: hash(new || old_len || old_data) model.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-random-seed.h`
- **Purpose:** Declares random-seed installation helper and CLI verb.
- **Important symbols/config:** `install_random_seed`, `verb_random_seed`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Shared callable from install path and standalone command.
- **Risks:** None in header.
- **Study notes:** Small but important cross-file hook.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-reboot-to-firmware.c`
- **Purpose:** Implements query/set of reboot-to-firmware state for CLI and varlink.
- **Important symbols/config:**
  - `verb_reboot_to_firmware()` supports no-arg status and boolean setter.
  - Status exits encode states (`active/supported/not supported/error`).
  - Varlink methods: `vl_method_set_reboot_to_firmware`, `vl_method_get_reboot_to_firmware`.
- **Dependencies:** EFI reboot API, boolean parsing, varlink JSON dispatch.
- **Integration role:** Thin control plane for firmware reboot flag.
- **Risks:** Firmware support inconsistency mapped to explicit varlink error (`RebootToFirmwareNotSupported`).
- **Study notes:** Simple file; most complexity sits in EFI backend.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-reboot-to-firmware.h`
- **Purpose:** Declares reboot-to-firmware CLI and varlink methods.
- **Important symbols/config:** `verb_reboot_to_firmware`, `vl_method_set_*`, `vl_method_get_*`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Dispatch-facing API.
- **Risks:** None significant.
- **Study notes:** Pure declarations.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-set-efivar.c`
- **Purpose:** Implements `set-default`, `set-preferred`, `set-sysfail`, `set-oneshot`, `set-timeout`, `set-timeout-oneshot`.
- **Important symbols/config:**
  - `parse_timeout()` supports special strings (`menu-force`, `menu-hidden`, `menu-disabled`) with feature probing/fallback.
  - `parse_loader_entry_target_arg()` supports indirections (`@current`, `@oneshot`, `@default`, `@sysfail`).
  - `verb_set_efivar()` routes verb names to target EFI variable and parser.
- **Dependencies:** EFI loader feature flags, EFI variable IO, UTF-16 conversion, time parsing.
- **Integration role:** User-facing boot policy mutator via EFI variables.
- **Risks:** Behavior depends on loader feature support; graceful mode may silently degrade semantics (e.g., fallback timeout value).
- **Study notes:** Good reference for how bootctl maintains compatibility with older loaders.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-set-efivar.h`
- **Purpose:** Declares EFI-variable-setting verb.
- **Important symbols/config:** `verb_set_efivar`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** CLI dispatch API.
- **Risks:** None.
- **Study notes:** Minimal.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-status.c`
- **Purpose:** Implements `bootctl status`, `bootctl list`, and varlink list of boot entries.
- **Important symbols/config:**
  - Status sections: system firmware/secure boot/TPM/measured boot, current loader/stub, random seed, available ESP binaries, EFI boot options, parsed boot entries.
  - `status_binaries()` + `enumerate_binaries()` inspect `EFI/systemd` and `EFI/BOOT` and annotate version markers.
  - `status_variables()` prints BootOrder and orphan/missing option handling.
  - `verb_list()` + `vl_method_list_boot_entries()` expose bootspec entries (text/JSON/streamed varlink).
- **Dependencies:** EFI APIs/vars, bootspec parser, pretty-print/pager, locale/TPM probes.
- **Integration role:** Main observability surface tying together disk state, EFI NVRAM state, and bootspec interpretation.
- **Risks:** Mixed privilege/offline environments can yield partial data; code deliberately downgrades many failures to warnings to keep output useful.
- **Study notes:** For debugging, correlate `status_binaries()` results with `status_variables()` and `status_entries()` to detect ownership/order mismatches.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-status.h`
- **Purpose:** Declares status/list verbs and varlink listing method.
- **Important symbols/config:** `verb_status`, `verb_list`, `vl_method_list_boot_entries`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Interfaces for CLI and RPC exposure.
- **Risks:** Low.
- **Study notes:** Declaration-only.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-uki.c`
- **Purpose:** Small UKI inspection utilities for CLI.
- **Important symbols/config:**
  - `verb_kernel_identify()` prints kernel image type.
  - `verb_kernel_inspect()` prints type plus extracted cmdline/version/OS metadata.
- **Dependencies:** `inspect_kernel` / `inspect_kernel_full` from kernel-image subsystem.
- **Integration role:** Diagnostics helper for UKI/non-UKI verification before link/install workflows.
- **Risks:** Minimal; simply forwards parser errors.
- **Study notes:** Useful quick preflight for `bootctl link`.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-uki.h`
- **Purpose:** Declares UKI identify/inspect verbs.
- **Important symbols/config:** `verb_kernel_identify`, `verb_kernel_inspect`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** CLI dispatch surface.
- **Risks:** None.
- **Study notes:** Minimal header.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-unlink.c`
- **Purpose:** Implements unlinking of boot entries/resources (CLI + varlink), including `--oldest` behavior.
- **Important symbols/config:**
  - `UnlinkContext` tracks root, token, ESP/XBOOTLDR paths/fds/devids.
  - Reference counting map for shared resources: `ref_file()`, `boot_entry_ref_files()`, `boot_config_count_known_files()`.
  - Actual deletion path: `boot_entry_unlink()` and `unref_unlink_file()`; removes file and tries parent dir cleanup.
  - Selection logic: glob-like ID matching (`fnmatch`) and oldest-commit selection via `boot_config_find_oldest_commit()`.
  - Varlink `vl_method_unlink()` validates mutual exclusivity (`id` vs `oldest`) and fd/root parameters.
- **Dependencies:** bootspec model, token resolution, secure chase unlink helpers, hashmap, varlink/json.
- **Integration role:** Controlled pruning/removal counterpart to `link` and installer cleanup; also exposes shared known-file counter used by cleanup.
- **Risks:**
  - Wildcard ID matching can remove multiple entries unexpectedly if caller patterns are broad.
  - Correctness of shared-resource retention depends on complete resource enumeration in `BootEntry`.
- **Study notes:** Core safety idea is decrement-and-delete only at zero references; this is central for shared initrds/extras.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-unlink.h`
- **Purpose:** Declares unlink verb/varlink and exports shared helpers.
- **Important symbols/config:** `verb_unlink`, `vl_method_unlink`, `boot_config_count_known_files`, `boot_entry_unlink`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Shared APIs used by cleanup/link GC flows.
- **Risks:** Exported helpers are cross-module coupling points.
- **Study notes:** This header bridges unlink and cleanup logic.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-util.c`
- **Purpose:** Shared bootctl utility layer for EFI-variable policy, sync, arch detection, binary version extraction, and token settlement.
- **Important symbols/config:**
  - `touch_variables()` and `verify_touch_variables_allowed()` centralize when EFI vars may be read/written.
  - `sync_everything()` syncs ESP/XBOOTLDR mountpoints.
  - `get_efi_arch()` handles mixed-mode x86 firmware (`fw_platform_size`).
  - `get_file_version()` mmaps EFI binaries and extracts embedded `LoaderInfo` marker.
  - `settle_entry_token()` resolves and stores effective entry token in global args.
- **Dependencies:** efivars, container/EFI detection, file IO/mmap, boot-entry-token subsystem.
- **Integration role:** Shared policy primitives used by install/link/status/set-efivar/reboot paths.
- **Risks:** Global-arg mutation (`arg_entry_token*`) means call order matters; version parsing assumes marker format stability.
- **Study notes:** This file contains critical cross-command invariants, especially around offline mode and EFI mutation gating.

### FILE: `sources/base-system/systemd/src/bootctl/bootctl-util.h`
- **Purpose:** Declares common bootctl utility functions.
- **Important symbols/config:** `touch_variables`, `verify_touch_variables_allowed`, `sync_everything`, `get_efi_arch`, `get_file_version`, `settle_entry_token`.
- **Dependencies:** standard bool + shared include graph.
- **Integration role:** Shared contract consumed by most bootctl command modules.
- **Risks:** Low; contract stability matters widely.
- **Study notes:** Good index of cross-cutting helpers used throughout this group.

