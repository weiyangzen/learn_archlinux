# Research: sources/base-system/cryptsetup/man/cryptsetup-luksHeaderRestore.8.adoc

Source group: `group-001264-2c0861ba1be6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/man/Makemodule.am`
- Purpose: Automake rules for packaging/building cryptsetup-family manpages from AsciiDoc.
- Important symbols/configuration: `ADOCFILES_COMMON`, `ADOCFILES`, `CRYPTSETUP_MANPAGES`, `CRYPTSETUP_MANLINKS`, feature-gated `MANPAGES` via `CRYPTSETUP/VERITYSETUP/INTEGRITYSETUP/SSHPLUGIN_TOKEN`, `.8.adoc.8` suffix rule using `$(ASCIIDOCTOR)`.
- Dependencies: Automake conditionals, Asciidoctor, prebuilt manpages fallback via `HAVE_MANPAGES`, `man/meson_dist_convert.sh`.
- Integration role: Defines what ships in `man8`, how aliases are installed, and dist-time generation behavior (`dist-hook: gen-man-dist`).
- Risks/study notes: Two build systems exist (Automake + Meson); list drift between them can silently desync delivered docs.

## FILE: `sources/base-system/cryptsetup/man/common_footer.adoc`
- Purpose: Shared footer fragment for manpages.
- Important symbols/configuration: `REPORTING BUGS`, `SEE ALSO`, project links.
- Dependencies: Included by most `*.8.adoc` pages via `include::man/common_footer.adoc[]`.
- Integration role: Standardizes support/reporting guidance across all command docs.
- Risks/study notes: Centralized link target means stale URLs affect all pages at once.

