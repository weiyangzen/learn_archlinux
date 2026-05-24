# Research: sources/base-system/systemd/src/boot/device-path-util.c

Source group: `group-008592-ecdf5d02efec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/boot/UEFI_SECURITY.md`
- **Purpose:** Defines security posture for `systemd-boot` and `systemd-stub` under UEFI Secure Boot, emphasizing delegation of signature/auth policy to firmware/Shim.
- **Important mechanisms/config:** BLS Type #1 vs Type #2/UKI behavior, authenticated PE loading, TPM measurements, Boot Loader Interface EFI vars (`4a67b082-0a4c-41cf-b6c7-440b29bb8c4f`), SBAT metadata defaults and naming split since v255.
- **Dependencies model:** Explicitly avoids internal crypto/driver stacks; relies on UEFI file/image protocols for IO and Authenticode verification.
- **Integration role:** Serves as threat-model and expected-behavior contract for code in `boot.c`, `stub` logic, addon handling, cert enrollment, and random-seed/measurement paths.
- **Risks/edge cases:** Type #1 cmdline/DTB unsigned and disabled in Secure Boot; initrd in Type #1 not pre-ExitBootServices verified; VM SMBIOS customization trusted unless confidential VM; cert enrollment automation differences VM vs bare metal.
- **Study notes:** Good map for security invariants to verify in code review: “no unauthenticated pre-EBS payload use”, temporary auth disable/reenable in stub wrapping kernels, and fixed vuln reference GHSA-6m6p-rjcq-334c.

### `sources/base-system/systemd/src/boot/addon.c`
- **Purpose:** Minimal PE “addon” binary marker payload, not executable logic.
- **Important symbols:** `.sdmagic` section with `"systemd-addon <version>"`; `efi_main()` always returns `EFI_UNSUPPORTED`.
- **Dependencies:** `efi.h`, `version.h`; no runtime subsystems.
- **Integration role:** Likely used as signed metadata/data carrier discovered by boot/stub logic, with magic string for identification.
- **Risks:** If mistakenly executed directly, it cleanly fails; low attack surface.
- **Study notes:** Key artifact is identity section, not code behavior.

### `sources/base-system/systemd/src/boot/bcd.c`
- **Purpose:** Parses Windows BCD registry hive enough to extract a single-boot display title for menu presentation.
- **Important symbols/config:** Hive signatures (`regf`, `nk`, `lf`, `vk`), `REG_SZ`/`REG_MULTI_SZ`, strict offset/bounds macros (`BAD_*`), `get_bcd_title()`.
- **Dependencies:** `bcd.h`, `efi-string.h`; no external registry libs.
- **Integration role:** Used by `boot.c` Windows auto-entry creation to improve title beyond generic “Windows Boot Manager”.
- **Risks:** Complex binary parsing; mitigated by heavy bounds/alignment checks. Returns `NULL` on multi-boot or malformed data, intentionally conservative.
- **Study notes:** NUL-separated path traversal design and GUID validation are central correctness points.

### `sources/base-system/systemd/src/boot/bcd.h`
- **Purpose:** Public interface for BCD title extraction.
- **Important symbols:** `char16_t *get_bcd_title(uint8_t *bcd, size_t bcd_len);`
- **Dependencies:** `efi.h`.
- **Integration role:** Small API boundary consumed by boot menu assembly.
- **Risks:** Returned pointer aliases input buffer memory; callers must preserve buffer lifetime.
- **Study notes:** Contract is intentionally minimal and parse-failure tolerant (`NULL`).

### `sources/base-system/systemd/src/boot/boot-secret.c`
- **Purpose:** Derives per-boot OS secret from boot-time-only EFI var + ESP mixin + OS identity.
- **Important symbols/config:** `BOOT_SECRET_MIXIN_PATH`, `LoaderBootSecret` EFI var (non-volatile + bootservice, no runtime), SHA-256 domain-separation labels, `prepare_boot_secret()`.
- **Dependencies:** EFI var APIs, random-seed table, SHA-256, file IO helpers, `.osrel` section parsing.
- **Integration role:** Bridges firmware boot phase to early userspace secret delivery (via initrd path in stub flow).
- **Risks:** Trust relies on firmware enforcing no-runtime-access vars; writable ESP mixin may be tampered (robustness partitioning, not cryptographic strength); failures often abort secret prep.
- **Study notes:** Good example of one-way derivation + seed evolution to prevent reuse; IMAGE_ID/ID fallback behavior matters for multi-OS separation.

