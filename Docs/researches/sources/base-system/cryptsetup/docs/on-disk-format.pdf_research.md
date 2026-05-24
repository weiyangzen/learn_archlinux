# Research: sources/base-system/cryptsetup/docs/on-disk-format.pdf

Source group: `group-001242-f69eea14c4a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/docs/ChangeLog.old`
- **Purpose:** Historical change log for early cryptsetup development (2004–2012), then explicitly deprecated as of 2012-12-21.
- **Important symbols/config:** References major CLI/API additions (`crypt_set_data_device`, `crypt_last_error`, `crypt_repair`, `luksHeaderBackup/Restore`, `veritysetup`, `cryptsetup-reencrypt`, TCRYPT support, `--allow-discards`, `--shared`, `--header`, FIPS toggles).
- **Dependencies:** Tracks shifts in backend/library/kernel coupling (device-mapper, loop, udev, gcrypt/OpenSSL/NSS/Nettle/kernel crypto API, FIPS libs).
- **Integration role:** Serves as a migration timeline for behavior/API/default changes across 1.0.x–1.6.x era.
- **Risks/study notes:** Not maintained after 1.6; must cross-check with VCS history for authoritative chronology. Useful for spotting regressions tied to specific releases.

### `sources/base-system/cryptsetup/docs/Keyring.txt`
- **Purpose:** Design and usage note for integrating cryptsetup with Linux kernel keyring for volume keys and passphrases.
- **Important symbols/config:** `crypt_set_keyring_to_link()`, `crypt_activate_by_keyslot_context()`, `crypt_keyslot_context_init_by_vk_in_keyring()`, `crypt_activate_by_keyring()`, `CRYPT_KC_TYPE_VK_KEYRING`; CLI options like `--link-vk-to-keyring`, `--volume-key-keyring`, token path via `luks2-keyring`.
- **Dependencies:** Linux kernel keyring service, key types (`user`/`logon`), `keyctl`, LUKS2 token support.
- **Integration role:** Explains secure activation workflows and reuse of cached key material without re-entering secrets.
- **Risks/study notes:** Key type matters (`logon` unreadable by userspace vs `user` readable). Incorrect key lifecycle handling can leave stale sensitive keys or break unattended unlock.

### `sources/base-system/cryptsetup/docs/LUKS2-locking.txt`
- **Purpose:** Defines lock model for safe LUKS2 metadata operations under concurrency.
- **Important symbols/config:** Metadata lock backends (block device lockfiles in `/run/lock/cryptsetup`, regular-file `flock`), reencryption lock, OPAL lock, optional `CRYPT_ACTIVATE_SERIALIZE_MEMORY_HARD_PBKDF`.
- **Dependencies:** `flock()`, lock directory permissions, Linux runtime behavior (udev/systemd side effects), LUKS2 dual metadata copies.
- **Integration role:** Core correctness contract for metadata read/repair/write paths and reencryption.
- **Risks/study notes:** Explicitly not cluster-aware; only serializes header I/O, not all multi-writer hazards. Lock ordering is critical to avoid deadlocks.

### `sources/base-system/cryptsetup/docs/doxyfile`
- **Purpose:** Doxygen configuration for generating public API docs.
- **Important symbols/config:** `INPUT = doxygen_index.h ../lib/libcryptsetup.h`, `OUTPUT_DIRECTORY=doxygen_api_docs`, `OPTIMIZE_OUTPUT_FOR_C=YES`, HTML+LaTeX enabled, `WARN_IF_UNDOCUMENTED=YES`.
- **Dependencies:** Doxygen 1.9.8 behavior and source headers; optional examples path.
- **Integration role:** Controls API-doc build quality and output structure for developers/integrators.
- **Risks/study notes:** `EXTRACT_ALL=NO` and missing docs warnings mean coverage depends heavily on source annotations; diagrams disabled (`HAVE_DOT=NO`), so relationship visualization is limited.