## FILE: `sources/base-system/cryptsetup/man/common_options.adoc`
- Purpose: Canonical shared options catalog, conditionally rendered per action.
- Important symbols/configuration: Heavy use of AsciiDoc conditionals (`ifdef::ACTION_*[]`, `COMMON_OPTIONS`) to scope options to command pages.
- Dependencies: Included by action pages; relies on each page defining `:ACTION_*:` attributes correctly.
- Integration role: Single source of truth for option semantics, warnings, kernel/version constraints, and security caveats.
- Risks/study notes: Very high coupling; wrong action tag or typo can expose/hide incorrect options in generated manpages.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-benchmark.8.adoc`
- Purpose: Manpage for cipher/KDF benchmarking action.
- Important symbols/configuration: `:ACTION_BENCHMARK:`, options subset (`--cipher`, `--key-size`, `--pbkdf*`, `--hash`, `--iter-time`).
- Dependencies: `common_options.adoc`, kernel crypto userspace API (`CRYPTO_USER_API_SKCIPHER`).
- Integration role: Documents performance-estimation workflow for tuning cryptsetup choices.
- Risks/study notes: Explicitly memory-only benchmark; easy to overinterpret as real disk throughput.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-bitlkDump.8.adoc`
- Purpose: Manpage for dumping BitLocker-compatible header/volume key info.
- Important symbols/configuration: `:ACTION_BITLKDUMP:`, `--dump-volume-key`, `--volume-key-file`.
- Dependencies: `common_options.adoc` and credential input options.
- Integration role: Inspection/debug tooling for BITLK containers.
- Risks/study notes: Strong secret-exposure warning; dumped volume key bypasses passphrase protections.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-close.8.adoc`
- Purpose: Manpage for deactivating mappings and wiping key from kernel memory.
- Important symbols/configuration: `:ACTION_CLOSE:`, aliases (`remove`, `plainClose`, etc.), `--deferred`, `--cancel-deferred`.
- Dependencies: Active dm-crypt mapping state.
- Integration role: Lifecycle shutdown endpoint complementary to `open`.
- Risks/study notes: Deferred semantics can surprise automation if close is not immediate.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-config.8.adoc`
- Purpose: Manpage for persistent LUKS2 header config changes.
- Important symbols/configuration: `:ACTION_CONFIG:`, `--priority`, `--label`, `--subsystem`, `--key-slot`.
- Dependencies: LUKS2-only metadata model.
- Integration role: Header-level policy/metadata mutation without reencryption.
- Risks/study notes: Mis-set keyslot priority can impact unlock behavior.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-convert.8.adoc`
- Purpose: Manpage for LUKS1/LUKS2 format conversion.
- Important symbols/configuration: mandatory `--type luks1|luks2`, strict constraints for LUKS2→LUKS1.
- Dependencies: Inactive device requirement; keyslot/PBKDF compatibility constraints.
- Integration role: Migration path between metadata generations.
- Risks/study notes: Crash/media-error can destroy header; backup requirement is explicit and critical.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-erase.8.adoc`
- Purpose: Manpage for erasing all keyslots (or OPAL factory reset path).
- Important symbols/configuration: aliases `erase`/`luksErase`, `--hw-opal-factory-reset`.
- Dependencies: LUKS/OPAL device mode.
- Integration role: Irreversible decommissioning/credential destruction action.
- Risks/study notes: Erase removes key material, not ciphertext data wipe; OPAL factory reset scope is whole drive.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-fvault2Dump.8.adoc`
- Purpose: Manpage for dumping FileVault2-compatible header/volume key info.
- Important symbols/configuration: uses `:ACTION_BITLKDUMP:` option profile; `--dump-volume-key`.
- Dependencies: `common_options.adoc`.
- Integration role: Inspection/debug for FVAULT2 compatibility layer.
- Risks/study notes: Same key-exposure risk profile as `bitlkDump`.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-isLuks.8.adoc`
- Purpose: Manpage for LUKS format detection.
- Important symbols/configuration: `:ACTION_ISLUKS:`, optional `--type`, verbose mode behavior.
- Dependencies: Device/header probing.
- Integration role: Low-level predicate used by scripts/automation.
- Risks/study notes: Human-readable success text is secondary; scripts should rely on return code.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksAddKey.8.adoc`
- Purpose: Manpage for adding new LUKS passphrases/keyslots.
- Important symbols/configuration: supports interactive/file/token-based old/new key flows; `--unbound`, per-keyslot LUKS2 tuning options.
- Dependencies: Existing valid unlock path (passphrase/token/volume key) unless unbound flow.
- Integration role: Primary credential enrollment operation.
- Risks/study notes: Complexity of token/keyfile combinations is high; incorrect mode selection can weaken ops hygiene.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksChangeKey.8.adoc`
- Purpose: Manpage for rotating an existing passphrase.
- Important symbols/configuration: optional `--key-slot`, PBKDF tuning, LUKS2 per-slot parameters.
- Dependencies: Valid existing passphrase/keyfile.
- Integration role: Credential rotation without changing bulk data key.
- Risks/study notes: Overwrite path can brick access on media failure if no spare slot/space.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksConvertKey.8.adoc`
- Purpose: Manpage for converting LUKS2 keyslot PBKDF parameters.
- Important symbols/configuration: `--pbkdf*`, optional `--key-slot`, keyslot cipher/key-size options.
- Dependencies: LUKS2 keyslot and valid passphrase.
- Integration role: Security/performance retuning of key derivation for existing slots.
- Risks/study notes: Overwrite risk similar to `luksChangeKey` when no free slot.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksDump.8.adoc`
- Purpose: Manpage for dumping LUKS header data, JSON metadata, or volume key.
- Important symbols/configuration: `--dump-volume-key`, `--dump-json-metadata`, `--unbound`, `--key-slot`.
- Dependencies: Optional passphrase/keyfile for secret dump paths.
- Integration role: Core introspection tool for audits and troubleshooting.
- Risks/study notes: Volume key handling is highly sensitive; explicit warning about bypassing passphrase and header.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksFormat.8.adoc`
- Purpose: Manpage for initializing LUKS containers.
- Important symbols/configuration: default LUKS2, `--type`, key/PBKDF/cipher/integrity/OPAL options.
- Dependencies: Device must be unused/unmapped; optional OPAL support paths.
- Integration role: Entry point for creating encrypted containers and policy baseline.
- Risks/study notes: Reformat regenerates volume key; old data irrecoverable without backup.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksHeaderBackup.8.adoc`
- Purpose: Manpage for binary backup of LUKS header + keyslot area.
- Important symbols/configuration: mandatory `--header-backup-file`.
- Dependencies: Access to source header device/file.
- Integration role: Disaster recovery prerequisite for many risky operations.
- Risks/study notes: Backup file itself is sensitive; it preserves decryptability of prior credentials.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksHeaderRestore.8.adoc`
- Purpose: Manpage for restoring LUKS header backup.
- Important symbols/configuration: mandatory `--header-backup-file`; replaces all keyslots.
- Dependencies: Header/backup geometry compatibility (volume key size/data offset) unless empty header target.
- Integration role: Recovery path after metadata damage.
- Risks/study notes: Restored key universe reverts to backup state; later credential changes are lost.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksKillSlot.8.adoc`
- Purpose: Manpage for wiping one keyslot by numeric ID.
- Important symbols/configuration: positional `<number>`, batch-mode behavior, stdin implicit `-q`.
- Dependencies: Remaining credential proof unless batch/no-passphrase paths.
- Integration role: Fine-grained credential revocation.
- Risks/study notes: Last-slot deletion can render container permanently inaccessible, with reduced warnings in scripted/stdin mode.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksRemoveKey.8.adoc`
- Purpose: Manpage for removing a passphrase by value (not slot id).
- Important symbols/configuration: passphrase via prompt/positional/`--key-file`; stdin implies batch.
- Dependencies: Matching passphrase and header access.
- Integration role: Credential revocation by secret material.
- Risks/study notes: Same last-passphrase destruction risk; operation does not wipe encrypted payload.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksResume.8.adoc`
- Purpose: Manpage for resuming suspended LUKS mapping and reinstating key.
- Important symbols/configuration: token options, `--tries`, keyring controls, external token controls.
- Dependencies: Prior `luksSuspend`, available unlock method.
- Integration role: Runtime recovery path after suspend.
- Risks/study notes: Token/keyring policy can affect unattended recovery behavior.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksSuspend.8.adoc`
- Purpose: Manpage for suspending active mapping and wiping in-kernel key.
- Important symbols/configuration: minimal options (`--header`, `--disable-locks`), deadlock warning.
- Dependencies: Active mapping and safe execution environment.
- Integration role: Temporary lock state for active encrypted volumes.
- Risks/study notes: IO blocks indefinitely; does not purge plaintext from caches/filesystem metadata.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-luksUUID.8.adoc`
- Purpose: Manpage for printing/changing LUKS UUID.
- Important symbols/configuration: `--uuid`, `--type`.
- Dependencies: LUKS header access.
- Integration role: Metadata identity management for boot/config tooling.
- Risks/study notes: UUID changes can break external references (crypttab scripts) if not synchronized.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-open.8.adoc`
- Purpose: Comprehensive manpage for activating encrypted mappings across supported types.
- Important symbols/configuration: type-specific sections (`plain`, `luks`, `loopaes`, `tcrypt`, `bitlk`, `fvault2`) and many aliases.
- Dependencies: dm-crypt, token plugins, kernel crypto features; per-type required options differ.
- Integration role: Central operational entry point for mounting/using encrypted volumes.
- Risks/study notes: Alias argument-order differences (`create`) and type-specific caveats are common footguns.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-reencrypt.8.adoc`
- Purpose: Manpage for in-place LUKS reencryption/encrypt/decrypt workflows.
- Important symbols/configuration: mode flags `--encrypt/--decrypt`, LUKS2 online/offline behavior, resilience/hotzone/progress controls.
- Dependencies: LUKS version-specific logic, active mapping detection, recovery/repair interaction.
- Integration role: Enables key/cipher/sector-size transitions and plaintext↔LUKS conversion paths.
- Risks/study notes: Highest-risk command set; interruption/crash handling differs between LUKS1 and LUKS2 and demands backups.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-refresh.8.adoc`
- Purpose: Manpage for updating active mapping parameters without deactivation.
- Important symbols/configuration: perf flags, `--allow-discards`, LUKS2 `--persistent`, `--integrity-no-journal`.
- Dependencies: Active mapping and type-compatible options.
- Integration role: Runtime tuning/policy updates with minimal downtime.
- Risks/study notes: Persistent flags write into metadata; accidental persistence can alter future activations unexpectedly.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-repair.8.adoc`
- Purpose: Manpage for repair of recoverable LUKS metadata corruption and reencryption metadata updates.
- Important symbols/configuration: `--type`, passphrase/keyfile options for reencryption-keyslot verification.
- Dependencies: LUKS-only support; optional reencryption recovery context.
- Integration role: Last-resort metadata remediation utility.
- Risks/study notes: Detection may false-positive; keyslot corruption itself is not recoverable without backups.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-resize.8.adoc`
- Purpose: Manpage for resizing active mapping view.
- Important symbols/configuration: `--size`, `--device-size`, token/keyring retrieval logic, external token controls.
- Dependencies: Active mapping; underlying device geometry changes handled externally.
- Integration role: Operational resize bridge after partition/LV adjustments.
- Risks/study notes: Only mapped view changes; misunderstanding this can cause filesystem/device size mismatches.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-ssh.8.adoc`
- Purpose: Manpage for experimental SSH token plugin management tool.
- Important symbols/configuration: `add` action, required `--ssh-server/--ssh-user/--ssh-keypath/--ssh-path`, optional `--key-slot`.
- Dependencies: LUKS2 token infrastructure and network-accessible SSH endpoint with stored passphrase file.
- Integration role: External secret retrieval integration for unattended unlock scenarios.
- Risks/study notes: Token metadata (server/user/paths) stored plaintext in header; operational secrecy concerns.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-status.8.adoc`
- Purpose: Manpage for reporting mapping status.
- Important symbols/configuration: `:ACTION_STATUS:` with minimal options.
- Dependencies: Active mapping identified by `<name>`.
- Integration role: Low-overhead introspection command used by scripts/admins.
- Risks/study notes: Sparse option surface; relies on upstream command output stability for automation parsing.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-tcryptDump.8.adoc`
- Purpose: Manpage for dumping TrueCrypt/VeraCrypt-compatible header or volume key info.
- Important symbols/configuration: `--tcrypt-hidden/system/backup`, VeraCrypt PIM controls, repeatable `--key-file`.
- Dependencies: TCRYPT compatibility path and crypto API.
- Integration role: Forensics/troubleshooting for non-LUKS containers.
- Risks/study notes: Volume key dump can expose full decrypt capability; keyfile semantics differ from LUKS.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup-token.8.adoc`
- Purpose: Manpage for LUKS2 token CRUD and assignments.
- Important symbols/configuration: actions `add/remove/import/export/unassign`, `--token-id`, `--key-description`, `--json-file`, `--token-replace`.
- Dependencies: LUKS2 metadata and optional external token plugins.
- Integration role: Token lifecycle management backing automated unlock and policy workflows.
- Risks/study notes: `token remove` is type-agnostic and can delete non-keyring tokens unintentionally.

## FILE: `sources/base-system/cryptsetup/man/cryptsetup.8.adoc`
- Purpose: Top-level reference for cryptsetup concepts, actions, compatibility layers, warnings, and return codes.
- Important symbols/configuration: action taxonomy (plain/LUKS/extensions), extensive notes on passphrase/PBKDF/RNG/integrity/locking.
- Dependencies: Links out to all action-specific manpages and external subsystems (dm-crypt, dm-integrity, dm-verity, OPAL).
- Integration role: Authoritative conceptual and operational guide for the whole tool suite.
- Risks/study notes: Dense content with many caveats; critical for understanding safe sequencing before destructive operations.

## FILE: `sources/base-system/cryptsetup/man/integritysetup.8.adoc`
- Purpose: Full manpage for dm-integrity management utility.
- Important symbols/configuration: actions (`format/open/close/status/dump/resize`), integrity/journal/bitmap/FEC-like options, legacy compatibility flags.
- Dependencies: Kernel `dm-integrity` support, sometimes specific kernel minimum versions, superuser privileges.
- Integration role: Standalone integrity tooling and foundation for authenticated LUKS2 stacks.
- Risks/study notes: Journal/bitmap/recalculate modes trade reliability vs performance; incorrect flags can weaken integrity guarantees.

## FILE: `sources/base-system/cryptsetup/man/meson.build`
- Purpose: Meson equivalent of manpage build/install orchestration.
- Important symbols/configuration: tuples of `adoc` + aliases, feature gating by Meson options (`cryptsetup`, `veritysetup`, `integritysetup`, `ssh-token`), `use_asciidoc`, `prebuilt_manpages_exist`.
- Dependencies: Meson `fs` module, Asciidoctor tool, `meson_dist_convert.sh`.
- Integration role: Primary build-graph integration for modern build flow, including dist script hookup and install targets.
- Risks/study notes: Must stay aligned with Automake lists; mismatch can cause missing aliases or inconsistent packaging across build systems.

## FILE: `sources/base-system/cryptsetup/man/meson_dist_convert.sh`
- Purpose: Dist-time helper generating manpages from AsciiDoc in parallel.
- Important symbols/configuration: requires `MESON_DIST_ROOT`, args (`asciidoctor`, `release version`, `adocfiles`), parallelism via `nproc`.
- Dependencies: POSIX shell, Asciidoctor, `nproc`, Meson dist environment.
- Integration role: Ensures tarball contains generated manpages even when built from source distribution.
- Risks/study notes: Unquoted `cd $MESON_DIST_ROOT/man` and argument handling are simple but assume sane paths/environment.

## FILE: `sources/base-system/cryptsetup/man/veritysetup.8.adoc`
- Purpose: Full manpage for dm-verity (read-only integrity verification) utility.
- Important symbols/configuration: actions (`format/open/verify/close/status/dump`), root-hash handling, corruption-policy flags, optional FEC options.
- Dependencies: Kernel `dm-verity`, trusted root hash management, possible kernel-version-specific features (`--use-tasklets`, signatures).
- Integration role: Provides integrity-only read path, often used in secure boot/immutable image flows.
- Risks/study notes: Security model hinges on trusted root hash; permissive corruption flags (`--ignore-corruption`) can undermine integrity guarantees.