### `sources/base-system/systemd/src/boot/boot-secret.h`
- **Purpose:** API/constant declaration for boot secret preparation.
- **Important symbols:** `BOOT_SECRET_SIZE 32U`; `prepare_boot_secret(...)`.
- **Dependencies:** `efi.h`, `pe.h`, loaded-image protocol types.
- **Integration role:** Header bridge for stub/boot components needing secret derivation.
- **Risks:** Fixed-size contract must match SHA-256 digest assumptions.
- **Study notes:** Size coupling is asserted in implementation (`SHA256_DIGEST_SIZE == BOOT_SECRET_SIZE`).

### `sources/base-system/systemd/src/boot/boot.c`
- **Purpose:** Main `systemd-boot` implementation: discovery, menu UX, policy, chainloading, measurements, and control actions.
- **Important symbols/config:** `LoaderType`, `BootEntry`, `Config`; timeout ABI constants; parsing of `loader.conf`; EFI vars (`LoaderConfig*`, `LoaderEntry*`, `LoaderEntries`, timing vars); secure-boot enroll modes; SMBIOS overrides; boot counting rename logic.
- **Dependencies:** Broad integration point: bootspec, PE parsing, TPM measurement, secure boot/shim, device path, initrd/cpio extras, random seed, SMBIOS/sysfail, devicetree, URL discovery.
- **Integration role:** Central orchestrator tying Type #1 entries, Type #2 UKIs, XBOOTLDR scan, auto entries (Windows/macOS/shell/default), menu interaction, and final `LoadImage/StartImage`.
- **Risks:** Very high complexity and firmware-quirk surface; many policy branches around Secure Boot/editability/DTB/initrd handling; NVRAM writes and boot counter renames must remain robust against partial failures.
- **Study notes:** Key security invariants appear enforced here: authenticated image load (`shim_load_image`), Secure Boot restrictions on editable/unsigned pre-EBS resources, TPM logging of config/options/extras, and conservative fallback paths.

### `sources/base-system/systemd/src/boot/chid.c`
- **Purpose:** Matches platform CHIDs against `.hwids` device records to select hardware-specific resources.
- **Important symbols/config:** `populate_board_chids()`, `chid_match()`, descriptor/type assertions, match priority table ordering specificity.
- **Dependencies:** `chid.h`, EDID panel probing, SMBIOS cached raw info, utility/string conversion.
- **Integration role:** Enables choosing devicetree/UEFI firmware blobs keyed by computed hardware identity.
- **Risks:** Requires aligned input buffer and valid descriptor stream; returns unsupported/not found early for malformed/unknown types.
- **Study notes:** Normalization of SMBIOS strings (trim spaces/leading zeros) is important for deterministic CHID hashing.

### `sources/base-system/systemd/src/boot/chid.h`
- **Purpose:** Defines `.hwids` binary schema and CHID matching API.
- **Important symbols/config:** `Device` packed layout, descriptor bit encoding macros, type enums (`DEVICETREE`, `UEFI_FW`), accessors (`device_get_name/compatible/fwid`), `chid_match(...)`.
- **Dependencies:** `efi.h` plus shared fundamental CHID definitions.
- **Integration role:** ABI contract shared with tooling (`ukify.py` offset assertions) and runtime matcher.
- **Risks:** Packed struct/offset ABI breakage would desync producer-consumer pipeline.
- **Study notes:** Offsets are explicitly asserted to lock compatibility.

