# Research: sources/base-system/systemd/src/shared/ip-protocol-to-name.awk

Source group: `group-008816-8d42fb462fc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/shared/install.c`
- **Purpose:** Implements systemd unit-file install lifecycle operations: enable/disable/reenable, mask/unmask, link/revert, preset/preset-all, set/get default target, state lookup, and dependency symlink creation.
- **Key symbols/config:** `InstallContext`, `InstallInfo`, `InstallChange`; `InstallMode`, `UnitFileFlags`, `SearchFlags`; symlink-follow guard `UNIT_FILE_FOLLOW_SYMLINK_MAX`; preset pipeline (`read_presets()`, `query_presets()`, `execute_preset()`).
- **Dependencies/integration:** Heavy integration with `LookupPaths`, unit-name validation, config parser (`[Install]` keys), path-chasing, filesystem ops (`symlink`, `unlink`, `rm_rf`), and D-Bus error mapping via `install_change_dump_error()`.
- **Risks:** Complex symlink resolution semantics (aliases/linked units/templates/instances), root-prefix handling (`skip_root()`), and partial failures hidden via aggregated change lists; many branches rely on nuanced errno translation.
- **Study notes:** Trace one full flow end-to-end (`unit_file_enable` → `install_info_discover_and_check` → `install_context_apply`); separately trace disable/removal recursion (`install_context_mark_for_removal` + `remove_marked_symlinks_fd`).

### `sources/base-system/systemd/src/shared/install.h`
- **Purpose:** Public/shared interface for unit install operations and related data types.
- **Key symbols/config:** `UnitFilePresetMode`, `InstallChangeType`, `UnitFileFlags`, `SearchFlags`, `InstallChange`, `InstallInfo`, `UnitFilePresets`, `PresetAction`.
- **Dependencies/integration:** Exposes APIs consumed by higher-level tools (e.g., `systemctl`) and by D-Bus-facing paths; shares `LookupPaths`, `RuntimeScope`, `UnitFileState`.
- **Risks:** Public flag bits are marked API-stable; misuse of `InstallChange.type` (positive enum vs negative errno) can cause subtle handling bugs.
- **Study notes:** Keep the enum/string-table pairs synchronized with corresponding `*_table` definitions in `install.c`.

### `sources/base-system/systemd/src/shared/ioprio-util.c`
- **Purpose:** Parse and stringify I/O priority class/level helpers.
- **Key symbols/config:** `ioprio_parse_priority()`, `ioprio_class_table`, `DEFINE_STRING_TABLE_LOOKUP_WITH_FALLBACK`.
- **Dependencies/integration:** Uses `safe_atoi()` and validation helpers from header; likely consumed by config/CLI parsing.
- **Risks:** Accepts only numeric priority level (range-checked), not combined class/data string formats.
- **Study notes:** Pair with `ioprio-util.h` normalization helpers for full semantics.

### `sources/base-system/systemd/src/shared/ioprio-util.h`
- **Purpose:** Inline wrappers/macros for Linux `ioprio` encoding/decoding and validation.
- **Key symbols/config:** `ioprio_prio_class/data/value`, `ioprio_class_is_valid`, `ioprio_priority_is_valid`, `IOPRIO_DEFAULT_CLASS_AND_PRIO`, `ioprio_normalize`.
- **Dependencies/integration:** Directly maps kernel `<sys/ioprio.h>` macros into systemd utility interface.
- **Risks:** `IOPRIO_CLASS_NONE` normalization is semantic, not representational; callers must normalize before comparisons.
- **Study notes:** Understand class-vs-level distinction and kernel defaults.

### `sources/base-system/systemd/src/shared/ip-protocol-list.c`
- **Purpose:** Bidirectional mapping and parsing for IP protocol names/numbers.
- **Key symbols/config:** `ip_protocol_to_name()`, `ip_protocol_from_name()`, `parse_ip_protocol_full()`, TCP/UDP-only helpers.
- **Dependencies/integration:** Uses generated gperf lookup and generated id→name array includes.
- **Risks:** Non-relaxed parsing rejects unknown numeric IDs with `-EPROTONOSUPPORT`; empty string maps to `IPPROTO_IP`.
- **Study notes:** Generated includes are core; verify regeneration path when protocol tables change.

