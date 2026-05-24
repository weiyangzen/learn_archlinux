## FILE: `sources/base-system/cryptsetup/docs/v2.0.0-ReleaseNotes`
- **Purpose:** Introduces Cryptsetup 2.x baseline: new LUKS2 on-disk format, plus major feature wave (dm-integrity, authenticated encryption, Argon2, tokens, persistent flags, conversion tools).
- **Important symbols/config:** `--type luks2`, `--integrity*`, `--pbkdf*`, `--persistent`, `convert`, `luksConvertKey`; soname/public symbol major bump; many API removals and additions (token/keyring/pbkdf/convert/wipe APIs).
- **Dependencies:** Kernel features (`dm-integrity` >=4.12, dm-verity FEC, keyring, AEAD support), `json-c`, optional/system Argon2, tmpfiles lock dir setup.
- **Integration role:** Foundational compatibility contract for all later 2.x work (LUKS2 metadata model, locking model, token plumbing, keyring usage).
- **Risks:** Explicitly experimental integrity/authenticated encryption/LUKS2; nonce-collision concerns with then-available AEAD modes; dangerous in-place conversion without header backup.
- **Study notes:** This is the anchor document for understanding later bugfixes; track security caveats and TODOs here first.

## FILE: `sources/base-system/cryptsetup/docs/v2.0.1-ReleaseNotes`
- **Purpose:** Stabilization pass over 2.0.0 with safety and API correctness fixes.
- **Important symbols/config:** New 64-bit `_keyfile_device_offset` APIs; lock path defaults moved to `/run/cryptsetup`; cipher-format validation hardening.
- **Dependencies:** Requires newer kernel/dm-crypt for keyring-stored volume keys (warns about corruption bug window in dm-crypt 1.15.0–1.18.0 for ESSIV).
- **Integration role:** Tightens early LUKS2 operational safety and offset handling.
- **Risks:** Keyring volume-key storage unsafe on specific older dm-crypt versions; still experimental LUKS2 integrity features.
- **Study notes:** Important for distro maintainers targeting mixed kernel/device-mapper versions.

## FILE: `sources/base-system/cryptsetup/docs/v2.0.2-ReleaseNotes`
- **Purpose:** Regression fixes and LUKS2 reencryption option maturation.
- **Important symbols/config:** `crypt_token_is_assigned()`; stricter `--persistent` + `--test-passphrase` behavior; PBKDF floor enforcement.
- **Dependencies:** Tracks kernel changes affecting integritysetup HMAC key requirements.
- **Integration role:** Hardens token JSON semantics and reencryption option transfer behavior.
- **Risks:** Prior PIM handling bugs, keyslot regression paths, and invalid low PBKDF settings addressed here.
- **Study notes:** Good reference for “minimum PBKDF constraints” policy evolution.

## FILE: `sources/base-system/cryptsetup/docs/v2.0.3-ReleaseNotes`
- **Purpose:** Adds features while continuing bug-fix cadence.
- **Important symbols/config:** Unbound keyslots (`CRYPT_SLOT_UNBOUND`, `--unbound`), `luksConvertKey`, `crypt_get_active_integrity_failures()`, `--with-default-luks-format`.
- **Dependencies:** Verity `--check-at-most-once` support tied to kernel level.
- **Integration role:** Extends LUKS2 as a richer key container (not only data-bound keys).
- **Risks:** `--check-at-most-once` weakens guarantees; more conversion constraints to avoid unsafe transitions.
- **Study notes:** First strong signal that LUKS2 keyslot semantics are broader than LUKS1.

## FILE: `sources/base-system/cryptsetup/docs/v2.0.4-ReleaseNotes`
- **Purpose:** Safety hardening around format/recovery and metadata handling.
- **Important symbols/config:** libblkid signature detection, token import/export, dm-integrity superblock v2, `--enable-internal-sse-argon2`.
- **Dependencies:** New runtime/build dependency on `libblkid`; LibreSSL compatibility fixes.
- **Integration role:** Prevents unsafe LUKS2 autorecovery over foreign signatures.
- **Risks:** Without blkid checks, accidental destructive recovery paths were possible.
- **Study notes:** Key transition where signature awareness becomes central to safe format/repair UX.