### `sources/base-system/systemd/src/boot/console.c`
- **Purpose:** Handles input robustness, console mode management, resolution heuristics, and kernel `console=` auto-append logic.
- **Important symbols/config:** `console_key_read()` multi-protocol + timer watchdog approach, `console_set_mode()` (`keep/next/auto/max`), screen heuristics constants, VirtIO/GOP/serial detection order, x86 serial mapping.
- **Dependencies:** EFI text input/ex protocols, GOP, PCI IO, device-path utilities, logging/util helpers.
- **Integration role:** Underpins boot menu interaction and cmdline shaping in hardware/VM environments with flaky firmware.
- **Risks:** Firmware bugs are primary risk; fallback logic mitigates freezes/double-input but still environment-sensitive. Console auto-detection intentionally avoids over-assertive behavior.
- **Study notes:** Detection precedence (VirtIO > GOP > serial on x86) is policy-significant and affects runtime observability/debugging.

### `sources/base-system/systemd/src/boot/console.h`
- **Purpose:** Console/input API and key/mode constants.
- **Important symbols:** key modifier masks, `KEYPRESS/KEYCHAR/CHAR_CTRL`, console mode special values (`KEEP/NEXT/AUTO/FIRMWARE_MAX`), public function declarations.
- **Dependencies:** EFI/simple-text protocol headers.
- **Integration role:** Shared contract used by menu and config logic in `boot.c`.
- **Risks:** Encoded key format assumptions must stay consistent across all callers.
- **Study notes:** Special mode values extend EFI int32 mode space via int64 wrapper semantics.

### `sources/base-system/systemd/src/boot/cpio.c`
- **Purpose:** Builds deterministic initrd CPIO archives (files, dirs, trailer) and TPM-measures resulting payloads.
- **Important symbols/config:** `pack_cpio_one/prefix/trailer`, `pack_cpio`, `pack_cpio_literal`, canonical `CpioTarget` definitions (credentials/sysext/confext/meta) with modes and PCR assignment.
- **Dependencies:** EFI file IO, TPM measure helpers, iovec utils, string/util helpers.
- **Integration role:** Used by boot/stub paths to inject extras/credentials/extensions into boot-time initrd stream in stable measured form.
- **Risks:** Buffer size arithmetic/overflow risks are heavily guarded; filename ASCII assumptions rely on prior filtering.
- **Study notes:** Stable ordering and zeroed mtimes are deliberate to keep PCR measurements reproducible.

### `sources/base-system/systemd/src/boot/cpio.h`
- **Purpose:** Declares CPIO packing APIs and shared target descriptors.
- **Important symbols:** `CpioTarget` struct fields (`directory`, modes, `tpm_pcr`), packing function prototypes, extern canonical targets.
- **Dependencies:** EFI and loaded-image/iovec types.
- **Integration role:** Cross-module interface for assembling measured initrd fragments.
- **Risks:** Incorrect target mode/PCR usage by callers can weaken intended policy.
- **Study notes:** Centralizing targets prevents drift in directory/mode conventions.

### `sources/base-system/systemd/src/boot/device-path-util.c`
- **Purpose:** Utility layer for creating, transforming, duplicating, and stringifying EFI device paths (file and URL cases).
- **Important symbols/config:** `make_file_device_path`, `make_url_device_path`, `device_path_to_str` with protocol fallback, `device_path_startswith`, `device_path_replace_node`, `device_path_size/dup`.
- **Dependencies:** EFI device-path protocols, string/hexdump/util helpers.
- **Integration role:** Critical glue for local file chainload and remote URL UKI load flows in `boot.c`.
- **Risks:** Manual path node length arithmetic must remain exact; malformed paths could break traversal.
- **Study notes:** Fallback text formatter is intentionally generic when `EFI_DEVICE_PATH_TO_TEXT_PROTOCOL` is absent.

### `sources/base-system/systemd/src/boot/device-path-util.h`
- **Purpose:** Public declarations/macros for EFI device-path helpers.
- **Important symbols:** end-node macro, inline node traversal/end checks, builder/conversion APIs.
- **Dependencies:** EFI + device-path protocol types.
- **Integration role:** Shared low-level path operations across boot modules.
- **Risks:** Inline traversal assumes valid node lengths; caller must ensure trusted input.
- **Study notes:** `DEVICE_PATH_END_NODE` and size/dup helpers are foundational for safe path mutation.

