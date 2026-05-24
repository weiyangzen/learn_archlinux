# Research: sources/base-system/systemd/src/pcrlock/pcrlock-firmware.h

Source group: `group-008762-4087dad040c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/pcrlock/meson.build`

- **Purpose**: Build/install definition for `systemd-pcrlock` and its default `.pcrlock` component data files.
- **Important symbols/configuration**:
  - Hard build gate: exits subdir unless both `HAVE_OPENSSL` and `HAVE_TPM2` are enabled.
  - Registers one public libexec binary: `systemd-pcrlock` from `pcrlock.c` + `pcrlock-firmware.c`.
  - Installs many predefined policy fragments under `pcrlockdir` and subdirs (`*.pcrlock`, `*.pcrlock.d/*`).
- **Dependencies**: Meson deps `libopenssl_cflags` and `tpm2`.
- **Integration role**: Wires source files into systemd build graph and seeds runtime policy/component catalog consumed by `systemd-pcrlock`.
- **Risks**:
  - Feature gating can silently omit tool if OpenSSL/TPM2 toggles are off.
  - Installed file ordering/naming conventions are policy-critical; accidental rename/path drift changes behavior.
- **Study notes**:
  - Cross-check `pcrlockdir` origin in parent Meson.
  - Map installed filenames to `--location` window defaults in `pcrlock.c` (`760-`..`940-`).

---

## `sources/base-system/systemd/src/pcrlock/pcrlock-firmware.c`

- **Purpose**: Strict parser/validator for TPM2 firmware event log header and event stream (`TCG_PCR_EVENT2`).
- **Important symbols/configuration**:
  - `validate_firmware_header(...)`: validates TCG header, signature, algorithm table, vendor info sizing.
  - `validate_firmware_event(...)`: validates one event’s structural bounds, digest-count consistency, payload size, and returns iterator state.
  - `tcg_pcr_event2_digests_size(...)`: computes packed digest block size with overflow checks.
- **Dependencies**:
  - TPM/TCG structs from `tpm2-event-log.h` (via header).
  - OpenSSL digest metadata via `sym_EVP_*`.
  - systemd helpers: `unaligned_read_ne*`, `memeqzero`, structured logging/error helpers.
- **Integration role**: Defensive front-end for firmware log ingestion in `event_log_load_firmware()` (`pcrlock.c`).
- **Risks**:
  - Binary format parsing is offset-sensitive; any struct/layout mismatch breaks validation.
  - Unknown/unimplemented hash algs are tolerated for some checks, but digest-size mismatch is fatal.
- **Study notes**:
  - Verify behavior with logs where algorithm order differs between header and records (handled later in `pcrlock.c`).
  - Review error semantics (`EBADMSG`) for user-visible diagnostics.

---

## `sources/base-system/systemd/src/pcrlock/pcrlock-firmware.h`

- **Purpose**: Public interface for firmware log validation helpers used by `systemd-pcrlock`.
- **Important symbols/configuration**:
  - Declares `validate_firmware_header(...)` and `validate_firmware_event(...)`.
- **Dependencies**:
  - Includes `shared-forward.h` and `tpm2-event-log.h` for type definitions.
- **Integration role**: Contract boundary between generic firmware parser (`pcrlock-firmware.c`) and higher-level event-log processing (`pcrlock.c`).
- **Risks**:
  - API relies on caller-managed lifetime/pointer arithmetic (`ret_first`, `ret_next_event`, payload pointers).
- **Study notes**:
  - Keep header and C implementation tightly synchronized on constness and size semantics.

---

## `sources/base-system/systemd/src/pcrlock/pcrlock.c`

- **Purpose**: Main `systemd-pcrlock` CLI/Varlink implementation for:
  - reading firmware/userspace TPM event logs,
  - validating/recomputing PCR state,
  - mapping records to `.pcrlock` components/variants,
  - predicting future PCRs,
  - generating/removing TPM2-backed policy and helper lock files.
- **Important symbols/configuration**:
  - Global args: `arg_pcr_mask`, `arg_components`, `arg_location_start/end`, `arg_pcrlock_path`, `arg_policy_path`, `arg_nv_index`, `arg_recovery_pin`, etc.
  - Default protected PCR set: `DEFAULT_PCR_MASK` (explicitly excludes PCR12 loop risk).
  - Core data model: `EventLog`, `EventLogRecord`, `EventLogRecordBank`, `EventLogComponent`, `EventLogComponentVariant`, `EventLogRegister`.
  - Major pipelines:
    - `event_log_load_and_process()` (load logs, read PCRs, calculate, validate, choose primary alg, load/map components).
    - `make_policy()` (predict -> compute policy digest -> write NV index -> serialize policy JSON/boot credential).
  - Command surface via `VERB_*`: `show-log`, `cel`, `predict`, `make-policy`, many `lock-*` / `unlock-*`, `is-supported`.
  - Varlink methods: `ReadEventLog`, `MakePolicy`, `RemovePolicy`.
- **Dependencies**:
  - Broad systemd internal stack (`sd-json`, `sd-varlink`, file/path/table helpers, EFI/GPT/PE utilities, TPM2 utility layer).
  - OpenSSL EVP via lazy `dlopen_libcrypto`.
  - TPM2 runtime operations (`tpm2_context`, PCR read, policy sessions, NV index management, sealing/unsealing).
- **Integration role**:
  - Acts as orchestrator between measured boot evidence, component definitions (`/etc|run|var/lib|usr*/pcrlock.d`), and TPM policy state.
  - Produces both human/JSON diagnostics and persistent machine-readable policy artifacts.
- **Risks**:
  - High complexity and many trust boundaries (firmware binary logs, JSON logs, filesystem component sets, TPM state).
  - Recursive variant matching/prediction can grow combinatorially (`variants^components`), with explicit overflow checks but potential runtime cost.
  - Policy update path is security-sensitive: NV/SRK blobs, PIN handling, auth policy sequencing, and recovery behavior must remain consistent.
  - Multiple `FIXME`s indicate known gaps (e.g., separator prevalidation, richer authority verification).
- **Study notes**:
  - Start from `run()` → `dispatch_verb()` and trace one verb end-to-end (`show-log`, then `make-policy`).
  - Focus on invariant checks around `event_payload_valid`, `event_log_pcr_mask_checks_out`, and `event_log_reduce_to_safe_pcrs`.
  - Compare lock generators (`lock-firmware-*`, `lock-secureboot-*`, `lock-gpt`, `lock-uki`) to understand which PCR semantics each assumes.