## FILE: `sources/base-system/cryptsetup/docs/v2.0.5-ReleaseNotes`
- **Purpose:** Data hygiene and usability fixes.
- **Important symbols/config:** Full header-area wiping on format; `--master-key-file` creation semantics; more VeraCrypt modes.
- **Dependencies:** Uses `explicit_bzero` when available.
- **Integration role:** Strengthens sanitization guarantees and diagnostics.
- **Risks:** Formatting may become slower due to deeper wipe; fixes prior detached-header integrity wipe bug.
- **Study notes:** Important if auditing remanence/privacy properties across versions.

## FILE: `sources/base-system/cryptsetup/docs/v2.0.6-ReleaseNotes`
- **Purpose:** Critical bug-fix release recommended for all 2.0.x users.
- **Important symbols/config:** Larger LUKS2 metadata-area support; AEAD algorithm availability pre-check; Adiantum support.
- **Dependencies:** Requires kernel `CONFIG_CRYPTO_USER_API_AEAD` for AEAD checks; Adiantum tied to newer kernel support.
- **Integration role:** Reduces “format succeeds / activate fails later” class of issues.
- **Risks:** Prior versions could create invalid-in-practice configs (sector/hash/AEAD mismatches).
- **Study notes:** Useful cutoff point for “mature 2.0.x” baseline.

## FILE: `sources/base-system/cryptsetup/docs/v2.1.0-ReleaseNotes`
- **Purpose:** Major release: LUKS2 becomes default, larger default header, backend default switches to OpenSSL.
- **Important symbols/config:** default `--type luks2`, 16MB header, `--offset` usable in `luksFormat`, `refresh` action, new LUKS2 size/cipher keyslot tuning options.
- **Dependencies:** OpenSSL default backend; fallback to gcrypt via configure.
- **Integration role:** Changes operational defaults and API surface for modern LUKS2 workflows.
- **Risks:** Backward-compat concerns for stable distro upgrades unless forcing default LUKS1 at build-time.
- **Study notes:** This is a major migration inflection point (defaults, backend, header sizing).

## FILE: `sources/base-system/cryptsetup/docs/v2.2.0-ReleaseNotes`
- **Purpose:** Introduces LUKS2 online reencryption (in-use background reencryption).
- **Important symbols/config:** `cryptsetup reencrypt`, resilience modes (`checksum`, `journal`, `none`), `--init-only`, `--resume-only`, reencryption APIs (`crypt_reencrypt_*`).
- **Dependencies:** Heavy device-mapper orchestration; kernel/user-space interactions for remapping and udev behavior.
- **Integration role:** Adds live key/cipher migration path and encryption/decryption workflows.
- **Risks:** Complex feature with documented limitations (keyslot, file-image handling, authenticated-encryption unsupported, performance/udev overhead).
- **Study notes:** Core doc for reencryption state machine and recovery model.

## FILE: `sources/base-system/cryptsetup/docs/v2.2.1-ReleaseNotes`
- **Purpose:** Urgent 32-bit corruption fix release.
- **Important symbols/config:** 64-bit offset/type fixes for helper prototypes; reencryption IO alignment tuning.
- **Dependencies:** Affects 32-bit architectures; 64-bit unaffected.
- **Integration role:** Corrects metadata/offset correctness for large-device integrity paths.
- **Risks:** >2TB offset overflow on 32-bit could mis-size integrity regions.
- **Study notes:** Must-read for any 32-bit deployment history analysis.

## FILE: `sources/base-system/cryptsetup/docs/v2.2.2-ReleaseNotes`
- **Purpose:** Bug-fix release improving diagnostics and reencryption behavior.
- **Important symbols/config:** Better keyslot failure reporting, reencryption hotzone cap (1GiB or 1/4 RAM), retain activation flags during reencrypt.
- **Dependencies:** Adds support for DM_GET_TARGET_VERSION ioctl path.
- **Integration role:** Improves operability and safer automation signals.
- **Risks:** Prior silent failures and size/alignment edge cases could mislead operators.
- **Study notes:** Good source for CLI behavior changes relevant to scripting.

## FILE: `sources/base-system/cryptsetup/docs/v2.3.0-ReleaseNotes`
- **Purpose:** Adds BITLK (BitLocker-compatible) support and broad feature expansion.
- **Important symbols/config:** `--type bitlk`, `bitlkOpen`, `bitlkDump`, verity root-hash signature option, integrity padding compatibility controls.
- **Dependencies:** Kernel requirements vary by BitLocker mode (XTS/CBC/Elephant), filesystem driver needed post-unlock.
- **Integration role:** Extends cryptsetup beyond LUKS/TCRYPT into Windows ecosystem interoperability.
- **Risks:** BITLK marked experimental; metadata/protector coverage incomplete (no TPM/SmartCard).
- **Study notes:** Start point for BITLK support timeline and compatibility caveats.

