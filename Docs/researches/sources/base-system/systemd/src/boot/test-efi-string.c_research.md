# Research: sources/base-system/systemd/src/boot/test-efi-string.c

Source group: `group-008594-0905274bd71e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/boot/pe.h`
- **Purpose:** Declares PE section metadata types and PE parsing/query APIs used by boot components to locate embedded UKI sections.
- **Important symbols/config:** `PE_CODE`, `PE_EXECUTE`; raw `PeSectionHeader`; sanitized `PeSectionVector`; `PE_SECTION_VECTOR_IS_SET()`.
- **Dependencies:** `efi.h` types (`EFI_STATUS`, `EFI_FILE`).
- **Integration role:** Shared contract for section discovery (`pe_section_table_*`, `pe_locate_profile_sections`, `pe_memory_locate_sections`) and kernel PE checks.
- **Risks:** Callers must trust that implementations validate offsets/sizes; misuse of `memory_offset/file_offset` can become OOB reads.
- **Study notes:** Follow implementations of declared APIs to confirm all integer-overflow and bounds checks.

### FILE: `sources/base-system/systemd/src/boot/random-seed.c`
- **Purpose:** Builds/rotates boot-time random seed material, writes `\loader\random-seed`, and installs Linux EFI random-seed config table.
- **Important symbols/config:** Size bounds (`RANDOM_MAX_SIZE_MIN/MAX`), `HASH_LABEL`, `DESIRED_SEED_SIZE`; entropy inputs: previous EFI table, UEFI RNG, `LoaderSystemToken`, seed file, monotonic counter, `GetTime()`.
- **Dependencies:** EFI vars/files/protocols, SHA256, secure-boot policy (`secure_boot_enabled()`), Linux seed table struct.
- **Integration role:** Called by stub to ensure kernel receives fresh entropy and to avoid replay across cloned images.
- **Risks:** Security behavior is intentionally strict in Secure Boot if EFI RNG unavailable and not previously seeded; file-driver fragility handled conservatively (zeroing tail instead of truncation). Must preserve zeroization paths (`explicit_bzero_safe`).
- **Study notes:** The two-output derivation (`hash_key||0` for file, `hash_key||1` for EFI table) is clean domain separation worth retaining.

### FILE: `sources/base-system/systemd/src/boot/random-seed.h`
- **Purpose:** Public interface for random-seed processing and EFI config-table payload format.
- **Important symbols/config:** `struct linux_efi_random_seed { uint32_t size; uint8_t seed[]; }`; `LINUX_EFI_RANDOM_SEED_TABLE_GUID`; `process_random_seed()`.
- **Dependencies:** `efi.h`.
- **Integration role:** Used by stub and any component needing to read/write the Linux EFI random seed table.
- **Risks:** Flexible array means allocation must always include `offsetof(..., seed)+size`.
- **Study notes:** GUID consistency with kernel consumers is critical ABI.

### FILE: `sources/base-system/systemd/src/boot/secure-boot.c`
- **Purpose:** Secure Boot state detection, key enrollment workflow, and temporary security protocol override hooks for image validation.
- **Important symbols/config:** `secure_boot_enabled()`, `secure_boot_mode()`, `secure_boot_enroll_at()`, custom mode toggles, `install_security_override()/uninstall_security_override()`.
- **Dependencies:** EFI variable APIs, console I/O, security arch protocols, hypervisor detection.
- **Integration role:** Protects/controls trust policy and enables shim-era compatibility for loading images under Secure Boot.
- **Risks:** Security protocol override is explicitly a hack against firmware-owned objects; cleanup correctness is critical. Enrollment path can alter PK/KEK/db state and intentionally forces reboot/shutdown to reset PCR7 expectations.
- **Study notes:** TODO indicates override path should disappear when old shim versions are dropped.

### FILE: `sources/base-system/systemd/src/boot/secure-boot.h`
- **Purpose:** Types/enums/API for Secure Boot enrollment policy and runtime helper functions.
- **Important symbols/config:** `secure_boot_enroll` modes (`OFF/MANUAL/IF_SAFE/FORCE`), post-enroll action enum, timeout constants, `security_validator_t`.
- **Dependencies:** `efi.h`, `efivars.h`.
- **Integration role:** Shared policy surface used by boot menu/stub logic.
- **Risks:** Callers must respect timeout semantics and mode intent to avoid unsafe auto-enrollment.
- **Study notes:** String-table lookup declarations map enums to textual config values.