### `sources/base-system/cryptsetup/docs/doxygen_index.h`
- **Purpose:** Mainpage scaffold for generated libcryptsetup API documentation and example navigation.
- **Important symbols/config:** Sections around `crypt_init`, `crypt_format`, keyslot APIs, `crypt_load`, `crypt_activate_by_passphrase`, `crypt_get_active_device`, `crypt_init_by_name`, `crypt_deactivate`, logging examples.
- **Dependencies:** Doxygen parser and included example source files.
- **Integration role:** Developer onboarding document describing expected API flow and destructive-operation warnings.
- **Risks/study notes:** Text is explanatory, not normative behavior spec; real API guarantees must be validated against `libcryptsetup.h` and current implementation.

### `sources/base-system/cryptsetup/docs/on-disk-format.pdf`
- **Purpose:** Intended to document LUKS on-disk format.
- **Important symbols/config:** Binary PDF object stream present; plaintext content not readable from the provided chunk.
- **Dependencies:** PDF rendering/parsing tooling required for actual review.
- **Integration role:** Likely authoritative format reference for header/keyslot layout.
- **Risks/study notes:** This chunk is raw compressed PDF data; no safe semantic extraction here. Must open the PDF directly for accurate analysis.

### `sources/base-system/cryptsetup/docs/v1.0.7-ReleaseNotes`
- **Purpose:** Release deltas for 1.0.7 and 1.0.6→1.0.7.
- **Important symbols/config:** Keyslot deletion behavior changes, `--disable-selinux`, stricter `luksFormat` option validation, many error-handling/manpage/build fixes.
- **Dependencies:** device-mapper behavior, build tooling (`autogen`, automake), SELinux static-link requirements.
- **Integration role:** Baseline stabilization release before larger API evolution.
- **Risks/study notes:** Shows early fragility around error paths and metadata/keyslot operations; useful when tracing legacy compatibility quirks.

### `sources/base-system/cryptsetup/docs/v1.1.0-ReleaseNotes`
- **Purpose:** Major feature release notes for 1.1.0.
- **Important symbols/config:** New libcryptsetup API (old `crypt_options` API frozen), `luksHeaderBackup/Restore`, `luksSuspend/Resume`, `--master-key-file`, `--debug`, changed default cipher/key-size policy.
- **Dependencies:** Requires device-mapper + libgcrypt at build time; compatibility implications with older releases and hashes.
- **Integration role:** Establishes modern library-first architecture and key operational commands.
- **Risks/study notes:** Backward-incompatible defaults in plain mode; hash/cipher choice impacts interoperability.

### `sources/base-system/cryptsetup/docs/v1.1.1-ReleaseNotes`
- **Purpose:** Incremental fixes and alignment improvements since 1.1.0.
- **Important symbols/config:** udev synchronization integration (`--disable-udev` fallback), topology-aware payload alignment, `luksClose`/module-loading fixes.
- **Dependencies:** device-mapper udev capabilities, kernel topology ioctls.
- **Integration role:** Improves runtime reliability and alignment defaults on stacked storage.
- **Risks/study notes:** Behavior can differ by distro/kernel/libdevmapper capability; path and backend initialization fixes indicate prior edge-case failures.

### `sources/base-system/cryptsetup/docs/v1.1.2-ReleaseNotes`
- **Purpose:** Regression fix release centered on stdin/newline keyfile semantics.
- **Important symbols/config:** Clarifies `--key-file=-` binary behavior vs default stdin terminal-like behavior; adds `--key-file` support for `luksFormat`.
- **Dependencies:** Shell pipes/stdin handling and script environment.
- **Integration role:** Defines passphrase ingestion rules that scripts depend on.
- **Risks/study notes:** Pipe buffering secrecy caveat is explicit; scripting with stdin passphrases is operationally risky.