## FILE: `sources/base-system/cryptsetup/docs/v2.3.1-ReleaseNotes`
- **Purpose:** Bug-fix release for VeraCrypt/BITLK/integrity conversion reliability.
- **Important symbols/config:** VeraCrypt 128-byte password support; conversion validation/align fixes.
- **Dependencies:** Build portability adjustments (iconv and old distro workarounds).
- **Integration role:** Stabilizes recently added BITLK and conversion codepaths.
- **Risks:** Prevents conversion corruption risks when metadata invalid.
- **Study notes:** Small but important for password-length and conversion correctness.

## FILE: `sources/base-system/cryptsetup/docs/v2.3.2-ReleaseNotes`
- **Purpose:** Incremental fixes plus minor capabilities.
- **Important symbols/config:** LUKS2 unbound keyslot dump (`luksDump --unbound -S`), dm-integrity TRIM (`--allow-discards` standalone only).
- **Dependencies:** json-c 0.14 support; kernel 5.7 for dm-integrity discards.
- **Integration role:** Better introspection for unbound keyslots and operational flexibility.
- **Risks:** Notes explicit incompatibility of discards with LUKS2 authenticated encryption.
- **Study notes:** Useful for differentiating standalone integrity vs LUKS2-integrity behavior.

## FILE: `sources/base-system/cryptsetup/docs/v2.3.3-ReleaseNotes`
- **Purpose:** Bug-fix release with plain/BITLK improvements.
- **Important symbols/config:** `--iv-large-sectors` (plain open), EBOIV usable, enforce paired keyslot cipher+size options.
- **Dependencies:** BITLK 4K native sector support.
- **Integration role:** Improves legacy image interoperability and option validation strictness.
- **Risks:** Misconfigured keyslot encryption options now fail fast rather than silently.
- **Study notes:** Tracks growing focus on strict parameter pairing/validation.

## FILE: `sources/base-system/cryptsetup/docs/v2.3.4-ReleaseNotes`
- **Purpose:** Security bug-fix release (CVE-2020-14382, 32-bit).
- **Important symbols/config:** Segment metadata validation overflow fix; new dm-crypt perf flags; verity panic-on-corruption.
- **Dependencies:** Kernel 5.9 options for new dm-crypt/verity flags.
- **Integration role:** Hardens metadata parser and exposes new low-level performance/safety toggles.
- **Risks:** 32-bit OOB write vulnerability in affected versions; OPAL/BITLK edge fixes included.
- **Study notes:** Key security checkpoint for 2.2.0–2.3.3 deployments.

## FILE: `sources/base-system/cryptsetup/docs/v2.3.5-ReleaseNotes`
- **Purpose:** Bug-fix release focused on passphrase IO, integrity/verity correctness, and token/resize fixes.
- **Important symbols/config:** integrity legacy HMAC/recalc compatibility flags, extensive `cipher_null` handling safeguards.
- **Dependencies:** Kernel/version interactions for dm-integrity recalculation protections.
- **Integration role:** Reduces operational hazards and aligns behavior with security expectations.
- **Risks:** Highlights insecure legacy dm-integrity HMAC recalculation behavior and mitigation path.
- **Study notes:** Strong reference for “legacy compatibility vs security” trade-offs.

## FILE: `sources/base-system/cryptsetup/docs/v2.3.6-ReleaseNotes`
- **Purpose:** Standalone dm-integrity hardening and general cleanup.
- **Important symbols/config:** Fix dm-integrity mapping table truncation with long HMAC keys; Blake2 hash support in backends.
- **Dependencies:** Affects standalone integrity with long key table params; backend-specific Blake2 variant support.
- **Integration role:** Prevents silent key truncation risk in integrity-only deployments.
- **Risks:** Old devices with truncated keys may require parameter shortening on reopen.
- **Study notes:** Narrow but high-impact for specialized integritysetup configurations.

