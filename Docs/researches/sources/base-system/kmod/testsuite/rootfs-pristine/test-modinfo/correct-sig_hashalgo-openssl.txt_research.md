# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-sig_hashalgo-openssl.txt

Source group: `group-003519-4b00f36fe12c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-author.txt`
- Purpose: Golden output fixture for `modinfo` author-field extraction.
- Important symbols/configuration: Single expected author string: `Lucas De Marchi <lucas.demarchi@intel.com>`.
- Dependencies: Depends on a test module image whose metadata includes this exact `author`.
- Integration role: Used by `test-modinfo` assertions to verify field-specific output mode.
- Risks: Exact-string matching is brittle to formatting/canonicalization differences.
- Study notes: Confirms `modinfo` preserves angle-bracket email formatting.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-builtin.txt`
- Purpose: Golden fixture for `modinfo` output on a built-in (non-loadable) kernel module.
- Important symbols/configuration: `filename: (builtin)`, module `intel_uncore`, `license: GPL`, source path in `file: ...`, and one boolean parameter description.
- Dependencies: Requires kernel metadata for built-in module introspection support.
- Integration role: Validates that built-in modules report synthetic filename and still expose metadata/params.
- Risks: Sensitive to kernel version/source-tree metadata changes (description/param text).
- Study notes: Demonstrates that built-in modules are represented differently from `.ko` files but remain queryable.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-depends.txt`
- Purpose: Golden fixture for an empty `depends` query result.
- Important symbols/configuration: Intentionally blank content.
- Dependencies: Requires target module with no declared dependencies.
- Integration role: Verifies `modinfo -F depends` behavior for “no deps” case.
- Risks: Easy to mis-handle as missing file vs empty expected output.
- Study notes: Important negative test to ensure no placeholder text is emitted.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-description.txt`
- Purpose: Golden fixture for module description lookup.
- Important symbols/configuration: Expected text `dummy test module`.
- Dependencies: Depends on test module metadata containing this exact description.
- Integration role: Field-level correctness check for `description`.
- Risks: Minor wording changes in test module metadata will break fixture.
- Study notes: Simple sanity anchor for per-field extraction path.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-external.txt`
- Purpose: Expected output for an externally installed module path.
- Important symbols/configuration: `/lib/modules/external/mod-simple.ko`.
- Dependencies: Test rootfs layout must include this module at that location.
- Integration role: Validates path resolution/reporting for external module trees.
- Risks: Path assumptions can break across distro layouts or test rootfs changes.
- Study notes: Distinguishes external-module lookup from in-tree module locations.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-filename.txt`
- Purpose: Golden fixture for filename field of a local/simple module.
- Important symbols/configuration: `/mod-simple.ko`.
- Dependencies: Module lookup context that resolves this filename.
- Integration role: Checks raw `filename` field formatting (no extra metadata).
- Risks: Relative/absolute normalization differences could cause false failures.
- Study notes: Complements `correct-external.txt` by covering a different path form.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-license.txt`
- Purpose: Golden fixture for module license extraction.
- Important symbols/configuration: Expected `GPL` plus trailing blank line.
- Dependencies: Module metadata must expose license tag.
- Integration role: Verifies field-only output and newline handling.
- Risks: Whitespace/newline sensitivity in fixture comparison.
- Study notes: Useful for testing strict output normalization.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-parm.txt`
- Purpose: Golden fixture for parameter list when module has no exposed params (or none selected).
- Important symbols/configuration: Empty output.
- Dependencies: Target module metadata lacking `parm` entries in this scenario.
- Integration role: Negative test for `parm` field emission.
- Risks: Could hide regression if harness ignores empty vs absent output distinctions.
- Study notes: Pairs with non-empty param case in `correct-builtin.txt`.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-sig_hashalgo-openssl.txt`
- Purpose: Expected signature hash algorithm outputs under OpenSSL-enabled parsing path.
- Important symbols/configuration: Ordered values: `sha1`, `sha256`, `sha256`.
- Dependencies: Signature parsing backend and signed test modules with those algorithms.
- Integration role: Verifies algorithm decoding consistency across multiple modules.
- Risks: Backend differences or crypto-toolchain changes can alter reported value.
- Study notes: Third entry contrasts with non-OpenSSL fixture where same slot is `unknown`.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-sig_hashalgo.txt`
- Purpose: Expected signature hash algorithm outputs without OpenSSL-specific decoding behavior.
- Important symbols/configuration: `sha1`, `sha256`, `unknown`.
- Dependencies: Test modules and non-OpenSSL code path behavior.
- Integration role: Confirms fallback behavior when hash algorithm cannot be resolved.
- Risks: Platform build options may blur distinction between this and OpenSSL fixture.
- Study notes: Critical for cross-build determinism checks.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-sig_key-openssl.txt`
- Purpose: Expected signer key fingerprints under OpenSSL-enabled parsing.
- Important symbols/configuration: Two identical fingerprints plus a third distinct key (`26:DA:...`).
- Dependencies: Signed module corpus with multiple certs and OpenSSL decoding.
- Integration role: Validates key fingerprint extraction across several signed artifacts.
- Risks: Certificate regeneration invalidates fixtures immediately.
- Study notes: Third key entry likely tied to autogenerated kernel key scenario.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-sig_key.txt`
- Purpose: Non-OpenSSL expected signer key outputs.
- Important symbols/configuration: Two identical fingerprints only.
- Dependencies: Non-OpenSSL parsing path and corresponding module set.
- Integration role: Baseline for comparing crypto-backend feature differences.
- Risks: Missing third entry can mask module-coverage drift if test selection changes.
- Study notes: Highlights backend-dependent visibility of signature metadata.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-signer-openssl.txt`
- Purpose: OpenSSL-path expected signer names.
- Important symbols/configuration: Two entries `Magrathea: Glacier signing key`, third `Build time autogenerated kernel key`.
- Dependencies: Signed test modules with both custom and autogenerated cert subjects.
- Integration role: Ensures signer subject string decoding works and preserves order.
- Risks: Subject string formatting may vary with certificate generation tooling.
- Study notes: Demonstrates mixed signing provenance within fixture set.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct-signer.txt`
- Purpose: Non-OpenSSL expected signer-name output.
- Important symbols/configuration: Two `Magrathea: Glacier signing key` entries; no third signer.
- Dependencies: Non-OpenSSL parser behavior and selected modules.
- Integration role: Counterpart to OpenSSL fixture for feature-difference assertions.
- Risks: Divergence between module set and expected line count.
- Study notes: Confirms reduced metadata visibility in fallback path.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-modinfo/correct.txt`
- Purpose: Full `modinfo` golden output for two ext4 test modules signed with different hash algorithms.
- Important symbols/configuration: Repeated block fields include `filename`, `license`, `description`, `author`, aliases (`ext3`, `ext2`), `depends` (`mbcache,jbd2`), `intree: Y`, `vermagic: 3.7.0 SMP mod_unload`, signer/key, and `sig_hashalgo` (`sha1` then `sha256`).
- Dependencies: Requires both `/ext4-x86_64-sha1.ko` and `/ext4-x86_64-sha256.ko` fixtures plus signature metadata parsing.
- Integration role: End-to-end regression oracle for default multi-module `modinfo` output formatting and field ordering.
- Risks: Highly brittle to kernel metadata/version changes (`vermagic`, author string variants, field order, spacing).
- Study notes: Central reference fixture; other `correct-*` files are field-focused slices of this broader behavior.