### `sources/base-system/cryptsetup/docs/v1.1.3-ReleaseNotes`
- **Purpose:** Small fix release.
- **Important symbols/config:** Alignment ioctl parameter fix, `activate_by_*` NULL-name handling, old libdevmapper udev compatibility, Polish translation.
- **Dependencies:** Architecture-specific ioctl semantics and libdevmapper versions.
- **Integration role:** Correctness patch for API behavior and portability.
- **Risks/study notes:** Indicates subtle ABI/runtime issues on non-x86 platforms.

### `sources/base-system/cryptsetup/docs/v1.2.0-ReleaseNotes`
- **Purpose:** Feature-heavy release notes for 1.2.0.
- **Important symbols/config:** RNG selection (`--use-random/--use-urandom`), UUID set/change, keyfile-size options, `--dump-master-key`, stricter in-use device checks, removed deprecated options/commands.
- **Dependencies:** dmsetup behavior, libtool/static linking, API consumers.
- **Integration role:** Consolidates command semantics and extends API (`crypt_get_type`, `crypt_resize`, `crypt_get_active_device`, RNG/UUID/device-name helpers).
- **Risks/study notes:** Sensitive master-key dump path is dangerous operationally; many deprecated paths removed.

### `sources/base-system/cryptsetup/docs/v1.3.0-ReleaseNotes`
- **Purpose:** Introduces multi-backend crypto architecture and new operational commands.
- **Important symbols/config:** `--with-crypto_backend` (gcrypt/openssl/nss/kernel), loop auto-allocation, keyfile-size cap, `luksChangeKey`, loop-AES compatibility mode.
- **Dependencies:** Selected crypto library performance/capability; kernel support for loop/userspace crypto API.
- **Integration role:** Decouples crypto provider and broadens compatibility use-cases.
- **Risks/study notes:** Backend speed differences affect PBKDF calibration and unlock latency; loop-AES support is compatibility-oriented and marked experimental.

### `sources/base-system/cryptsetup/docs/v1.3.1-ReleaseNotes`
- **Purpose:** Regression and robustness fixes after 1.3.0.
- **Important symbols/config:** `keyfile=-` create fix, `/sys`-based status path checks, create size handling, blockwise/lseek error-path fixes, optional Nettle backend.
- **Dependencies:** sysfs availability and backend compilation options.
- **Integration role:** Stabilizes behavior introduced in 1.3.0.
- **Risks/study notes:** Confirms regressions in keyfile and size handling in previous releases.

### `sources/base-system/cryptsetup/docs/v1.4.0-ReleaseNotes`
- **Purpose:** Major release removing old API and adding detached header/TRIM/shared features.
- **Important symbols/config:** Removal of `crypt_options` API; `--header` detached metadata flow; `--allow-discards`; `--shared`; keyslot-targeted `luksOpen`; new API (`crypt_init_by_name_and_header`, `crypt_set_data_device`, `crypt_get_iv_offset`).
- **Dependencies:** kernel features (TRIM, loop-control), dm-crypt behavior.
- **Integration role:** Expands deployment models (header separation) and tuning/perf/security knobs.
- **Risks/study notes:** Detached headers increase operator error risk; discard/shared options have explicit security/data-corruption caveats.

### `sources/base-system/cryptsetup/docs/v1.4.1-ReleaseNotes`
- **Purpose:** Minor release with Python binding merge and API fixes.
- **Important symbols/config:** Experimental `pycryptsetup` via `--enable--python`, `crypt_get_volume_key_size()` fix, API typo compatibility alias retained.
- **Dependencies:** Python build environment and partial binding scope.
- **Integration role:** Starts first-party Python integration for installer/tooling workflows.
- **Risks/study notes:** Binding is partial/experimental; not a stable full-API contract.