## FILE: `sources/base-system/cryptsetup/docs/v2.4.0-ReleaseNotes`
- **Purpose:** Introduces external LUKS2 token plugin architecture.
- **Important symbols/config:** token plugin loader, runtime/build disable switches, `--token-type`, token PIN activation paths, SSH token demo plugin.
- **Dependencies:** Dynamic loading (`/lib*/cryptsetup`), systemd token ecosystem integration.
- **Integration role:** Decouples token hardware/protocol integrations from core libcryptsetup.
- **Risks:** Plugin trust/supply-chain and compatibility concerns; resume via tokens still incomplete here.
- **Study notes:** Foundational for modern token ecosystems (TPM2/FIDO2/etc.) around LUKS2.

## FILE: `sources/base-system/cryptsetup/docs/v2.4.1-ReleaseNotes`
- **Purpose:** Build/runtime compatibility fixes after plugin introduction.
- **Important symbols/config:** `dlsym` fallback when `dlvsym` missing; OpenSSL3 provider-loading fixes; LUKS2 decryption restrictions.
- **Dependencies:** musl/non-glibc, non-udev environments, OpenSSL3 provider model.
- **Integration role:** Makes plugin and crypto backend behavior robust across diverse libc/platforms.
- **Risks:** Non-udev systems remain functionally limited by kernel/device-mapper expectations.
- **Study notes:** Important for portability-focused packaging.

## FILE: `sources/base-system/cryptsetup/docs/v2.4.2-ReleaseNotes`
- **Purpose:** Memory safety and build/dependency cleanup release.
- **Important symbols/config:** Header-size allocation cap; external-token unload behavior fixed for static/no-plugin builds.
- **Dependencies:** OpenSSL3 API modernization; sysfs fallback in convert activity checks.
- **Integration role:** Hardens failure paths and improves static build viability.
- **Risks:** Prior invalid header sizes could trigger excessive allocation.
- **Study notes:** Good for auditors checking parser/resource hardening progression.

## FILE: `sources/base-system/cryptsetup/docs/v2.4.3-ReleaseNotes`
- **Purpose:** Security release fixing CVE-2021-4122 (reencryption metadata attack).
- **Important symbols/config:** Reencryption digest protection added; optional `--disable-luks2-reencryption` build switch.
- **Dependencies:** Requires updated on-disk reencryption metadata semantics (not backward-compatible with old in-progress operations).
- **Integration role:** Secures online reencryption crash-recovery model against confidentiality attacks.
- **Risks:** Devices with old in-progress reencryption need finish/repair before upgrade; activation can fail until repaired.
- **Study notes:** Critical security milestone for all reencryption-capable setups (2.2.0+).

## FILE: `sources/base-system/cryptsetup/docs/v2.5.0-ReleaseNotes`
- **Purpose:** Major reencryption unification and CLI/doc restructuring.
- **Important symbols/config:** `cryptsetup-reencrypt` removed; `cryptsetup reencrypt` handles LUKS1/2; new decryption flow and compatibility/version checks; `--progress-json`.
- **Dependencies:** AsciiDoc toolchain for man generation (optional).
- **Integration role:** Consolidates reencryption lifecycle into single command model.
- **Risks:** New decryption modes not backward-compatible with older LUKS2 reencryption resume.
- **Study notes:** Key operational transition point for automation scripts and tooling assumptions.

## FILE: `sources/base-system/cryptsetup/docs/v2.6.0-ReleaseNotes`
- **Purpose:** Adds FileVault2 (legacy CoreStorage/HFS+) support and expands keyslot-context APIs.
- **Important symbols/config:** `--type fvault2`, `fvault2Dump`; keyslot context family and token-based add/get flows.
- **Dependencies:** HFS+ support, kernel crypto API; excludes APFS-era FileVault.
- **Integration role:** Broadens cross-platform disk access and modernizes keyslot operation abstraction.
- **Risks:** Warns upcoming plain-mode default incompatibility changes; FV support is read/access focused (no metadata mutation).
- **Study notes:** Important for integrators using token/keyring-based keyslot manipulation programmatically.

## FILE: `sources/base-system/cryptsetup/docs/v2.6.1-ReleaseNotes`
- **Purpose:** Bug-fix release with parser hardening and overflow corrections.
- **Important symbols/config:** BITLK parser hardening from OSS-Fuzz findings; OpenSSL2 PBKDF2 iteration overflow fix.
- **Dependencies:** Impacts OpenSSL2 backend only for force-iteration edge cases.
- **Integration role:** Strengthens malformed-metadata resistance and portability.
- **Risks:** Forced huge PBKDF iterations on OpenSSL2 could previously wrap and weaken effective cost.
- **Study notes:** Useful evidence of fuzzing-driven hardening improvements.