### `sources/base-system/systemd/src/shared/ip-protocol-list.h`
- **Purpose:** Public API for protocol name/number conversion and parsing.
- **Key symbols/config:** `parse_ip_protocol_full(relaxed)`, `parse_ip_protocol()` wrapper, TCP/UDP helpers.
- **Dependencies/integration:** Lightweight front for networking/firewall parsers.
- **Risks:** Callers must choose relaxed vs strict intentionally.
- **Study notes:** Use strict parser for config validation; relaxed for passthrough numeric workflows.

### `sources/base-system/systemd/src/shared/ip-protocol-to-name.awk`
- **Purpose:** Generates `ip_protocol_names[]` C table from protocol token input.
- **Key symbols/config:** Skips `HOPOPTS`, lowercases symbol names, emits designated initializers `[IPPROTO_*]`.
- **Dependencies/integration:** Build-time codegen feeding `ip-protocol-list.c`.
- **Risks:** Input format assumptions are strict (`$1` tokenized protocol symbol).
- **Study notes:** Keep generator and gperf source in sync to avoid asymmetric mappings.

### `sources/base-system/systemd/src/shared/ipvlan-util.c`
- **Purpose:** String table mappings for IPvlan mode and flags.
- **Key symbols/config:** `ipvlan_mode_table`, `ipvlan_flags_table`, corresponding `DEFINE_STRING_TABLE_LOOKUP`.
- **Dependencies/integration:** Used by netdev config parser/serializer.
- **Risks:** Enum/table mismatch would break parsing silently for unsupported values.
- **Study notes:** Values intentionally map Linux constants via header enum aliases.

### `sources/base-system/systemd/src/shared/ipvlan-util.h`
- **Purpose:** Defines `IPVlanMode`/`IPVlanFlags` enums and string-table declarations.
- **Key symbols/config:** `NETDEV_IPVLAN_MODE_*`, `NETDEV_IPVLAN_FLAGS_*`.
- **Dependencies/integration:** Includes `<linux/if_link.h>` kernel constants.
- **Risks:** `NETDEV_IPVLAN_FLAGS_BRIDGE` uses zero-value style while others map kernel bit constants.
- **Study notes:** Confirm semantics in callers combining flags bitwise.

### `sources/base-system/systemd/src/shared/journal-file-util.c`
- **Purpose:** Journal file reliability/closure utilities: offlining (sync/async), hole-punch optimization, rotate/open-recovery.
- **Key symbols/config:** `journal_file_set_offline()`, offline state machine (`OFFLINE_*`), punch-hole helpers, `journal_file_open_reliably()`, `journal_file_rotate()`.
- **Dependencies/integration:** Integrates with journal object format, fsync, fallocate, xattrs/chattr (`FS_NOCOW_FL`), copy-atomic fallback, pthread/signal handling.
- **Risks:** Concurrency correctness around `offline_state` atomics and thread restart/join; filesystem feature variance (hole punching, NOCOW behavior); corruption-recovery paths are delicate.
- **Study notes:** Read offline state transitions as a finite-state machine; then study recovery criteria list in `journal_file_open_reliably()`.

### `sources/base-system/systemd/src/shared/journal-file-util.h`
- **Purpose:** Exposes journal offlining/rotate/open-reliably APIs and cleanup helpers.
- **Key symbols/config:** `journal_file_set_offline`, `journal_file_offline_close`, `journal_file_rotate`, `journal_file_hash_ops_offline_close`.
- **Dependencies/integration:** Used by journald lifecycle and file management code.
- **Risks:** Async offlining API requires caller discipline about subsequent synchronization.
- **Study notes:** `journal_file_offline_close` is the safe cleanup default.