### `sources/base-system/cryptsetup/docs/v1.4.2-ReleaseNotes`
- **Purpose:** Adds repair and keyfile-offset capabilities; fixes detached-header UX issues.
- **Important symbols/config:** `--keyfile-offset`, `--new-keyfile-offset`, `crypt_repair()`, `--master-key-file` for `luksOpen`, UUID device spec support.
- **Dependencies:** Accurate header backups before repair attempts.
- **Integration role:** Introduces first-party metadata repair path and richer keyfile positioning controls.
- **Risks/study notes:** Repair is partial and potentially irreversible if core metadata/keyslots are damaged.

### `sources/base-system/cryptsetup/docs/v1.4.3-ReleaseNotes`
- **Purpose:** Bugfix/security-adjacent release plus FIPS extension notes.
- **Important symbols/config:** Readonly activation fixes, 4k keyslot wipe fix, relaxed `--shared`, `cipher_null` testing, retry-on-remove, `CRYPT_ACTIVATE_PRIVATE`, `--enable-fips`.
- **Dependencies:** libdevmapper retry semantics, gcrypt backend for FIPS RNG path.
- **Integration role:** Hardens operational edge cases and enables FIPS compliance workflows.
- **Risks/study notes:** Relaxed shared mappings explicitly push corruption risk to user responsibility.

### `sources/base-system/cryptsetup/docs/v1.5.0-ReleaseNotes`
- **Purpose:** Adds `veritysetup` and experimental `cryptsetup-reencrypt`.
- **Important symbols/config:** New CRYPT_VERITY API flows; reencryption flags like `--device-size`, `--reduce-device-size`, `--new`, `--use-directio`, `--test-passphrase`.
- **Dependencies:** dm-verity kernel support, loop/device handling, reliable backups for reencryption.
- **Integration role:** Extends cryptsetup beyond confidentiality to integrity (verity) and offline lifecycle changes (reencryption/decryption scenarios).
- **Risks/study notes:** Reencryption marked experimental with strong corruption risk on failures; operational safeguards are mandatory.

### `sources/base-system/cryptsetup/docs/v1.5.1-ReleaseNotes`
- **Purpose:** Improves privilege boundaries and keyslot introspection.
- **Important symbols/config:** Lazy DM/loop initialization, `crypt_keyslot_area()` API, verity hash image auto-creation, keyslot checker mention.
- **Dependencies:** privilege level, kernel/user capabilities for specific operations.
- **Integration role:** Allows more non-root-safe operations and better external diagnostics.
- **Risks/study notes:** Non-root support is partial; keyslot ops can still require privileged DM paths.

### `sources/base-system/cryptsetup/docs/v1.6.0-ReleaseNotes`
- **Purpose:** Large modernization release (syntax unification, TCRYPT, benchmarks, defaults).
- **Important symbols/config:** New `open`/`close` command model, TCRYPT/Vera-like handling foundations, `benchmark`, pwquality optional checks, XTS default cipher change.
- **Dependencies:** kernel userspace crypto API for TCRYPT/benchmark, build-system updates, legacy compatibility flags.
- **Integration role:** Unifies CLI UX across device types and broadens compatibility with TrueCrypt-like containers.
- **Risks/study notes:** Many behavior/default shifts; deprecated ChangeLog policy starts here (use VCS for details).

### `sources/base-system/cryptsetup/docs/v1.6.1-ReleaseNotes`
- **Purpose:** Stability and correctness fixes for TCRYPT/loop/device cleanup.
- **Important symbols/config:** loop-AES parsing validation, TCRYPT passphrase length enforcement (EPERM mapping), better deactivation error handling.
- **Dependencies:** TCRYPT parser, system libc/header variants.
- **Integration role:** Hardens corner cases in newer 1.6 feature set.
- **Risks/study notes:** Signals stricter input validation that can alter prior permissive script behavior.

### `sources/base-system/cryptsetup/docs/v1.6.2-ReleaseNotes`
- **Purpose:** Defensive fixes across CLI parsing, TCRYPT mapping, detached-header offsets, verity sizing.
- **Important symbols/config:** `isLuks` arg validation, TCRYPT partition/system encryption warnings, payload offset constraints, automake compatibility.
- **Dependencies:** partition metadata visibility, verity boundary math, build tooling.
- **Integration role:** Reduces ambiguous/unsafe invocation patterns.
- **Risks/study notes:** New guards may break legacy invocations that relied on looser parsing.