## FILE: `sources/base-system/cryptsetup/docs/v2.7.0-ReleaseNotes`
- **Purpose:** Major release adding OPAL SED support and changing plain-mode defaults.
- **Important symbols/config:** `--hw-opal` / `--hw-opal-only`, OPAL erase/reset flows, keyring volume-key import/export options, plain defaults to `aes-xts-plain64` + `sha256`.
- **Dependencies:** Kernel OPAL interface (`CONFIG_BLK_SED_OPAL`), drive firmware quality, no USB bridge support for OPAL.
- **Integration role:** Introduces hardware+software encryption composition and automation keyring pathways.
- **Risks:** OPAL compatibility/firmware pitfalls, admin PIN recovery complexity, hw-only trust concerns; plain-mode default is backward-incompatible if defaults assumed.
- **Study notes:** Central release for hardware-encryption policy and plain-mode migration impacts.

## FILE: `sources/base-system/cryptsetup/docs/v2.7.1-ReleaseNotes`
- **Purpose:** Bug-fix follow-up to 2.7.0.
- **Important symbols/config:** LUKS1 decryption resume fix, `--link-vk-to-keyring` with `--test-passphrase`, build/manpage cleanups.
- **Dependencies:** Argon2 header/build logic corrected when internal Argon2 disabled.
- **Integration role:** Stabilizes reencryption and keyring workflows introduced in 2.7.0.
- **Risks:** None newly introduced; mostly regression cleanup.
- **Study notes:** Relevant for users scripting dry-run keyring upload paths.

## FILE: `sources/base-system/cryptsetup/docs/v2.7.2-ReleaseNotes`
- **Purpose:** OPAL/BITLK bug-fix release.
- **Important symbols/config:** OPAL-only token activation fix; OPAL 4K format/alignment fixes; docs for `--hw-opal-factory-reset`.
- **Dependencies:** OPAL behavior and admin PIN handling clarified.
- **Integration role:** Improves correctness of hardware-encryption edge cases.
- **Risks:** Notes security caveat: OPAL admin PIN can unlock ranges in hw-only mode under current no-SUM strategy.
- **Study notes:** Important for threat models considering `--hw-opal-only`.

## FILE: `sources/base-system/cryptsetup/docs/v2.7.3-ReleaseNotes`
- **Purpose:** Security-focused bug-fix release with OPAL validation and other fixes.
- **Important symbols/config:** Reject OPAL format when OPAL logical block size mismatches device sector size; HCTR2 mode support.
- **Dependencies:** Exposes firmware/LBAF mismatch issues on some NVMe OPAL drives.
- **Integration role:** Prevents partially encrypted or overreaching OPAL locking ranges.
- **Risks:** Existing hw-only configs on affected drives may already be insecure/broken.
- **Study notes:** Critical for OPAL fleet validation after LBAF changes.

## FILE: `sources/base-system/cryptsetup/docs/v2.7.4-ReleaseNotes`
- **Purpose:** Concurrency/race-condition robustness release.
- **Important symbols/config:** Better EBUSY/EEXIST handling around dm races; `--shared` for verity open; shared activation fixes.
- **Dependencies:** Interacts with libdevmapper errno behavior quirks.
- **Integration role:** Improves reliability under concurrent activations (notably systemd/verity scenarios).
- **Risks:** Incorrect exclusive-open patterns can still induce activation races.
- **Study notes:** Useful for service-manager integration and race debugging.

## FILE: `sources/base-system/cryptsetup/docs/v2.7.5-ReleaseNotes`
- **Purpose:** Bug-fix release addressing potential online reencryption corruption in 2.7.x.
- **Important symbols/config:** Stricter direct-io checks/abort paths during online reencryption.
- **Dependencies:** Device-mapper suspended-device initialization corner case.
- **Integration role:** Safety patch for reencryption correctness.
- **Risks:** Prior 2.7.x could perform unsafe online reencryption in specific circumstances.
- **Study notes:** Mandatory update point for active reencryption users on 2.7.x.