### `sources/base-system/systemd/src/shared/journal-importer.c`
- **Purpose:** Incremental parser/importer for journal export stream format (text fields + binary payload blocks).
- **Key symbols/config:** State machine (`IMPORTER_STATE_*`), buffered readers (`get_line`, `fill_fixed_size`), `process_special_field()`, `journal_importer_process_data()`.
- **Dependencies/integration:** Uses `journal_field_valid`, iovec wrapper accumulation, timestamp/boot-id parsing, optional passive FD mode.
- **Risks:** Buffer/offset invariants are critical; malformed binary framing (size/newline mismatch) yields parse abort; partial reads and EOF handling need careful caller loops.
- **Study notes:** Understand event boundary: empty line marks completed entry.

### `sources/base-system/systemd/src/shared/journal-importer.h`
- **Purpose:** Data structure and API for journal stream importer.
- **Key symbols/config:** `JournalImporter` fields (buffer cursors, state, iovw, timestamps), `JOURNAL_IMPORTER_INIT`, process/push/drop/eof functions.
- **Dependencies/integration:** Consumer should repeatedly push/process and then consume/reset iovw.
- **Risks:** `journal_importer_bytes_remaining()` returns filled buffer size, not unprocessed delta; caller must manage lifecycle correctly.
- **Study notes:** `passive_fd` changes process behavior to `-EAGAIN` polling style.

### `sources/base-system/systemd/src/shared/journal-util.c`
- **Purpose:** User-facing journal access diagnostics and machine journal opening.
- **Key symbols/config:** `journal_access_check_and_warn()`, ACL/group hinting, error categorization from `j->errors`, `journal_open_machine()`.
- **Dependencies/integration:** Uses ACL helpers, group membership checks, system bus `OpenMachineRootDirectory`, then `sd_journal_open_directory_fd`.
- **Risks:** Permission hints differ by environment; machine access requires root.
- **Study notes:** Error map in `journal_access_check_and_warn` is useful for UX-consistent journald tooling.

### `sources/base-system/systemd/src/shared/journal-util.h`
- **Purpose:** Public declarations for journal access warning helpers and machine open helper.
- **Key symbols/config:** `journal_access_blocked`, `journal_access_check_and_warn`, `journal_open_machine`.
- **Dependencies/integration:** Thin API layer over `journal-util.c`.
- **Risks:** None beyond caller-side permission expectations.
- **Study notes:** Call warning helper after opening attempts to present consolidated diagnostics.

### `sources/base-system/systemd/src/shared/kbd-util.c`
- **Purpose:** Keymap directory discovery, keymap enumeration, validation, and existence checks.
- **Key symbols/config:** `SYSTEMD_KEYMAP_DIRECTORIES` override, `KBD_KEYMAP_DIRS` defaults, `keymap_recurse_dir_callback`, `keymap_is_valid`.
- **Dependencies/integration:** Uses recursive directory traversal API, set/strv utilities.
- **Risks:** Recursive scans over large trees may be expensive; validity filter intentionally strict (`STRING_FILENAME`, <128 chars).
- **Study notes:** Callback supports two modes: collect-all vs early-match lookup.

### `sources/base-system/systemd/src/shared/kbd-util.h`
- **Purpose:** Exposes keymap utility API.
- **Key symbols/config:** `keymap_directories`, `get_keymaps`, `keymap_is_valid`, `keymap_exists`.
- **Dependencies/integration:** Consumed by keyboard/localectl style components.
- **Risks:** `keymap_exists` returns int-as-bool with negative errno on failures.
- **Study notes:** Treat return values as tri-state (`<0`, `0`, `>0`).

### `sources/base-system/systemd/src/shared/kernel-config.c`
- **Purpose:** Loads kernel install configuration plus drop-ins from standard or explicit roots.
- **Key symbols/config:** `load_kernel_install_conf_at()`, parsed keys: `MACHINE_ID`, `BOOT_ROOT`, `layout`, `initrd_generator`, `uki_generator`.
- **Dependencies/integration:** Uses config parser framework with root/root_fd-aware path handling.
- **Risks:** Mixed-case key names are intentional (`MACHINE_ID` vs `layout`); missing file returns `0` not error.
- **Study notes:** Return semantics: `1` when file(s) parsed, `0` on ENOENT fallback, `<0` error.

