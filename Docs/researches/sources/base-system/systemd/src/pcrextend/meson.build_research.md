# Research: sources/base-system/systemd/src/pcrextend/meson.build

Source group: `group-008761-afcfdbacf38f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/pcrextend/meson.build`
**Purpose**
- Registers `systemd-pcrextend` as a libexec binary in systemd’s Meson build graph.

**Important configuration/symbols**
- Adds one `executables` entry via `libexec_template`.
- Binary name: `systemd-pcrextend`.
- Build `conditions` gate compilation to environments with:
  - `HAVE_BLKID`
  - `ENABLE_BOOTLOADER`
  - `HAVE_OPENSSL`
  - `HAVE_TPM2`
- Source list: `pcrextend.c`.
- Extra deps/cflags: `libopenssl_cflags`, `tpm2`.

**Dependencies and integration role**
- Integrates with systemd’s feature-flagged build, only enabling when TPM2 + OpenSSL + bootloader support are present.
- Positions the tool as boot/security-measurement-related functionality (not always built).

**Risks / study notes**
- Feature gating can make runtime behavior differ across distros/build profiles; test matrix should include both enabled/disabled builds.
- `libopenssl_cflags` and TPM2 linkage imply crypto/firmware ABI sensitivity across platforms.

---

### `sources/base-system/systemd/src/pcrextend/pcrextend.c`
**Purpose**
- Implements `systemd-pcrextend`: extends TPM2 PCRs or NvPCRs with user-supplied or derived measurement data.
- Supports both CLI invocation and Varlink RPC service mode.

**Important symbols / behavior**
- Global argument state: `arg_pcr_mask`, `arg_nvpcr_name`, `arg_banks`, `arg_tpm2_device`, `arg_graceful`, `arg_file_system`, `arg_machine_id`, `arg_product_id`, `arg_varlink`, `arg_early`, `arg_event_type`.
- CLI parser (`parse_argv`) handles:
  - measurement source modes: positional `WORD`, `--file-system`, `--machine-id`, `--product-id` (mutually exclusive)
  - target selection: `--pcr` mask and `--nvpcr` name (mutually exclusive)
  - crypto bank selection: `--bank` (validated via OpenSSL digest lookup)
  - TPM device and behavior: `--tpm2-device`, `--graceful`, `--early`
  - event metadata: `--event-type`
- Default routing logic if target not explicitly set:
  - filesystem/machine-id -> PCR 15 (`TPM2_PCR_SYSTEM_IDENTITY`)
  - plain word -> PCR 11 (`TPM2_PCR_KERNEL_BOOT`)
  - product-id -> NvPCR `"hardware"`
- Core execution:
  - `extend_pcr_now()` for PCR banks/indexes
  - `extend_nvpcr_now()` for NvPCR, with lazy init on `-ENETDOWN` via anchor secret
- Safety/logging helper:
  - `escape_and_truncate_data()` limits logged measurement string to `EXTENSION_STRING_SAFE_LIMIT` (1024) with C-escaping.
- Varlink path:
  - `vl_server()` registers `io.systemd.PCRExtend.Extend`
  - `vl_method_extend()` validates JSON args (`pcr` vs `nvpcr`, `text` vs `data`) and dispatches measurement.

**Dependencies**
- systemd internal subsystems: varlink, JSON, option parsing, logging, table formatting, EFI loader checks.
- TPM2 stack (`tpm2_*` helpers and context management).
- OpenSSL dynamic loading for digest/bank normalization.
- Measurement-word providers: `pcrextend_file_system_word`, `pcrextend_machine_id_word`, `pcrextend_product_id_word`.

**Integration role**
- User-space continuation of measured boot flow, conditionally executed based on EFI measured OS status (`efi_measured_os()`).
- Emits structured journal records (`SD_MESSAGE_TPM_PCR_EXTEND_STR`, `SD_MESSAGE_TPM_NVPCR_EXTEND_STR`) for auditability.
- Serves as both command tool and privileged local RPC endpoint (root-only + myself-only varlink server flags).

**Risks**
- Global mutable arg state is simple but non-reentrant; safe for single-process CLI, less ideal for future library reuse.
- Default target/event behavior is nuanced; misconfiguration risk if callers assume different defaults.
- `--graceful` exits only when TPM2 is “mostly unsupported”; partial TPM issues may still fail later.
- NvPCR auto-init path depends on anchor secret acquisition and early-boot sync mode; boot-stage differences can affect behavior.
- Measurement skip when `efi_measured_os()` says disabled may surprise operators expecting unconditional extension.

**Study notes**
- Trace decision chain: `parse_argv()` defaults -> `run()` mode selection -> `efi_measured_os()` gate -> PCR/NvPCR extend.
- Review corresponding Varlink interface definition (`varlink-io.systemd.PCRExtend.h`) for full RPC schema/contracts.
- Compare TPM event types and PCR constants with `tpm2-pcr.h` to understand policy intent (phase vs identity vs hardware).

