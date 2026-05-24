# Research: sources/base-system/cryptsetup/lib/utils_benchmark.c

Source group: `group-001248-6856c5c12608`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/lib/setup.c`

- **Purpose**: Core libcryptsetup orchestration unit. Owns `crypt_device` lifecycle and almost all high-level operations: init/load/format/activate/suspend/resume/resize/deactivate, keyslot/token APIs, metadata flags, and runtime queries.
- **Important symbols/configuration**:
  - `struct crypt_device`: central state object; union `u.*` stores type-specific headers/params (`luks1`, `luks2`, `plain`, `verity`, `integrity`, `bitlk`, `fvault2`, etc.).
  - Type guards: `isLUKS1/2`, `isVERITY`, `isINTEGRITY`, etc.; policy gates `_onlyLUKS*`, `_onlyLUKS2*`.
  - Global library knobs: `_debug_level`, `_metadata_locking`, `_kernel_keyring_supported`, `_vk_via_keyring`.
  - Key APIs: `crypt_load`, `crypt_format`, `crypt_activate_by_keyslot_context`, `crypt_resume_by_keyslot_context`, `crypt_keyslot_add_*`, `crypt_suspend`, `crypt_resize`, `crypt_deactivate_by_name`.
- **Dependencies**:
  - Heavy internal module coupling: `luks1/luks.h`, `luks2/luks2.h`, `verity`, `tcrypt`, `integrity`, `bitlk`, `fvault2`, OPAL (`luks2/hw_opal`), DM backend helpers, keyring helpers, RNG/backend init.
- **Integration role**:
  - Acts as facade between callers (CLI or other consumers) and backend implementations for format-specific logic plus device-mapper table management.
  - Normalizes behavior across formats while preserving format-specific constraints (e.g., LUKS2 requirements, OPAL segment handling, verity readonly behavior).
- **Risks / sharp edges**:
  - Very large, stateful file with many cross-branch error paths; easy regression surface.
  - Multiple global mutable flags; potential thread-safety/ordering concerns for multi-context use.
  - Complex partial-failure cleanup (OPAL setup, DM reload/suspend/resume sequences, reencryption flows); correctness depends on careful rollback.
  - Several explicit `FIXME` comments indicate incomplete or legacy compatibility behavior (notably verity/init and integrity info fields).
  - Security-sensitive key handling is present and careful, but changes must preserve zeroization/ownership semantics.
- **Study notes**:
  - Best read by flows: `crypt_init*` → `crypt_load` → `crypt_activate*` and `crypt_format*` families.
  - Build a flag matrix for `CRYPT_ACTIVATE_*`, `CRYPT_REQUIREMENT_*`, and keyring settings.
  - Track ownership/cleanup of `volume_key` and DM target objects (`dm_targets_free`) to avoid leaks or double frees.

---

## FILE: `sources/base-system/cryptsetup/lib/utils.c`

- **Purpose**: Misc runtime helpers: system memory/CPU queries, swap detection, process priority tuning, keyfile ingestion, kernel version parsing, and small string utilities.
- **Important symbols/configuration**:
  - `crypt_getphysmemory_kb`, `crypt_getphysmemoryfree_kb`, `crypt_swapavailable`.
  - `crypt_process_priority` raises/restores niceness for expensive operations.
  - `crypt_keyfile_device_read` is key input path with offset support, newline-stop behavior, size caps, and terminal read rejection.
  - `kernel_version`, `crypt_string_in`, `crypt_strcmp`.
- **Dependencies**:
  - POSIX syscalls (`sysconf`, `open/read/lseek/stat`, `setpriority`, `uname`) and internal safe alloc/read helpers.
- **Integration role**:
  - Supports PBKDF benchmarking and key acquisition paths used by activation/keyslot operations.
- **Risks / sharp edges**:
  - Keyfile behavior differs for regular file vs stream; offset/size mismatch returns errors that callers must handle.
  - Unlimited-read mode is bounded by internal default max; callers relying on “read all” need awareness.
- **Study notes**:
  - Validate keyfile flags (`CRYPT_KEYFILE_STOP_EOL`) in caller flows.
  - Check how error codes (`-EPIPE`, `-EINVAL`, `-ENOMEM`) are surfaced to UX.

---

## FILE: `sources/base-system/cryptsetup/lib/utils_benchmark.c`

- **Purpose**: Benchmark helpers for cipher throughput and PBKDF cost calibration.
- **Important symbols/configuration**:
  - `crypt_benchmark`: allocates aligned buffer, random key/IV, runs `crypt_cipher_perf_kernel`.
  - `crypt_benchmark_pbkdf`: adjusts memory limits, temporarily raises process priority, runs `crypt_pbkdf_perf`.
  - `crypt_benchmark_pbkdf_internal`: policy wrapper; PBKDF2 uses 1s sample then scales iterations.
- **Dependencies**:
  - Crypto backend/RNG init (`init_crypto`, `crypt_random_get`) plus PBKDF/cipher backend perf APIs.
- **Integration role**:
  - Feeds calibrated PBKDF iteration/memory settings used during format/keyslot operations.
- **Risks / sharp edges**:
  - Benchmark-derived values depend on runtime system load and memory availability.
  - PBKDF2 interpolation logic must stay consistent with upstream policy expectations.
- **Study notes**:
  - Trace callers of `crypt_benchmark_pbkdf_internal` to understand when cached iteration values are reused.

---

## FILE: `sources/base-system/cryptsetup/lib/utils_blkid.c`

- **Purpose**: Wrapper layer around `libblkid` for probing/wiping partition/superblock signatures with compile-time fallback stubs.
- **Important symbols/configuration**:
  - `struct blkid_handle { fd, probe }`.
  - Probe-chain configurators: `blk_set_chains_for_wipes/full_print/superblocks/fast_detection`.
  - Filtering helpers: `blk_superblocks_filter_luks`, `blk_superblocks_only_luks`.
  - Wipe path: `blk_do_wipe` uses native `blkid_do_wipe` when available, else manual magic overwrite.
- **Dependencies**:
  - Optional dependency on `libblkid` (`#if HAVE_BLKID`) and optional API variants (`HAVE_BLKID_WIPE`, `HAVE_BLKID_STEP_BACK`).
