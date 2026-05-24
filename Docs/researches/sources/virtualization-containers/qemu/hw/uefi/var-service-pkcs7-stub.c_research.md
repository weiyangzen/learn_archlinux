# Research: sources/virtualization-containers/qemu/hw/uefi/var-service-pkcs7-stub.c

Source group: `group-036335-4494f1ce83e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/Kconfig`
- **Purpose:** Build-time gate for UEFI variable service support.
- **Key config:** `UEFI_VARS` is a `bool`, default-enabled on `X86_64`, `AARCH64`, `RISCV64`, `LOONGARCH64`.
- **Dependencies:** Architecture symbols from QEMU Kconfig.
- **Integration role:** Controls whether `var-service-*` sources are compiled (used by `meson.build`).
- **Risks:** Non-listed architectures require explicit enablement or feature is absent.
- **Study notes:** Trace this symbol into Meson `CONFIG_UEFI_VARS` checks.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/LIMITATIONS.md`
- **Purpose:** Documents known design constraints.
- **Key constraints:** Little-endian hosts only; 64-bit guests only.
- **Dependencies:** Assumes direct struct access in guest RAM and `UINTN -> uint64_t`.
- **Integration role:** Explains why code can use little-endian device ops and 64-bit assumptions.
- **Risks:** Porting to big-endian host or 32-bit guest will need broad data model/endian fixes.
- **Study notes:** Cross-check these assumptions in MMIO ops and auth/data structure parsing.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/hardware-info.c`
- **Purpose:** Publishes hardware descriptors for firmware via fw_cfg file `etc/hardware-info`.
- **Important symbols:** `hardware_info_register()`, `HARDWARE_INFO_HEADER`, static `blob/blobsize`.
- **Dependencies:** `fw_cfg_find()`, `fw_cfg_modify_file()`, GLib allocation, LE conversion (`cpu_to_le64`).
- **Integration role:** Aggregates multiple records into one blob; consumed by edk2 `HardwareInfoLib`.
- **Risks:** Global mutable blob state; no explicit thread safety; payload endianness handled by caller.
- **Study notes:** Check all call sites for record layout/endian correctness.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/meson.build`
- **Purpose:** Defines hw/uefi compilation units and optional variable-service module.
- **Important config:** Always builds `hardware-info.c` and `ovmf-log.c`; `CONFIG_UEFI_VARS` gates variable service files.
- **Dependencies:** `gnutls` toggles `var-service-pkcs7.c` vs `var-service-pkcs7-stub.c`.
- **Integration role:** Registers module group `hw-uefi` with `vars` source set.
- **Risks:** Without GnuTLS, authenticated variable updates are effectively disabled by stub.
- **Study notes:** Build matrix should include `gnutls on/off` behavior tests.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/ovmf-log.c`
- **Purpose:** Exposes OVMF/edk2 memory debug log through QMP/HMP.
- **Important symbols:** `find_ovmf_log_range()`, `find_ovmf_log()`, `qmp_query_firmware_log()`, `hmp_info_firmware_log()`, `MEM_DEBUG_LOG_HDR`.
- **Dependencies:** DMA memory reads, machine-type checks (`x86`, `virt/aarch64`), QAPI `FirmwareLog`.
- **Integration role:** Locates circular log buffer in guest RAM, extracts range, returns base64 log + firmware version.
- **Risks:** Arch/machine-specific scanning windows; malformed header offsets are validated but magic/header trust is limited; max output capped at 1 MiB.
- **Study notes:** Verify behavior across early/late OVMF phases and wrapped buffer cases.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/trace-events`
- **Purpose:** Declares tracepoints for UEFI register IO, variable ops, policy decisions, and events.
- **Important symbols:** `uefi_reg_read/write`, `uefi_variable`, `uefi_status`, `uefi_vars_*`.
- **Dependencies:** QEMU trace generation pipeline.
- **Integration role:** Observability hooks used throughout `var-service-*` and core device handlers.
- **Risks:** Sensitive variable names/UUIDs may appear in traces.
- **Study notes:** Enable traces during protocol/debug-policy investigations.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/trace.h`
- **Purpose:** Local wrapper include for generated trace header.
- **Important symbols:** Includes `trace/trace-hw_uefi.h`.
- **Dependencies:** Generated trace artifacts from `trace-events`.
- **Integration role:** Single include used by multiple UEFI source files.
- **Risks:** Build breaks if trace generation step is misconfigured.
- **Study notes:** Minimal file; important only as include indirection.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-auth.c`
- **Purpose:** Implements secure-boot/authenticated-variable policy and initialization logic.
- **Important symbols:** `uefi_vars_check_auth_2()`, `uefi_vars_check_secure_boot()`, `uefi_vars_auth_init()`, PK/KEK/db/dbx name constants.
- **Dependencies:** Variable store helpers, GUID constants, PKCS7 verifier (`uefi_vars_check_pkcs7_2`), JSON persistence.
- **Integration role:** Enforces authenticated write semantics and initializes SetupMode/SecureBoot/CustomMode/VendorKeys vars.
- **Risks:** Security-sensitive state machine; behavior depends on `force_secure_boot`/`disable_custom_mode`; incorrect PK/KEK/db chain handling would weaken trust.
- **Study notes:** Follow update path from `set-variable` to this file for auth and timestamp checks.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-core.c`
- **Purpose:** Core emulated UEFI variable device transport, command dispatch, reset, and migration state.
- **Important symbols:** `vmstate_uefi_vars`, `uefi_vars_cmd_mm()`, `uefi_vars_read/write()`, `uefi_vars_hard_reset()`.
- **Dependencies:** DMA/PIO buffers, protocol handlers (`vars` and `policy`), pcap logging, tracepoints.
- **Integration role:** MMIO frontend that accepts MM protocol buffers and routes by `mm_header.guid`.
- **Risks:** Buffer-size arithmetic is critical; partial protocol misuse can corrupt request handling; event flags influence access control.
- **Study notes:** Understand register protocol (`CMD_STS`, buffer address/size, PIO transfer) before debugging guest/firmware failures.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-guid.c`
- **Purpose:** Central GUID constants for namespaces, cert types, MM protocol handlers, and event groups.
- **Important symbols:** `EfiGlobalVariable`, `EfiCertTypePkcs7Guid`, `EfiSmmVariableProtocolGuid`, `VarCheckPolicyLibMmiHandlerGuid`, event GUIDs.
- **Dependencies:** `UUID_LE` macros and QEMU UUID type.
- **Integration role:** Shared identity map used by auth, variable protocol, and core dispatch.
- **Risks:** Any GUID mismatch breaks protocol interoperability with edk2.
- **Study notes:** Use as authoritative mapping when correlating firmware requests.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-json.c`
- **Purpose:** Persist/load non-volatile varstore as JSON via QAPI objects.
- **Important symbols:** `uefi_vars_json_init/save/load()`, `uefi_vars_to_qapi()`, `uefi_vars_from_qapi()`.
- **Dependencies:** QAPI UEFI schema visitors, QObject JSON parser/serializer, file IO.
- **Integration role:** Durable backing store for non-volatile variables across runs.
- **Risks:** Serialization uses ASCII conversion for UCS-2 names (non-ASCII lossy as `?`); malformed hex strings can degrade load correctness.
- **Study notes:** Validate compatibility with external tools listed in header comments.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-pcap.c`
- **Purpose:** Optional packet capture of MM variable traffic.
- **Important symbols:** `LINKTYPE_EDK2_MM`, `TYPE_RESET/REQUEST/REPLY`, `uefi_vars_pcap_*`.
- **Dependencies:** QEMU pcap structs, host file IO/time.
- **Integration role:** Emits request/response/reset records for offline protocol debugging.
- **Risks:** Captures variable payloads, potentially sensitive keys/certs.
- **Study notes:** Confirm capture consumers understand custom link type `302`.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-pkcs7-stub.c`
- **Purpose:** Fallback when GnuTLS is unavailable.
- **Important symbols:** `uefi_vars_check_pkcs7_2()` stub returns `EFI_WRITE_PROTECTED`.
- **Dependencies:** None beyond shared headers/types.
- **Integration role:** Keeps build working while disabling authenticated updates.
- **Risks:** Secure-boot key enrollment/authenticated var updates will fail by design.
- **Study notes:** Expect different runtime behavior between gnutls-enabled and stub builds.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-pkcs7.c`
- **Purpose:** PKCS#7 verification for authenticated variable writes.
- **Important symbols:** `build_signed_data()`, `wrap_pkcs7()`, `build_trust_list_sb()`, `build_trust_list_authvar()`, `uefi_vars_check_pkcs7_2()`.
- **Dependencies:** GnuTLS PKCS7/X509/crypto APIs, signature-list parser.
- **Integration role:** Validates signature over canonical signed payload; produces digest binding for non-secure-boot auth vars.
- **Risks:** Time validity checks intentionally disabled in verify flags; crypto parsing failures become security violations/write failures.
- **Study notes:** Compare canonical payload construction with UEFI spec §8.2.2 and edk2 behavior.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-policy.c`
- **Purpose:** Implements variable policy protocol (`VarCheckPolicyLibMmiHandler`) and enforcement.
- **Important symbols:** `uefi_vars_policy_check()`, `uefi_vars_mm_check_policy_proto()`, `uefi_vars_add_policy()`, wildcard `#` matching.
- **Dependencies:** VMState migration for policy entries, string helpers, trace hooks.
- **Integration role:** Applies size/attribute/lock constraints (including lock-on-var-state) after `EndOfDxe`.
- **Risks:** Policy entry parsing and offsets are security-critical; debug printing to stderr may expose variable metadata.
- **Study notes:** Priority ordering (`hashmarks`, exact vs wildcard) is key to rule selection behavior.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-siglist.c`
- **Purpose:** Parse, deduplicate, and regenerate EFI signature database blobs.
- **Important symbols:** `uefi_vars_siglist_parse()`, `uefi_vars_siglist_blob_size()`, `uefi_vars_siglist_blob_generate()`.
- **Dependencies:** GUID constants for x509/sha256 list types, QTAILQ containers.
- **Integration role:** Supports append-write merge and trust-list construction for secure-boot databases.
- **Risks:** Malformed list data causes early parse stop; unknown list types are warned and skipped.
- **Study notes:** Verify dedupe semantics match firmware expectations for repeated cert/hash entries.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-sysbus.c`
- **Purpose:** SysBus device wrapper/type registration for UEFI vars service, with generic and x64 variants.
- **Important symbols:** `TYPE_UEFI_VARS_SYSBUS`, `TYPE_UEFI_VARS_X64`, properties (`size`, `jsonfile`, `pcapfile`, secure-boot flags, `use-pio`).
- **Dependencies:** SysBus/QOM, VMState, core var-service init/realize/reset, hardware-info registration.
- **Integration role:** Exposes MMIO device to machine; x64 variant advertises fixed MMIO via `etc/hardware-info`.
- **Risks:** Fixed x64 MMIO (`0xfef10000`) must match firmware expectations.
- **Study notes:** Distinguish discovery path: FDT (generic) vs fw_cfg hardware-info (x64).

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-utils.c`
- **Purpose:** Shared helpers for UCS-2 strings, EFI time comparison, and trace formatting.
- **Important symbols:** `uefi_str_is_valid()`, `uefi_str_equal_ex()`, `uefi_ucs2_to_ascii()`, `uefi_time_compare()`, `uefi_trace_*`.
- **Dependencies:** Ctype `isxdigit`, UUID formatting, trace events.
- **Integration role:** Common validation/comparison logic used by policy and variable protocol paths.
- **Risks:** ASCII conversion is lossy; wildcard matching assumes hex-digit semantics for `#`.
- **Study notes:** String validation rules directly impact policy registration and variable lookup correctness.

### FILE: `sources/virtualization-containers/qemu/hw/uefi/var-service-vars.c`
- **Purpose:** Implements `EfiSmmVariableProtocol` operations and variable lifecycle/storage policy.
- **Important symbols:** `uefi_vars_mm_vars_proto()`, `uefi_vars_mm_set_variable()`, `uefi_vars_mm_get_variable()`, `append_write()`, VMState descriptors.
- **Dependencies:** Auth module, policy module, JSON persistence, siglist merge logic, trace.
- **Integration role:** Main functional backend for get/set/enumerate/query info/lock variable requests.
- **Risks:** Most security-critical path (auth checks, timestamp monotonicity, digest continuity, policy enforcement, storage quota); protocol size checks must remain exact.
- **Study notes:** For debugging writes, follow flow: parse request -> build `new_var` -> auth/policy/secure-boot checks -> optional append merge -> storage accounting -> commit/save.