### `sources/base-system/systemd/src/shared/kernel-config.h`
- **Purpose:** Declares kernel install config loader and convenience wrapper.
- **Key symbols/config:** `load_kernel_install_conf_at`, inline `load_kernel_install_conf`.
- **Dependencies/integration:** Wrapper pins `root_fd = XAT_FDROOT`.
- **Risks:** Caller must pass nullable outputs intentionally; ownership transferred.
- **Study notes:** Use `_at` variant when operating under directory FDs/chroots.

### `sources/base-system/systemd/src/shared/kernel-image.c`
- **Purpose:** Detects kernel image type (UKI/addon/PE/unknown) and extracts embedded metadata sections.
- **Key symbols/config:** `inspect_kernel_full()`, `inspect_uki()`, `uki_read_pretty_name()`, `PE_SECTION_READ_MAX`.
- **Dependencies/integration:** Uses PE parsing helpers and embedded `.osrel`, `.cmdline`, `.uname` sections.
- **Risks:** Non-PE and malformed PE both possible; section absence is non-fatal for optional metadata.
- **Study notes:** Type detection order matters: UKI first, then addon, then generic PE.

### `sources/base-system/systemd/src/shared/kernel-image.h`
- **Purpose:** Declares kernel image classification API.
- **Key symbols/config:** `KernelImageType` enum and string lookup; `inspect_kernel_full` plus simplified wrapper.
- **Dependencies/integration:** Consumed by boot/kernel tooling.
- **Risks:** `KERNEL_IMAGE_TYPE_UNKNOWN` can mean parse failure context-dependent if caller ignores errno.
- **Study notes:** Prefer full API when metadata fields are needed.

### `sources/base-system/systemd/src/shared/killall.c`
- **Purpose:** Implements broad process signaling for shutdown-style flows with exclusions and optional wait.
- **Key symbols/config:** `broadcast_signal()`, `killall()`, `ignore_proc()` filters (PID1, kernel threads, survivor cgroup xattr, argv `@`), `wait_for_children()`.
- **Dependencies/integration:** Uses `/proc` enumeration, pidref/cgroup/process helpers, signal masking, initrd awareness.
- **Risks:** Safety hinges on exclusion rules; racey process liveness checks are mitigated but unavoidable; global `kill(-1, SIGSTOP/SIGCONT)` is high impact.
- **Study notes:** Return value changes by mode: count signaled vs count still alive after timeout.

### `sources/base-system/systemd/src/shared/killall.h`
- **Purpose:** Exposes `broadcast_signal()` API.
- **Key symbols/config:** `int broadcast_signal(int sig, bool wait_for_exit, bool send_sighup, usec_t timeout);`
- **Dependencies/integration:** Used by shutdown/final-kill orchestration.
- **Risks:** Caller must choose timeout and `send_sighup` policy carefully.
- **Study notes:** `wait_for_exit=true` gives post-timeout survivor count.

### `sources/base-system/systemd/src/shared/label-util.c`
- **Purpose:** MAC labeling helpers wrapping SELinux/SMACK for file creation/fixup operations.
- **Key symbols/config:** `label_fix_full()`, `symlink_label()`, `mknodat_label()`, `btrfs_subvol_make_label()`, `mac_init[_lazy]()`.
- **Dependencies/integration:** Bridges `selinux-util`, `smack-util`, and filesystem operations.
- **Risks:** Must clear SELinux create context on all paths (implemented); behavior assumes only one MAC backend active at a time.
- **Study notes:** `label_path` allows relabel lookup key to differ from inode path.

### `sources/base-system/systemd/src/shared/label-util.h`
- **Purpose:** Declares shared labeling API and flags.
- **Key symbols/config:** `LabelFixFlags` (`LABEL_IGNORE_ENOENT`, `LABEL_IGNORE_EROFS`), convenience wrappers.
- **Dependencies/integration:** Re-exports basic label util header; used across file-creation codepaths.
- **Risks:** Flags alter failure handling, so caller error policy must be explicit.
- **Study notes:** `label_fix()` wrapper uses same path for inode and policy lookup.

