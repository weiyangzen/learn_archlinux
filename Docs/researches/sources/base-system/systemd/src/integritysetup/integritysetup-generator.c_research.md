# Research: sources/base-system/systemd/src/integritysetup/integritysetup-generator.c

Source group: `group-008678-f4530583d7ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/integritysetup/integrity-util.c`
- **Purpose:** Parses `integritytab`/CLI option strings into typed runtime settings for integrity device activation.
- **Important symbols/configuration:** `integrity_algorithm_table[]` maps user-facing names (`hmac-sha256`) to `IntegrityAlgorithm`; `parse_integrity_options()` handles `allow-discards`, `mode=journal|bitmap|direct`, `journal-watermark=`, `journal-commit-time=`, `data-device=`, `integrity-algorithm=`.
- **Dependencies:** `extract_first_word()` tokenization, `%` parsing (`parse_percent`), duration parsing (`parse_sec`), string-table conversion helpers, cryptsetup activate flags constants.
- **Integration role:** Shared parser used by both generator and runtime tool; generator uses it for validation, runtime uses it to set actual activation parameters.
- **Risks:** Unknown options/modes are only warned and ignored (possible silent misconfiguration); repeated options overwrite prior values; mode bits rely on correct bitmask transitions.
- **Study notes:** Important distinction between parser algorithm names and dm-integrity algorithm names (translated later in `integritysetup.c`).

### `sources/base-system/systemd/src/integritysetup/integrity-util.h`
- **Purpose:** Public header for integrity option parsing and algorithm enum.
- **Important symbols/configuration:** `IntegrityAlgorithm` enum (CRC/HMAC/PHMAC variants), invalid sentinel `_INTEGRITY_ALGORITHM_INVALID = -EINVAL`, `parse_integrity_options(...)` API, `DM_MAX_KEY_SIZE` set to `4096`.
- **Dependencies:** `shared-forward.h` for shared types like `usec_t`.
- **Integration role:** Contract between parser (`integrity-util.c`), generator, and main executable.
- **Risks:** `DM_MAX_KEY_SIZE` hard limit can reject larger key files; enum/string-table consistency is critical across translation tables.
- **Study notes:** `_INVALID` negative enum is intentionally used as “unset/invalid” state in runtime selection logic.

### `sources/base-system/systemd/src/integritysetup/integritysetup-generator.c`
- **Purpose:** systemd generator that reads `/etc/integritytab` (or `SYSTEMD_INTEGRITYTAB`) and emits per-volume `systemd-integritysetup@`-style units/symlinks at boot.
- **Important symbols/configuration:** `create_disk()` builds unit files and target dependencies; validates absolute `key_file`; validates options via `parse_integrity_options`; `add_integritytab_devices()` parses lines with `sscanf("%ms %ms %ms %ms", ...)`.
- **Dependencies:** generator helpers (`generator_open_unit_file`, `generator_add_symlink`), fstab option helpers, unit-name/path/specifier escaping, integrity option parser.
- **Integration role:** Converts static config file entries into boot-time service wiring (`integritysetup.target` / `remote-integritysetup.target`, mapper device requires links).
- **Risks:** Line parsing via `sscanf` is simple and may be sensitive to unusual whitespace/escaping expectations; unknown options pass with warnings (from parser) and still generate units; invalid key-file path aborts that entry.
- **Study notes:** `nofail` changes `requires` vs `wants`; `_netdev` shifts ordering to remote-fs targets; `noauto` suppresses target linkage but unit is still generated.

### `sources/base-system/systemd/src/integritysetup/integritysetup.c`
- **Purpose:** CLI/service backend for `systemd-integritysetup` attach/detach operations over libcryptsetup.
- **Important symbols/configuration:** Global args (`arg_activate_flags`, `arg_percent`, `arg_commit_time`, `arg_existing_data_device`, `arg_integrity_algorithm`); `dm_integrity_algorithm_table[]` maps enum to dm-integrity syntax (`hmac(sha256)`); `load_key_file()` enforces absolute path and secure bounded read (`DM_MAX_KEY_SIZE`).
- **Dependencies:** cryptsetup dynamic wrappers (`dlopen_cryptsetup`, `sym_crypt_*`), option parser from `integrity-util`, verb dispatcher framework, secure file IO utilities.
- **Integration role:** Executes `attach`/`detach` from generated unit `ExecStart/ExecStop`; applies parsed options into `crypt_params_integrity` and activation flags.
- **Risks:** Uses process-global argument state, so correctness depends on one-shot invocation model; default algorithm selection changes behavior based on presence of key (`HMAC_SHA256` vs `CRC32C`); option parse failures hard-stop activation.
- **Study notes:** `journal_commit_time` converted from `usec` to rounded-up seconds; separate data device is optional via `sym_crypt_set_data_device()`.

### `sources/base-system/systemd/src/integritysetup/meson.build`
- **Purpose:** Build wiring for integritysetup components.
- **Important symbols/configuration:** Guarded by `HAVE_LIBCRYPTSETUP`; builds `systemd-integritysetup` (from `integritysetup.c` + extracted `integrity-util.c`) and `systemd-integritysetup-generator` (linked with object set from main target).
- **Dependencies:** `libcryptsetup_cflags`, shared `libexec_template`/`generator_template`.
- **Integration role:** Ensures feature is only present when cryptsetup support exists; couples generator and executable into systemd build graph.
- **Risks:** Feature silently absent when libcryptsetup is unavailable (`subdir_done()`); any missing shared object linkage assumptions between generator and executable could surface at build time.
- **Study notes:** `extract` usage indicates shared source inclusion strategy instead of separate static library for this subdir.