### FILE: `sources/base-system/systemd/src/boot/shim.c`
- **Purpose:** shim integration for image verification/loading across shim generations (pre-v16 lock protocol vs v16+ loader behavior).
- **Important symbols/config:** `ShimLock` function pointers, `SHIM_IMAGE_LOADER_GUID`, `shim_loaded()`, `shim_loader_available()`, `shim_load_image()`, `shim_retain_protocol()`.
- **Dependencies:** EFI protocols, secure-boot override machinery, filesystem loader helper.
- **Integration role:** Central path for loading addon images while honoring shim trust policy and firmware quirks.
- **Risks:** Transitional complexity around old/new shim behaviors; must always uninstall override after `LoadImage`.
- **Study notes:** Optical-drive fallback (`load_file_from_simple_filesystem`) is a firmware-compat workaround worth preserving.

### FILE: `sources/base-system/systemd/src/boot/shim.h`
- **Purpose:** Public shim integration API.
- **Important symbols/config:** load/availability probes and `shim_load_image`.
- **Dependencies:** `efi.h`.
- **Integration role:** Used by stub/addon loader codepaths.
- **Risks:** None in header; behavior risk sits in callers that assume shim presence.
- **Study notes:** Keep function usage aligned with secure-boot flow.

### FILE: `sources/base-system/systemd/src/boot/smbios.c`
- **Purpose:** SMBIOS table discovery/walk/parsing utilities for virtualization detection, OEM string extraction, and cached platform identity fields.
- **Important symbols/config:** SMBIOS v2/v3 GUIDs, `find_smbios_configuration_table`, `smbios_structure_end`, `get_smbios_table`, `smbios_foreach`, `smbios_find_oem_string`, raw-info cache.
- **Dependencies:** EFI config tables, string helpers, memory scanning (`memchr`).
- **Integration role:** Feeds vmm detection, command-line extension from OEM strings, and CHID/device matching inputs.
- **Risks:** Parser must handle malformed structures safely; this file does extensive boundary checks, but any future changes must preserve double-NUL and length handling.
- **Study notes:** `smbios_raw_info_get_cached()` is static-cache, so data is snapshot-like within process lifetime.

### FILE: `sources/base-system/systemd/src/boot/smbios.h`
- **Purpose:** SMBIOS core types and exported query APIs.
- **Important symbols/config:** `SmbiosHeader`, `SmbiosTableType1`, `SmbiosForeachFunc`, `RawSmbiosInfo`.
- **Dependencies:** `efi.h`.
- **Integration role:** Interface for platform identity and table iteration consumers.
- **Risks:** Callers receive pointers into SMBIOS memory; lifetime and immutability assumptions matter.
- **Study notes:** Callback-based traversal gives flexible typed/untyped inspection.

### FILE: `sources/base-system/systemd/src/boot/splash.c`
- **Purpose:** BMP parser/decoder and splash renderer to GOP framebuffer with optional alpha blending.
- **Important symbols/config:** BMP header structs, `bmp_parse_header`, `read_channel_mask`, `bmp_to_blt`, `graphics_splash`.
- **Dependencies:** GOP protocol, graphics mode helper, endian/unaligned reads, math helpers.
- **Integration role:** Stub displays embedded `.splash` section early in boot UX path.
- **Risks:** Image parsing is attack surface; code includes many overflow/OOB checks (dimensions, map size, channel masks). Maintain these checks carefully.
- **Study notes:** Alpha blending reads existing screen first; Apple firmware gets gray background special-case.

### FILE: `sources/base-system/systemd/src/boot/splash.h`
- **Purpose:** Splash rendering API declaration.
- **Important symbols/config:** `graphics_splash(const uint8_t *content, size_t len)`.
- **Dependencies:** `efi.h`.
- **Integration role:** Called by stub after section measurement.
- **Risks:** Caller must pass trusted/validated section bytes.
- **Study notes:** Zero-length input is treated as no-op in implementation.

### FILE: `sources/base-system/systemd/src/boot/stub.c`
- **Purpose:** Main `systemd-stub` execution path: section/profile selection, measurement, cmdline resolution, addon loading, initrd composition, devicetree handling, random seed refresh, and kernel handoff.
- **Important symbols/config:** `_INITRD_MAX` ordering, profile parsing (`@N`), section find/merge (`pe_locate_profile_sections`), measurement helpers (`combine_measured_flag`, PCR exports), addon handling (`.addon.efi` with `.cmdline/.dtb/.initrd/.ucode`), `run()` and `DEFINE_EFI_MAIN_FUNCTION`.
- **Dependencies:** Broad integration across PE parsing, TPM measurement, shim, secure boot, SMBIOS, random seed, initrd/cpio, Linux exec.
- **Integration role:** Core orchestrator for UKI boot semantics and attestation-friendly behavior.
- **Risks:** High-complexity control flow; ordering is security-sensitive (measurement order, cmdline suppression in secure/confidential modes, initrd precedence). Memory ownership across many cleanup macros must remain consistent.
- **Study notes:** This is the highest-value file for deep tracing; map each step in `run()` to external contracts (PCRs, EFI vars, kernel inputs).