### `sources/base-system/systemd/src/shared/libarchive-util.c`
- **Purpose:** Runtime dynamic loading of libarchive symbols with optional fallbacks for newer APIs.
- **Key symbols/config:** `dlopen_libarchive()`, large `DLSYM_PROTOTYPE` set, optional symbol resolution (`*_is_set`).
- **Dependencies/integration:** Uses `sd-dlopen`/`dlfcn-util`; consumers call `sym_*` wrappers.
- **Risks:** Symbol availability varies by libarchive version; fallback behavior must match expected semantics.
- **Study notes:** Build-time `HAVE_LIBARCHIVE` gates both stubs and functionality.

### `sources/base-system/systemd/src/shared/libarchive-util.h`
- **Purpose:** Exposes dynamically loaded libarchive symbol declarations and cleanup helpers.
- **Key symbols/config:** `extern DLSYM_PROTOTYPE(...)` declarations; cleanup macros for `archive_entry`/`archive`.
- **Dependencies/integration:** Includes archive headers only when feature-enabled.
- **Risks:** Header/library version skew handled by redundant decls and optional symbol loading.
- **Study notes:** Always ensure `dlopen_libarchive()` succeeded before using `sym_*` calls.

### `sources/base-system/systemd/src/shared/libaudit-util.c`
- **Purpose:** Runtime loading and usage policy for libaudit, including capability probing.
- **Key symbols/config:** `dlopen_libaudit()`, `use_audit()` caching/probing (`NETLINK_AUDIT` + `AUDIT_GET_FEATURE`), `open_audit_fd_or_warn()`.
- **Dependencies/integration:** Netlink socket probing, dynamically loaded audit API calls.
- **Risks:** Namespace-specific refusal (`-ECONNREFUSED`) disables audit use; partial platform support paths are nuanced.
- **Study notes:** `use_audit()` is policy-oriented (not just compile-time feature check).

### `sources/base-system/systemd/src/shared/libaudit-util.h`
- **Purpose:** Public interface for libaudit dynamic usage helpers.
- **Key symbols/config:** `dlopen_libaudit`, `use_audit`, `open_audit_fd_or_warn`, conditional exported audit log symbols.
- **Dependencies/integration:** Includes `<libaudit.h>` only under `HAVE_AUDIT`.
- **Risks:** Callers must handle `-EOPNOTSUPP` when feature absent.
- **Study notes:** Prefer `use_audit()` before costly audit setup paths.

### `sources/base-system/systemd/src/shared/libcrypt-util.c`
- **Purpose:** Password hashing/verification helpers with runtime libcrypt loading and compatibility shims.
- **Key symbols/config:** `make_salt()`, `hash_password()`, `test_password_one/many()`, `looks_like_hashed_password()`, `dlopen_libcrypt()`.
- **Dependencies/integration:** Uses `crypt_ra`, `crypt_gensalt_ra`, environment override `SYSTEMD_CRYPT_PREFIX`, secure memory erase for crypt data.
- **Risks:** Runtime SONAME differences handled by fallback search; unknown hashing method during verify returns non-match (not hard error except ENOMEM).
- **Study notes:** `looks_like_hashed_password()` intentionally allows leading `!` locked-password forms.

### `sources/base-system/systemd/src/shared/libcrypt-util.h`
- **Purpose:** Declares libcrypt utility APIs with compile-time fallback stubs.
- **Key symbols/config:** Hash/test APIs under `HAVE_LIBCRYPT`; stub `hash_password()` returns `-EOPNOTSUPP` otherwise.
- **Dependencies/integration:** Shared by user/account/password flows.
- **Risks:** Feature-gated API surface means caller must treat `-EOPNOTSUPP` as normal unsupported path.
- **Study notes:** `looks_like_hashed_password()` is always available, independent of libcrypt build flag.