## FILE: `sources/base-system/cryptsetup/docs/v2.8.0-ReleaseNotes`
- **Purpose:** Major release adding inline hardware-metadata integrity mode and broad API/feature work.
- **Important symbols/config:** `--integrity-inline`, `crypt_format_inline`, reencryption keyslot selection refinements, `--integrity-key-size`, `--error-as-corruption`.
- **Dependencies:** Linux kernel 6.11 for inline mode; NVMe metadata-capable formats; new verity options depend on recent kernels.
- **Integration role:** Significant performance-path evolution for authenticated encryption by reducing/removing dm-integrity journaling overhead.
- **Risks:** Inline mode still tied to experimental authenticated encryption; output unit format changes can break parsers.
- **Study notes:** Key release for modern performance-focused encrypted-storage designs.

## FILE: `sources/base-system/cryptsetup/docs/v2.8.1-ReleaseNotes`
- **Purpose:** Bug-fix and documentation refinement release.
- **Important symbols/config:** Prevent activation of crafted LUKS2 keyslots using null cipher; PBKDF parallel-cost no-silent-decrease behavior.
- **Dependencies:** Meson/autoconf install/path consistency fixes.
- **Integration role:** Tightens unsafe crafted-header acceptance and parameter predictability.
- **Risks:** Crafted null-cipher keyslot containers blocked (security-hardening behavior change).
- **Study notes:** Mostly polish, but includes an important defensive activation check.

## FILE: `sources/base-system/cryptsetup/docs/v2.8.2-ReleaseNotes`
- **Purpose:** Bug-fix release for inline-integrity reporting, PBKDF serialization, and BITLK metadata robustness.
- **Important symbols/config:** Restores `--serialize-memory-hard-pbkdf` activation handling; BITLK Clear Key support.
- **Dependencies:** PHMAC support references kernel 6.17 and s390 tooling prerequisites.
- **Integration role:** Improves correctness in inline HW-tag and BitLocker metadata validation paths.
- **Risks:** Clear Key BITLK devices are effectively unencrypted and must be treated accordingly.
- **Study notes:** Important for mixed encrypted/unencrypted BitLocker-state handling logic.

## FILE: `sources/base-system/cryptsetup/docs/v2.8.3-ReleaseNotes`
- **Purpose:** Follow-up bug-fix release.
- **Important symbols/config:** Adds big-endian fix for BITLK metadata validation; otherwise repeats 2.8.2 changes.
- **Dependencies:** Big-endian platform correctness.
- **Integration role:** Completes 2.8.2 BITLK hardening for non-little-endian systems.
- **Risks:** Without this fix, BITLK metadata validation may fail on big-endian.
- **Study notes:** Treat as 2.8.2 + BE fix delta.

## FILE: `sources/base-system/cryptsetup/docs/v2.8.4-ReleaseNotes`
- **Purpose:** Targeted bug-fix release.
- **Important symbols/config:** Fix integritysetup grow in bitmap mode; fix size-byte reporting for >512 sector devices; BITLK recovery-passphrase fix regression.
- **Dependencies:** Affects bitmap-mode integrity and reporting logic.
- **Integration role:** Restores correctness for resize and status output after 2.8.0 reporting changes.
- **Risks:** Prior status byte fields could be misleading for large sectors.
- **Study notes:** Important for monitoring/automation relying on status size fields.

## FILE: `sources/base-system/cryptsetup/docs/v2.8.5-ReleaseNotes`
- **Purpose:** Bug-fix release with security-relevant FileVault parser hardening and broad quality fixes.
- **Important symbols/config:** FVAULT2 metadata-size validation fix; corrected repeated `crypt_load()` offset behavior; OpenSSL Argon2 thread limit raised.
- **Dependencies:** LibreSSL/OpenSSL/Meson portability fixes; kernel 7.0 test adjustments.
- **Integration role:** Strengthens parser robustness and reencryption lock/device-UUID safety checks.
- **Risks:** Crafted FileVault images could crash loader pre-fix.
- **Study notes:** Good example of combined external report + AI-assisted static-review hardening.

## FILE: `sources/base-system/cryptsetup/docs/v2.8.6-ReleaseNotes`
- **Purpose:** Regression fix release on top of 2.8.5.
- **Important symbols/config:** Fixes autotools tmpfiles.d locking-directory configuration regression; otherwise carries 2.8.5 fixes.
- **Dependencies:** Build-system/autotools packaging path.
- **Integration role:** Packaging/build reliability correction after prior release.
- **Risks:** Mostly deployment/config risk rather than runtime crypto risk.
- **Study notes:** If using autotools packaging, prefer 2.8.6 over 2.8.5 immediately.