### `sources/base-system/cryptsetup/docs/v1.6.3-ReleaseNotes`
- **Purpose:** 4k-sector and TCRYPT compatibility fixes, benchmark reliability updates.
- **Important symbols/config:** reencryption on 4k sectors, loop/page-size handling for external headers, CBC+whitening support for old TrueCrypt (<4.1), `--tcrypt-backup`.
- **Dependencies:** kernel >=3.13 for some legacy TC support, sysfs partition offsets.
- **Integration role:** Improves real-world compatibility with sector-size and legacy container variants.
- **Risks/study notes:** Partition/image workflows remain sensitive; requires correct loop partition mapping.

### `sources/base-system/cryptsetup/docs/v1.6.4-ReleaseNotes`
- **Purpose:** Adds irreversible erase workflow and crypto/FIPS-related resilience updates.
- **Important symbols/config:** `erase`/`luksErase`, `whirlpool_gcryptbug`, `--disable-gcrypt-pbkdf2`, reencryption `--keep-key`, `--tries`/`--allow-discards` for TCRYPT.
- **Dependencies:** gcrypt version behavior, PBKDF2 backend selection, kernel/dm support.
- **Integration role:** Introduces explicit keyslot-destruction command and compatibility escape hatches for hash-library bugs.
- **Risks/study notes:** `erase` is irreversible without prior header backup; TCRYPT discard can violate hidden-volume assumptions.

### `sources/base-system/cryptsetup/docs/v1.6.5-ReleaseNotes`
- **Purpose:** Enables non-root LUKS header/keyslot operations when kernel crypto wrapper is available.
- **Important symbols/config:** fallback to temporary dm-crypt keyslot device if kernel API absent, Python3 support, Nettle PBKDF2 path, status-without-header relaxation.
- **Dependencies:** `CRYPTO_USER_API_SKCIPHER` kernel option and backend PBKDF2 support.
- **Integration role:** Improves least-privilege workflows and backend portability.
- **Risks/study notes:** Mixed execution paths (kernel API vs fallback) can produce privilege-dependent behavior differences.

### `sources/base-system/cryptsetup/docs/v1.6.6-ReleaseNotes`
- **Purpose:** Regression fixes from 1.6.5 and discard activation robustness.
- **Important symbols/config:** direct-IO fallback for unsupported devices, ESSIV hash fallback path, dm_crypt + discard activation fixes.
- **Dependencies:** kernel module load timing, crypto backend capabilities.
- **Integration role:** Restores operational stability after privilege/path refactors.
- **Risks/study notes:** Confirms 1.6.5 introduced keyslot access regressions on specific storage/backends.

### `sources/base-system/cryptsetup/docs/v1.6.7-ReleaseNotes`
- **Purpose:** Hosting migration note + VeraCrypt support and several usability/perf/security fixes.
- **Important symbols/config:** `--veracrypt`, `CRYPT_TCRYPT_VERA_MODES`, `--header` precedence in all LUKS commands, dm-crypt perf flags (`--perf-same_cpu_crypt`, `--perf-submit_from_crypt_cpus`), reencryption `--decrypt`.
- **Dependencies:** GitLab hosting references, Linux 4.0+ dm-crypt perf behavior.
- **Integration role:** Expands TCRYPT compatibility and gives low-level runtime tuning controls.
- **Risks/study notes:** Perf flags are kernel-sensitive and should be used only for diagnosed issues; reencryption/decrypt remains high-risk operationally.