### FILE: `sources/base-system/systemd/src/boot/sysfail.c`
- **Purpose:** Detects system-failure state from ESRT firmware update result and maps to enum/string.
- **Important symbols/config:** `firmware_update_has_failed()`, `sysfail_check()`, `sysfail_get_error_str()`.
- **Dependencies:** EFI system resource table lookup.
- **Integration role:** Lets boot logic expose firmware-update failure condition.
- **Risks:** Returned string has likely typo (`"firmware-updare-failure"`), which can break consumers expecting `"update"`.
- **Study notes:** Only checks `ESRT_FW_TYPE_SYSTEMFIRMWARE`; non-system firmware failures are ignored by design.

### FILE: `sources/base-system/systemd/src/boot/sysfail.h`
- **Purpose:** Sysfail enum/API declarations.
- **Important symbols/config:** `SysFailType` values and query functions.
- **Dependencies:** `efi.h`.
- **Integration role:** Shared interface for status evaluation/reporting.
- **Risks:** Enum extension requires keeping string mapping exhaustive.
- **Study notes:** `_SYSFAIL_MAX` supports table bounds/patterns elsewhere.

### FILE: `sources/base-system/systemd/src/boot/test-bcd.c`
- **Purpose:** Unit tests for BCD parser robustness and title extraction.
- **Important symbols/config:** Includes `bcd.c` directly to test internals; fixtures are zstd-compressed; tests cover base block corruption, malformed keys/values, and CLI dump mode.
- **Dependencies:** test framework, file I/O, decompression, UTF conversion.
- **Integration role:** Validates Windows BCD detection logic used by boot entry generation paths.
- **Risks:** Direct inclusion of implementation couples tests tightly to internal symbols.
- **Study notes:** `bad_bcd` corpus is valuable fuzz-regression seed.

### FILE: `sources/base-system/systemd/src/boot/test-chid-match.c`
- **Purpose:** Tests CHID hardware matching behavior using mocked SMBIOS and EDID data.
- **Important symbols/config:** Stub implementations of `smbios_raw_info_get_cached()` and `edid_get_discovered_panel_id()`, expected device mapping table.
- **Dependencies:** `chid`, `edid`, SMBIOS types, test harness.
- **Integration role:** Verifies device identity resolution logic for hardware-specific selection.
- **Risks:** Endianness-gated execution; test skipped on big-endian.
- **Study notes:** Good example of linker-level override/mocking in C unit tests.

### FILE: `sources/base-system/systemd/src/boot/test-efi-string.c`
- **Purpose:** Comprehensive tests for EFI string/memory utilities, parsing helpers, glob matching, and EFI-specific printf formatting.
- **Important symbols/config:** Broad `TEST(...)` coverage for `strlen/strncmp/strcasecmp`, UTF conversions, `efi_fnmatch`, numeric/boolean parsing, `line_get_key_value`, `xvasprintf_status`, memory primitives.
- **Dependencies:** libc `fnmatch` (for parity checks), test harness, file I/O.
- **Integration role:** Protects critical utility layer used across boot code.
- **Risks:** libc variance (glibc vs musl) is explicitly handled; behavior drift can still occur in edge cases.
- **Study notes:** This file documents intended semantics for many utility APIs better than headers do.

### FILE: `sources/base-system/systemd/src/boot/ticks.c`
- **Purpose:** Architecture-specific tick counter and frequency detection to provide `time_usec()`.
- **Important symbols/config:** x86 TSC read + CPUID freq derivation (leaf `0x15/0x16`), aarch64 `cntvct_el0/cntfrq_el0`, fallback calibration via `BS->Stall(1000)`.
- **Dependencies:** CPUID intrinsics, hypervisor detection, EFI stall.
- **Integration role:** Lightweight boot-time timing source.
- **Risks:** In VMs x86 returns 0 by design to avoid unreliable TSC; callers must tolerate `time_usec()==0`.
- **Study notes:** Frequency is cached after first resolution.

### FILE: `sources/base-system/systemd/src/boot/ticks.h`
- **Purpose:** Public timing API declaration.
- **Important symbols/config:** `uint64_t time_usec(void)`.
- **Dependencies:** `efi.h`.
- **Integration role:** Shared helper for components needing monotonic-ish boot timing.
- **Risks:** API does not promise non-zero.
- **Study notes:** Minimal surface; semantics defined in `ticks.c`.

