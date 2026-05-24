# Research: sources/base-system/systemd/src/tpm2-setup/tpm2-generator.c

Source group: `group-008864-47bdff0fd30e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/tpm2-setup/meson.build`
- **Purpose**: Build wiring for TPM2 setup components and NvPCR definition artifacts.
- **Important symbols/config**:
  - Adds executables/generator: `systemd-tpm2-setup`, `systemd-tpm2-clear`, `systemd-tpm2-swtpm`, `systemd-tpm2-generator`.
  - All gated by `ENABLE_BOOTLOADER`, `HAVE_OPENSSL`, `HAVE_TPM2`.
  - `systemd-tpm2-setup` explicitly depends on `libopenssl_cflags`.
  - Conditionally renders `.nvpcr` files from `nvpcr/*.nvpcr.in` via `jinja2_cmdline`.
- **Dependencies**: Meson templates (`libexec_template`, `generator_template`), OpenSSL build flags, Jinja2 command line tool.
- **Integration role**: Controls whether TPM2 feature set exists in the build and installs NvPCR policy files under `lib/nvpcr`.
- **Risks**:
  - Feature silently absent if any gate is off.
  - Missing/incorrect Jinja2 toolchain can break NvPCR artifact generation.
- **Study notes**:
  - Check where `nvpcr/*.nvpcr.in` are consumed at runtime (`setup_nvpcr()` in `tpm2-setup.c`).
  - Validate distro packaging installs `lib/nvpcr` path intact.

### `sources/base-system/systemd/src/tpm2-setup/tpm2-clear.c`
- **Purpose**: Request firmware-mediated TPM2 clear through PPI sysfs interface.
- **Important symbols/config**:
  - CLI option: `--graceful` to exit cleanly when full TPM2 support is unavailable.
  - Policy controls: env `SYSTEMD_TPM2_ALLOW_CLEAR`, kernel cmdline `systemd.tpm2_allow_clear` (default true when missing per helper mode).
  - Action: writes `"5"` to `/sys/class/tpm/tpm0/ppi/request`.
  - Emits structured message ID `SD_MESSAGE_TPM2_CLEAR_REQUESTED_STR`.
- **Dependencies**: `tpm2-util`, proc-cmdline parser, secure env parser, sysfs file write helper.
- **Integration role**: One-shot admin/boot helper to schedule TPM clear for next reboot confirmation flow in firmware.
- **Risks**:
  - Requires writable PPI node and platform firmware support.
  - Misconfiguration can disable clears unexpectedly.
  - `--graceful` can mask missing TPM capability in automation.
- **Study notes**:
  - Confirm expected PPI opcode `5` mapping on target firmware implementations.
  - Trace caller service/unit behavior on nonzero exits.

### `sources/base-system/systemd/src/tpm2-setup/tpm2-generator.c`
- **Purpose**: Early boot generator that pulls in `tpm2.target` wait point and optional software TPM unit.
- **Important symbols/config**:
  - Kernel cmdline keys: `systemd.tpm2_wait`, `systemd.tpm2_software_fallback`.
  - `generate_tpm_target_symlink()` adds `sysinit.target.wants/tpm2.target` when waiting is needed.
  - `generate_swtpm_symlink()` adds `systemd-tpm2-swtpm.service` when no hardware TPM and fallback requested.
  - Writes drop-ins to order ESP mounts before swtpm usage.
- **Dependencies**: generator framework, cmdline parser, EFI/initrd detection, executable lookup (`swtpm`), drop-in writer.
- **Integration role**: Bridges hardware/driver timing gaps and enables software TPM fallback path during boot graph construction.
- **Risks**:
  - Wrong cmdline values may delay or skip TPM sync.
  - Fallback depends on EFI + `swtpm` availability.
  - Userspace support gating can silently suppress both target and fallback.
- **Study notes**:
  - Validate actual generated symlinks/drop-ins under generator output dirs in initrd vs host.
  - Check interplay with units that `After=`/`Wants=` `tpm2.target`.

### `sources/base-system/systemd/src/tpm2-setup/tpm2-setup.c`
- **Purpose**: Main TPM2 provisioning tool: ensure SRK availability/export and initialize configured NvPCR indices.
- **Important symbols/config**:
  - CLI: `--tpm2-device=PATH|auto|list`, `--early=BOOL`, `--graceful`.
  - SRK storage paths:
    - PEM: `/run/systemd/tpm2-srk-public-key.pem`, `/var/lib/systemd/tpm2-srk-public-key.pem`
    - TPM2B_PUBLIC: `/run/systemd/...tpm2b_public`, `/var/lib/systemd/...tpm2b_public`
  - `setup_srk()` compares TPM SRK fingerprint vs saved runtime/persistent copies and updates as needed.
  - `setup_nvpcr()` enumerates `.nvpcr` definitions from `CONF_PATHS_NULSTR("nvpcr")`, sorts by priority, initializes in order.
  - Special mapped exits: `EX_PROTOCOL` (auth needed), `EX_UNAVAILABLE` (no NvPCR support), `EX_CANTCREAT` (NV space exhaustion).
- **Dependencies**: OpenSSL (`dlopen_libcrypto`, PEM/fingerprint), TPM2 ESAPI helpers, conf-file discovery, set/sort utilities, atomic file write helpers.
- **Integration role**:
  - Produces stable SRK public material for consumers.
  - Anchors boot measurement policy via NvPCR setup, including graceful degradation when NV space is tight.
- **Risks**:
  - Fingerprint mismatch handling is asymmetric: runtime mismatch is fatal, persistent mismatch is auto-replaced.
  - NV space exhaustion degrades by skipping lower-priority NvPCRs; policy completeness may vary by hardware.
  - Permission/auth failures can be non-fatal in boot paths (intentional), so monitoring must interpret exit codes correctly.
- **Study notes**:
  - Review unit `SuccessExitStatus=` usage to ensure mapped sysexits are treated as expected.
  - Cross-check `.nvpcr` priority definitions and whether defaults are acceptable when parsing fails.

### `sources/base-system/systemd/src/tpm2-setup/tpm2-swtpm.c`
- **Purpose**: Prepare and chain-exec `swtpm` with ESP-backed state and optional boot-secret-derived encryption key.
- **Important symbols/config**:
  - Boot secret source:
    - initrd: `/.extra/boot-secret`
    - host: `/run/systemd/stub/boot-secret`
  - Derives swtpm key via HMAC-SHA256 tag `"systemd swtpm tag v1"`; uses first 16 bytes, hex-encoded.
  - State directory: `/loader/swtpm` on ESP, resolved differently in initrd vs host.
  - `setup_swtpm()` manufactures TPM state only when empty; host refuses if initrd never initialized it (`ESTALE` path).
  - Executes `swtpm chardev --vtpm-proxy --tpm2 ...` and sets `READY=1` via `sd_notify` as workaround before `execv`.
- **Dependencies**: ESP discovery/chase helpers, HMAC/SHA256, secure file I/O, swtpm helper (`manufacture_swtpm`), systemd notify.
- **Integration role**: Implements software TPM runtime used by generator fallback path; preserves state on ESP across boots.
- **Risks**:
  - Missing boot secret downgrades to unencrypted TPM state (explicit warning only).
  - Requires reliable ESP access/mount ordering.
  - Transitional workaround comment indicates behavior tied to swtpm version expectations.
- **Study notes**:
  - Verify unit ordering from generator drop-ins ensures ESP availability before swtpm start.
  - Revisit FIXME once swtpm baseline in target distro reaches stated version.