### `sources/base-system/cryptsetup/docs/v1.6.8-ReleaseNotes`
- **Purpose:** Security hardening and stdin behavior fixes.
- **Important symbols/config:** null cipher requires empty LUKS password, correct stdin `-` handling for `luksAddKey`, loop-backed resize propagation.
- **Dependencies:** secure boot/integrity assumptions around header trust.
- **Integration role:** Mitigates header-manipulation attack class and improves script/test paths.
- **Risks/study notes:** Behavior change can break tests relying on non-empty passphrases with null cipher.

### `sources/base-system/cryptsetup/docs/v1.7.0-ReleaseNotes`
- **Purpose:** Default-policy refresh without API changes.
- **Important symbols/config:** default hash to SHA256, PBKDF2 default time to 2s, benchmark key-size fix, passwdqc optional integration.
- **Dependencies:** distro compile-time defaults, user unlock latency expectations.
- **Integration role:** Aligns defaults with hardening trends and improves KDF calibration fidelity.
- **Risks/study notes:** New defaults alter performance/UX and may affect cross-system expectation if mixed tooling uses different compile defaults.

### `sources/base-system/cryptsetup/docs/v1.7.1-ReleaseNotes`
- **Purpose:** Compatibility fixes for kernel crypto API changes and reencryption resilience.
- **Important symbols/config:** kernel API adaptation, reencryption log retention on path disappearance, stdin keyfile support for TCRYPT, stricter multi-keyfile validation.
- **Dependencies:** specific stable-kernel backport state.
- **Integration role:** Keeps cryptsetup functional across uneven kernel backports.
- **Risks/study notes:** Warns against `/dev/disk/by-uuid` for reencryption due to transient metadata removal.

### `sources/base-system/cryptsetup/docs/v1.7.2-ReleaseNotes`
- **Purpose:** dm-verity option expansion and multiple correctness fixes.
- **Important symbols/config:** `--ignore-corruption`, `--restart-on-corruption`, `--ignore-zero-blocks`; keyfile max off-by-one fix; resume interrupted decryption requirements.
- **Dependencies:** dm-verity kernel behavior and risk posture.
- **Integration role:** Exposes integrity-handling policy controls to operators.
- **Risks/study notes:** Corruption-handling flags materially change security/failure semantics; should be policy-reviewed before use.

### `sources/base-system/cryptsetup/docs/v1.7.3-ReleaseNotes`
- **Purpose:** Targeted bugfix release.
- **Important symbols/config:** verity offsets beyond 2GB fix, libcryptsetup default iteration-time consistency, PBKDF2 corner-case fix, OpenSSL 1.1.0 support.
- **Dependencies:** OpenSSL backend internals and large-device verity math.
- **Integration role:** Improves correctness for large devices and backend compatibility.
- **Risks/study notes:** Iteration-time bug implies some earlier devices might have weaker-than-intended or inconsistent KDF tuning.

### `sources/base-system/cryptsetup/docs/v1.7.4-ReleaseNotes`
- **Purpose:** Python wrapper and backend compatibility fixes plus runtime robustness.
- **Important symbols/config:** Python `luksFormat` hash/default handling, OpenSSL/LibreSSL compatibility fixes, verity overlap checks, loop allocation race fix.
- **Dependencies:** Python wrapper behavior, SSL library variants, loop device management.
- **Integration role:** Stabilizes mixed-language and mixed-SSL deployment environments.
- **Risks/study notes:** FD-leak and race fixes indicate potential issues in fork-heavy or concurrent environments before this release.

### `sources/base-system/cryptsetup/docs/v1.7.5-ReleaseNotes`
- **Purpose:** FIPS-mode and legacy TrueCrypt-header alignment fixes.
- **Important symbols/config:** weak-key handling in FIPS `luksFormat` algorithm testing, hidden legacy TC header alignment on 4k-sector media, dracut reencryption script fixes.
- **Dependencies:** FIPS-mode kernel/crypto behavior and device sector alignment.
- **Integration role:** Ensures compliance-friendly operation and better legacy container interoperability.
- **Risks/study notes:** Highlights subtle alignment and policy failures that can manifest only on specific hardware/security modes.