### FILE: `sources/base-system/systemd/src/boot/ubsan.c`
- **Purpose:** UBSan runtime handlers for boot binaries: log location then halt (`freeze()`).
- **Important symbols/config:** `SourceLocation`, handler macros (`UNARY_HANDLER`, `BINARY_HANDLER`), multiple `__ubsan_handle_*` entrypoints.
- **Dependencies:** EFI logging.
- **Integration role:** Hard-fail diagnostics in sanitizer-enabled builds.
- **Risks:** `_noreturn_` freeze means any UBSan hit is fatal; appropriate for boot integrity but impacts recoverability.
- **Study notes:** Handlers intentionally ignore UBSan type-specific payloads.

### FILE: `sources/base-system/systemd/src/boot/url-discovery.c`
- **Purpose:** Extracts URI from device path (`MSG_URI_DP`) and returns UTF-16 copy.
- **Important symbols/config:** `disk_get_url(EFI_HANDLE *handle)`.
- **Dependencies:** EFI device-path protocol helpers, string conversion.
- **Integration role:** Used to export `StubDeviceURL`/`LoaderDeviceURL` style metadata.
- **Risks:** Uses node `Length` for conversion; correctness depends on URI node layout including termination semantics.
- **Study notes:** Function is intentionally best-effort and silent on failures.

### FILE: `sources/base-system/systemd/src/boot/url-discovery.h`
- **Purpose:** URL discovery API declaration.
- **Important symbols/config:** `char16_t *disk_get_url(EFI_HANDLE *handle)`.
- **Dependencies:** `efi.h`.
- **Integration role:** Shared helper between stub/export paths.
- **Risks:** Caller owns returned allocation.
- **Study notes:** Returns `NULL` when no URI node exists.

### FILE: `sources/base-system/systemd/src/boot/util.c`
- **Purpose:** Core EFI utility implementations for memory, file/path I/O, directory traversal, allocation, UI helpers, device-path handling, and misc boot helpers.
- **Important symbols/config:** `FILE_READ_MAX`, `free()` wrapper, `mangle_stub_cmdline`, `chunked_read`, `file_handle_read`, `load_file_from_simple_filesystem`, `readdir`, `open_directory`, `get_extra_dir`, aligned page alloc, `url_replace_last_component`.
- **Dependencies:** EFI boot/runtime services, device-path utils, string/memory helpers, logging.
- **Integration role:** Foundational runtime layer used by almost all boot modules.
- **Risks:** High centrality; subtle bugs propagate widely. Notable safety controls include read caps, NUL-padding, overflow checks, firmware workarounds.
- **Study notes:** `chunked_read` workaround is critical for broken firmware that fails large reads irrecoverably.

### FILE: `sources/base-system/systemd/src/boot/util.h`
- **Purpose:** Utility API/macros/types used across boot code; includes cleanup helpers and EFI main-entry wrapper.
- **Important symbols/config:** `xmalloc/xrealloc/xmemdup`, `Pages`, `_cleanup_*` macros, `DEFINE_EFI_MAIN_FUNCTION`, endian macros, pointer/physical conversions, `xmalloc_initrd_pages`.
- **Dependencies:** `efi.h`, `memory-util.h`, `proto/file-io.h` under `SD_BOOT`.
- **Integration role:** Common contract for allocation, cleanup, entry setup (`ST/BS/RT` globals), and low-level helpers.
- **Risks:** Heavy macro use can hide control flow/ownership; wrong assumptions about `SD_BOOT` branch can break build variants.
- **Study notes:** Entry macro also initializes stack canary and optional debugger wait, so it is security- and debug-critical.

### FILE: `sources/base-system/systemd/src/boot/vmm.c`
- **Purpose:** VM and confidential-VM detection plus VM-oriented ESP discovery helpers.
- **Important symbols/config:** `is_direct_boot`, `vmm_open`, `in_hypervisor`, `is_confidential_vm`, CPUID/MSR-based SEV/TDX/Hyper-V isolation checks, `VMMBootOrder` handling.
- **Dependencies:** CPUID intrinsics/asm, SMBIOS detection, EFI vars/device-path/filesystem APIs.
- **Integration role:** Influences safety policy (e.g., key enrollment auto mode), timing behavior, and boot media discovery under virtualization.
- **Risks:** Platform heuristics can be brittle (cloud/firmware quirks, blocked CPUID leaves). Confidential-VM misdetection impacts trust decisions.
- **Study notes:** `vmm_open` does ordered and fallback scans; useful to trace in non-ESP direct-boot scenarios.

### FILE: `sources/base-system/systemd/src/boot/vmm.h`
- **Purpose:** Public VM-detection and VM boot-media discovery interface.
- **Important symbols/config:** `is_direct_boot`, `vmm_open`, `in_hypervisor`, `is_confidential_vm`.
- **Dependencies:** `efi.h`.
- **Integration role:** Consumed by enrollment/security and boot-path logic.
- **Risks:** Callers must treat outputs as heuristics, not absolute truth.
- **Study notes:** Small API, but high policy impact.