- **Integration role**:
  - Used for safe detection and metadata signature cleanup around formatting and probing workflows.
- **Risks / sharp edges**:
  - Feature matrix varies by build flags; behavior differs substantially when blkid support is missing.
  - Fallback wipe path has stricter assumptions (requires fd/sector size, parses magic offsets).
- **Study notes**:
  - When debugging probe mismatches, confirm which compile-time branch is active in the build.

---

## FILE: `sources/base-system/cryptsetup/lib/utils_blkid.h`

- **Purpose**: Public internal header declaring blkid utility abstraction.
- **Important symbols/configuration**:
  - `blk_probe_status` enum (`PRB_OK`, `PRB_EMPTY`, `PRB_AMBIGUOUS`, `PRB_FAIL`).
  - Init/probe/filter/wipe/query APIs and warning about `blk_init_by_fd` resetting file offset.
- **Dependencies**:
  - Minimal (`sys/types.h`); implementation-dependent on `utils_blkid.c`.
- **Integration role**:
  - Stable interface for other library components to use blkid features without direct blkid coupling.
- **Risks / sharp edges**:
  - Callers must respect probe-handle lifetime and fd offset side effects.
- **Study notes**:
  - Pair header with compile-time stubs in `.c` to understand `-ENOTSUP` behavior paths.

---

## FILE: `sources/base-system/cryptsetup/lib/utils_crypt.c`

- **Purpose**: Cipher/integrity/PBKDF parsing plus binary/hex conversions and dm-crypt CAPI normalization.
- **Important symbols/configuration**:
  - Parsers: `crypt_parse_name_and_mode`, `crypt_parse_hash_integrity_mode`, `crypt_parse_integrity_mode`, `crypt_parse_pbkdf`.
  - Constant-time-ish hex decode helpers (`hex_to_bin`) and converters (`crypt_hex_to_bytes`, `crypt_bytes_to_hex`).
  - `crypt_capi_to_cipher` translates `capi:` specs to dm-crypt style strings.
  - `crypt_is_cipher_null` utility for null-cipher checks.
- **Dependencies**:
  - Standard C/POSIX and libcryptsetup constants from `utils_crypt.h`.
- **Integration role**:
  - Shared parser/codec layer consumed broadly by setup, activation, and metadata handling code.
- **Risks / sharp edges**:
  - Parser permissiveness/normalization choices directly affect compatibility and validation.
  - `crypt_capi_to_cipher` has many string-shape branches; malformed inputs can be subtle.
- **Study notes**:
  - Good target for focused unit tests (valid/invalid mode strings, integrity aliases, capi conversions, hex edge cases).

---

## FILE: `sources/base-system/cryptsetup/lib/utils_crypt.h`

- **Purpose**: Declarations and constants for crypto utility helpers.
- **Important symbols/configuration**:
  - Size/limit macros: `MAX_CIPHER_LEN`, `MAX_CAPI_LEN`, `MAX_INTEGRITY_LEN`, keyring/keyfile counts.
  - Function declarations for parse, hex conversion, logging, and CAPI translation helpers.
- **Dependencies**:
  - Exposes `struct crypt_device` forward decl and standard types (`bool`, `ssize_t` via includes in consumers).
- **Integration role**:
  - Central contract for parser/conversion helpers reused across libcryptsetup.
- **Risks / sharp edges**:
  - Macro limits are ABI-relevant assumptions for buffer sizing in callers.
- **Study notes**:
  - Keep macro values aligned with parser format strings and buffer allocations in `utils_crypt.c`.

