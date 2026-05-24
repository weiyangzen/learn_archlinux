# Research: sources/base-system/efivar/tests/test.sbchooser.sha512.vs.sha256.vs.dbx.explain.goal.txt

Source group: `group-002007-84b69c42d01d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/efivar/tests/.gitignore`
- **Purpose:** Keeps generated test artifacts out of git while retaining canonical binary fixtures (`*.cer`, `*.esl`, `*.var`).
- **Key config:** Ignores `*.result*`, derived dumps (`*.esl.txt`, `*.export.var`), and most `test.*` outputs; explicitly keeps one goal annotation file.
- **Integration role:** Supports deterministic test runs in `tests/Makefile` without polluting source control.
- **Risks / study notes:** Pattern exceptions are subtle; accidental rename can hide required golden files from version control.

### `sources/base-system/efivar/tests/Makefile`
- **Purpose:** Main regression harness for `efivar`, `efisecdb`, `sbchooser`, and threading checks.
- **Important symbols/config:** `TESTS`, `GRUB_PREFIX`, `VALGRIND`, verbosity controls (`V`, `quiet`, `loud`), `MALLOC_PERTURB_` randomized allocator noise, `LD_LIBRARY_PATH=$(TOPDIR)/src`.
- **Dependencies:** External `grub2-editenv` (or `GRUB_PREFIX` override), local binaries in `../src` (`efivar`, `efisecdb`, `sbchooser`, `thread-test`), coreutils (`cmp`, `diff`, `truncate`, `sort`).
- **Integration role:** Validates binary format round-trips, ESL add/remove/sort behavior, db/dbx trust decisions, and explanation text output.
- **Risks / study notes:** Randomized `sort -R` plus `MALLOC_PERTURB_` is good for stability testing but can make failures intermittent; duplicate `EFIVAR ?=` assignment is harmless but noisy.

### `sources/base-system/efivar/tests/db.msft2011`
- **Purpose:** Binary EFI Signature List fixture containing Microsoft 2011 trust material.
- **Important symbols/config:** X.509 list type (`x509_cert` GUID in binary), Microsoft owner GUID appears in related decoded outputs.
- **Dependencies:** Consumed by `sbchooser` tests and parse/dump paths in `efisecdb`.
- **Integration role:** Baseline db trust source for older Microsoft signer chain behavior.
- **Risks / study notes:** Opaque binary; best inspected via `efisecdb --dump --annotate`.

### `sources/base-system/efivar/tests/db.msft2023`
- **Purpose:** Binary ESL fixture for Microsoft UEFI CA 2023 trust entries.
- **Important symbols/config:** Contains newer Microsoft trust chain data used in mixed db scenarios.
- **Dependencies:** Used directly by `sbchooser` db ordering and trust-selection tests.
- **Integration role:** Enables comparison of legacy-vs-new trust policies/signers.
- **Risks / study notes:** Binary fixture drift would silently change expected sbchooser outcomes.

### `sources/base-system/efivar/tests/db.shim-13-0.2.fedora.x64.sha256`
- **Purpose:** Hash-only db entry fixture for shim 13 payload (SHA-256).
- **Important symbols/config:** SHA-256 signature-list GUID and one 32-byte digest.
- **Dependencies:** `sbchooser` hash trust tests.
- **Integration role:** Competes with SHA-512 and cert-based trust in ranking tests.
- **Risks / study notes:** Digest mismatch with sample EFI binaries breaks trust expectations.

### `sources/base-system/efivar/tests/db.shim-13-0.2.fedora.x64.sha384`
- **Purpose:** Hash-only fixture for same shim using SHA-384.
- **Important symbols/config:** SHA-384 signature-list GUID; 48-byte digest.
- **Dependencies:** Potentially used for algorithm-strength comparisons.
- **Integration role:** Complements SHA-256/SHA-512 coverage.
- **Risks / study notes:** Not all listed tests in this chunk invoke SHA-384 directly; may be used by other groups.

### `sources/base-system/efivar/tests/db.shim-13-0.2.fedora.x64.sha512`
- **Purpose:** Hash-only fixture for shim 13 using SHA-512.
- **Important symbols/config:** SHA-512 signature-list GUID; 64-byte digest.
- **Dependencies:** Used in `sha512 vs sha256` and `sha512 vs db` sbchooser tests.
- **Integration role:** Exercises preference/ordering for stronger hash algorithms.
- **Risks / study notes:** If parser treats algorithms inconsistently, ranking regressions show up here.

### `sources/base-system/efivar/tests/db.shim-15-7.el7_2.x64.sha256`
- **Purpose:** SHA-256 hash db fixture for shim 15-7.
- **Important symbols/config:** One SHA-256 digest entry.
- **Dependencies:** `sbchooser` comparison with SHA-512/untrusted scenarios.
- **Integration role:** Lower-strength hash reference in trust sorting.
- **Risks / study notes:** Same binary format caveats as other compact db fixtures.

### `sources/base-system/efivar/tests/db.shim-15-7.el7_2.x64.sha384`
- **Purpose:** SHA-384 hash fixture for shim 15-7.
- **Important symbols/config:** One SHA-384 digest entry.
- **Dependencies:** Hash parser/selector code paths.
- **Integration role:** Broadens algorithm coverage.
- **Risks / study notes:** Limited visibility in this manifest chunk on direct assertions.

### `sources/base-system/efivar/tests/db.shim-15-7.el7_2.x64.sha512`
- **Purpose:** SHA-512 hash fixture for shim 15-7.
- **Important symbols/config:** One SHA-512 digest used as trusted db material.
- **Dependencies:** `sbchooser` trust-vs-untrusted and trust-vs-sha256 tests.
- **Integration role:** Usually expected to outrank SHA-256 entries in goal outputs.
- **Risks / study notes:** Hash fixture integrity is critical because tests assert exact textual reasoning.

### `sources/base-system/efivar/tests/test-threading`
- **Purpose:** Shell driver for basic libefivar thread-safety checks.
- **Important symbols/config:** Sets `EFIVARFS_PATH` to local scratch dir, `LIBEFIVAR_OPS=efivarfs`, runs `thread-test -t 1/2/4/64`.
- **Dependencies:** `realpath`, local `src/thread-test`, writable filesystem.
- **Integration role:** Ensures multi-thread operations function in efivarfs backend mode.
- **Risks / study notes:** `set -e` stops at first failure; no cleanup trap if interrupted.

### `sources/base-system/efivar/tests/test.bootorder.var.goal.var`
- **Purpose:** Golden EFI variable blob for `BootOrder`.
- **Important symbols/config:** UTF-16 name `BootOrder`, global-variable GUID area, boot option sequence payload.
- **Dependencies:** Consumed by `efivar -i/-e/-D` round-trip test.
- **Integration role:** Validates preserving ordering and format through import/export.
- **Risks / study notes:** Binary endian/layout assumptions are architecture-sensitive.

### `sources/base-system/efivar/tests/test.conin.var.goal.var`
- **Purpose:** Golden EFI variable blob for console input device variable (`ConInDev`/ConIn-related payload).
- **Important symbols/config:** UTF-16 variable naming and device path structures.
- **Dependencies:** Round-trip through `efivar` conversion modes.
- **Integration role:** Covers more complex variable data than simple scalar lists.
- **Risks / study notes:** Device-path parsing bugs often surface as minor binary diffs.

### `sources/base-system/efivar/tests/test.dmpstore.export.new.goal.var`
- **Purpose:** Expected DMPSTORE-formatted output when GRUB env includes modern warning line.
- **Important symbols/config:** Contains `# WARNING: Do not edit...` line and padded env block.
- **Dependencies:** Compared against `efivar ... -D` output in `test.dmpstore.export`.
- **Integration role:** Handles version-variant GRUB env formatting.
- **Risks / study notes:** Exact text/padding sensitive to grub-editenv behavior changes.

### `sources/base-system/efivar/tests/test.dmpstore.export.old.goal.var`
- **Purpose:** Expected DMPSTORE output for older GRUB env format (no warning line).
- **Important symbols/config:** Same core variable content, different header text.
- **Dependencies:** Branch selected by grep in Makefile.
- **Integration role:** Backward compatibility for differing GRUB versions.
- **Risks / study notes:** Conditional comparison logic can mask subtle semantic differences if both variants drift.

### `sources/base-system/efivar/tests/test.efivar.export.new.goal.var`
- **Purpose:** Expected libefivar-format export for modern GRUB env variant.
- **Important symbols/config:** Includes efivar header wrapper + GRUB_ENV payload with warning line.
- **Dependencies:** `test.efivar.export` comparisons.
- **Integration role:** Validates non-DMPSTORE export mode.
- **Risks / study notes:** Binary header fields must remain stable across code changes.

### `sources/base-system/efivar/tests/test.efivar.export.old.goal.var`
- **Purpose:** Legacy libefivar-format expected output (old GRUB env text).
- **Important symbols/config:** Same structure as new variant minus warning line.
- **Dependencies:** Version-sensitive branch in test target.
- **Integration role:** Compatibility check for legacy grub metadata.
- **Risks / study notes:** Similar risk profile as `.new` counterpart.

### `sources/base-system/efivar/tests/test.esl.annotation.esl`
- **Purpose:** Binary ESL fixture containing four SHA-256 entries.
- **Important symbols/config:** SHA-256 signature type GUID and repeated owner GUID (`{redhat}` per decoded goal).
- **Dependencies:** Copied and dumped by pattern rules into annotated text.
- **Integration role:** Base input for `test.esl.annotation` comparison.
- **Risks / study notes:** Serves as canonical “known good” binary for dump formatting.

### `sources/base-system/efivar/tests/test.esl.annotation.esl.goal.txt`
- **Purpose:** Human-readable expected dump/annotation of `test.esl.annotation.esl`.
- **Important symbols/config:** Explicit offsets, list/header/signature sizes, owner GUID mapping, full SHA256 digests.
- **Dependencies:** Output of `efisecdb --dump --annotate -s none`.
- **Integration role:** Validates parser and annotation formatting stability.
- **Risks / study notes:** Extremely brittle to formatting changes even when semantics are unchanged.

### `sources/base-system/efivar/tests/test.esl.cert.addition.cert.cer`
- **Purpose:** X.509 certificate fixture used for ESL add/remove-by-cert tests.
- **Important symbols/config:** DER cert blob (Intel signer cert in subject fields).
- **Dependencies:** `efisecdb -c ... -a/-r` operations.
- **Integration role:** Ensures cert-based ESL manipulation path works.
- **Risks / study notes:** Certificate expiry is irrelevant to parsing but may confuse future readers.

### `sources/base-system/efivar/tests/test.esl.cert.addition.cert.esl.goal`
- **Purpose:** Expected ESL after adding the Intel cert entry to existing SHA256 list source.
- **Important symbols/config:** Starts with x509 list then includes SHA256 list blocks.
- **Dependencies:** Compared against generated `.result` in cert-add/remove flow.
- **Integration role:** Golden binary for multi-list ESL composition.
- **Risks / study notes:** Binary concatenation order matters for strict cmp.

### `sources/base-system/efivar/tests/test.esl.cert.addition.esl.goal`
- **Purpose:** Golden output for cert addition scenario (same effective content class as previous file).
- **Important symbols/config:** Combined x509 + SHA256 entries in expected order.
- **Dependencies:** `test.esl.cert.addition` cmp + optional diff via dumped text.
- **Integration role:** Primary assertion target for cert insertion behavior.
- **Risks / study notes:** Near-duplicate fixtures can be confusing; naming distinction is subtle.

### `sources/base-system/efivar/tests/test.esl.cert.removal.esl.goal`
- **Purpose:** Expected ESL after removing the previously added cert entry.
- **Important symbols/config:** Returns to SHA256-only list structure.
- **Dependencies:** `efisecdb -r -c` path.
- **Integration role:** Confirms reversible cert manipulation.
- **Risks / study notes:** Removal criteria must match exact cert encoding; canonicalization bugs would fail here.

### `sources/base-system/efivar/tests/test.esl.sha256.addition.unsorted.esl.goal`
- **Purpose:** Golden ESL after adding one SHA256 digest into an unsorted list.
- **Important symbols/config:** Signature order reflects unsorted insertion behavior.
- **Dependencies:** `efisecdb -a -h ... -s none`.
- **Integration role:** Verifies mutation without sorting.
- **Risks / study notes:** Ordering semantics are key; easy regression if defaults change.

### `sources/base-system/efivar/tests/test.esl.sha256.ascending.esl.goal`
- **Purpose:** Golden ESL for SHA256 list sorted ascending.
- **Important symbols/config:** Entry order corresponds to ascending data sort.
- **Dependencies:** `efisecdb -s data -s ascending`.
- **Integration role:** Confirms deterministic sorted output.
- **Risks / study notes:** Comparison catches both sorting and output-stability regressions.

### `sources/base-system/efivar/tests/test.esl.sha256.removal.descending.esl.goal`
- **Purpose:** Expected ESL after removing one SHA256 digest and sorting descending.
- **Important symbols/config:** Three-entry list with descending order.
- **Dependencies:** `efisecdb -r ... -s descending`.
- **Integration role:** Combines mutation + ordering checks.
- **Risks / study notes:** Compound operation makes root-cause debugging slower (remove vs sort).

### `sources/base-system/efivar/tests/test.esl.sha256.removal.esl.goal`
- **Purpose:** Additional golden for SHA256 removal result.
- **Important symbols/config:** Content aligns with three-entry post-removal list.
- **Dependencies:** Likely shared with broader removal scenarios.
- **Integration role:** Baseline removed-set reference.
- **Risks / study notes:** Appears redundant with descending fixture content; track intended usage.

### `sources/base-system/efivar/tests/test.esl.sha256.unsorted.esl.goal`
- **Purpose:** Baseline unsorted SHA256 ESL fixture.
- **Important symbols/config:** Four digest entries in insertion order.
- **Dependencies:** Source for add/remove/sort derivations.
- **Integration role:** Core seed for many ESL transformation tests.
- **Risks / study notes:** Any accidental reordering invalidates multiple dependent goals.

### `sources/base-system/efivar/tests/test.grubenv.var.0.new.goal.var`
- **Purpose:** Expected result for DMPSTORE->DMPSTORE GRUB_ENV round-trip (new-format env).
- **Important symbols/config:** Contains warning line variant.
- **Dependencies:** `test.grubenv.var` phase 0.
- **Integration role:** Checks symbolic `{grub}` GUID-name handling in one conversion path.
- **Risks / study notes:** Highly coupled to grub-editenv template text.

### `sources/base-system/efivar/tests/test.grubenv.var.0.old.goal.var`
- **Purpose:** Same phase as above for old-format env.
- **Important symbols/config:** No warning line.
- **Dependencies:** Selected conditionally by grep.
- **Integration role:** Legacy compatibility path.
- **Risks / study notes:** Duplicate behavior matrix increases maintenance surface.

### `sources/base-system/efivar/tests/test.grubenv.var.1.new.goal.var`
- **Purpose:** Expected DMPSTORE->libefivar output (new-format env).
- **Important symbols/config:** Includes efivar header + warning-bearing payload.
- **Dependencies:** `test.grubenv.var` phase 1.
- **Integration role:** Validates cross-format export correctness.
- **Risks / study notes:** Header offsets/checksum-like fields are opaque and fragile.

### `sources/base-system/efivar/tests/test.grubenv.var.1.old.goal.var`
- **Purpose:** Legacy counterpart for phase 1 conversion.
- **Important symbols/config:** Old GRUB text payload.
- **Dependencies:** Conditional goal selection.
- **Integration role:** Ensures old GRUB env remains parseable/exportable.
- **Risks / study notes:** Same as other old/new split fixtures.

### `sources/base-system/efivar/tests/test.grubenv.var.2.new.goal.var`
- **Purpose:** Expected libefivar->DMPSTORE output with mixed-case GUID-name input (new format).
- **Important symbols/config:** Confirms case-insensitive GUID parsing.
- **Dependencies:** `test.grubenv.var` phase 2.
- **Integration role:** Validates normalization of GUID text handling.
- **Risks / study notes:** Could miss edge cases beyond letter case (whitespace, braces).

### `sources/base-system/efivar/tests/test.grubenv.var.2.old.goal.var`
- **Purpose:** Legacy env variant for phase 2.
- **Important symbols/config:** Old text template.
- **Dependencies:** Conditional compare branch.
- **Integration role:** Back-compat in mixed-case GUID path.
- **Risks / study notes:** Repetition across fixtures can hide accidental divergence.

### `sources/base-system/efivar/tests/test.grubenv.var.3.new.goal.var`
- **Purpose:** Expected libefivar->libefivar round-trip for canonical lowercase GUID-name (new format).
- **Important symbols/config:** New header text variant.
- **Dependencies:** `test.grubenv.var` phase 3.
- **Integration role:** Final round-trip consistency check before `efivar -L` name listing check.
- **Risks / study notes:** Round-trip pass does not prove semantic correctness for unrelated vars.

### `sources/base-system/efivar/tests/test.grubenv.var.3.old.goal.var`
- **Purpose:** Legacy counterpart for phase 3 round-trip.
- **Important symbols/config:** Old GRUB env template.
- **Dependencies:** Conditional compare.
- **Integration role:** Legacy compatibility closure for grubenv matrix.
- **Risks / study notes:** Same maintenance overhead as other old/new duplicated fixtures.

### `sources/base-system/efivar/tests/test.parse.db.var`
- **Purpose:** Composite EFI variable blob used to test parsing of complex `db` content.
- **Important symbols/config:** Contains multiple x509 ESLs and SHA256 list entries in one variable payload.
- **Dependencies:** Dumped via `efisecdb --dump --annotate`.
- **Integration role:** High-coverage parser fixture for mixed list types and owners.
- **Risks / study notes:** Large opaque binary; difficult to edit safely without regeneration tooling.

### `sources/base-system/efivar/tests/test.parse.db.var.goal.txt`
- **Purpose:** Canonical annotated parse of `test.parse.db.var`.
- **Important symbols/config:** Enumerates `esl[0..6]`, owner GUIDs (`microsoft`, `asus`, `canonical`, `zero`, etc.), cert subjects, and SHA256 hashes.
- **Dependencies:** Direct comparison target in `test.parse.db`.
- **Integration role:** Guards parser correctness and textual rendering format.
- **Risks / study notes:** Very strict golden file; minor formatting changes require broad fixture updates.

### `sources/base-system/efivar/tests/test.sbchooser.db.vs.dbx.explain.goal.txt`
- **Purpose:** Expected explanatory output for db trust vs dbx revocation scenario.
- **Important symbols/config:** Messages distinguish “trusted because … in db” vs “revoked … in dbx”.
- **Dependencies:** `sbchooser --explain -d ... -x ...`.
- **Integration role:** Verifies reason strings and policy precedence.
- **Risks / study notes:** Text assertions are brittle to wording changes.

### `sources/base-system/efivar/tests/test.sbchooser.db.vs.dbx.goal.txt`
- **Purpose:** Expected selected binaries for db-vs-dbx test.
- **Important symbols/config:** Only trusted dual-signed shim entries remain.
- **Dependencies:** `sbchooser` non-explain output.
- **Integration role:** Functional filtering assertion (without rationale text).
- **Risks / study notes:** Duplicate lines indicate duplicate input samples; ordering stability matters.

### `sources/base-system/efivar/tests/test.sbchooser.first.sig.only.explain.goal.txt`
- **Purpose:** Expected explain output when `--first-sig-only` is active.
- **Important symbols/config:** Files that rely on later signatures become “not trusted”.
- **Dependencies:** `sbchooser --first-sig-only --explain`.
- **Integration role:** Confirms signature-selection mode semantics.
- **Risks / study notes:** Easy regression if parser starts evaluating all signatures despite flag.

### `sources/base-system/efivar/tests/test.sbchooser.first.sig.only.goal.txt`
- **Purpose:** Expected winners under first-signature-only policy.
- **Important symbols/config:** Only the msft2023-signed sample is selected.
- **Dependencies:** Same scenario without explain text.
- **Integration role:** Compact assertion of filtering behavior.
- **Risks / study notes:** Sensitive to signature ordering inside sample EFI files.

### `sources/base-system/efivar/tests/test.sbchooser.identical.secbits.explain.goal.txt`
- **Purpose:** Explain output for tie-like security-strength ordering case.
- **Important symbols/config:** Shows trusted entries and revoked entry with dbx reason.
- **Dependencies:** `sbchooser --explain` with mixed db/dbx and multiple candidate binaries.
- **Integration role:** Validates deterministic ordering and reason reporting under close-strength inputs.
- **Risks / study notes:** Any ranking heuristic change will break both explain and plain goals.

### `sources/base-system/efivar/tests/test.sbchooser.identical.secbits.goal.txt`
- **Purpose:** Expected sorted output when candidates have identical/similar security bits.
- **Important symbols/config:** Includes both trusted variants in specific order; revoked variant absent.
- **Dependencies:** `sbchooser` standard output.
- **Integration role:** Guards sort determinism across randomized input order.
- **Risks / study notes:** Coupled to internal tie-break rules.

### `sources/base-system/efivar/tests/test.sbchooser.padded.secdir.explain.goal.txt`
- **Purpose:** Explain output for binary with padded security directory.
- **Important symbols/config:** Confirms trust still resolves via Microsoft 2011 chain.
- **Dependencies:** `sbchooser --explain` and sample `shim-16.1-6.x64.onesig.efi`.
- **Integration role:** Regression test for PE security directory parsing robustness.
- **Risks / study notes:** Parser bugs here can cause false negatives on real-world signed binaries.

### `sources/base-system/efivar/tests/test.sbchooser.sha512.vs.db.explain.goal.txt`
- **Purpose:** Explain output comparing hash-based trust (SHA-512) vs cert-based trust (db cert).
- **Important symbols/config:** One file trusted by hash, another by cert chain.
- **Dependencies:** `sbchooser --explain -d db.msft2011 -d db.shim...sha512`.
- **Integration role:** Verifies multi-mechanism trust reasoning.
- **Risks / study notes:** Ensures hash and cert trust paths coexist correctly.

### `sources/base-system/efivar/tests/test.sbchooser.sha512.vs.db.goal.txt`
- **Purpose:** Expected ordering/output for the above mixed trust scenario.
- **Important symbols/config:** Contains both candidate file names (duplicated due to duplicated inputs).
- **Dependencies:** Standard `sbchooser` output.
- **Integration role:** Functional counterpart to explain fixture.
- **Risks / study notes:** Ordering can shift if comparator weights change.

### `sources/base-system/efivar/tests/test.sbchooser.sha512.vs.sha256.explain.goal.txt`
- **Purpose:** Explain output for SHA-512-trusted file versus SHA-256-trusted file.
- **Important symbols/config:** Emits concrete trusted hash values and db source.
- **Dependencies:** `sbchooser --explain` with two hash-db fixtures.
- **Integration role:** Documents/locks hash-algorithm preference behavior.
- **Risks / study notes:** If policy intentionally changes (e.g., equal weighting), this fixture must update.

### `sources/base-system/efivar/tests/test.sbchooser.sha512.vs.sha256.goal.txt`
- **Purpose:** Expected sorted list for SHA-512 vs SHA-256 trust comparison.
- **Important symbols/config:** SHA-512-backed shim appears before SHA-256-backed shim.
- **Dependencies:** Non-explain run of same scenario.
- **Integration role:** Core ranking assertion.
- **Risks / study notes:** Relies on deterministic sorting despite random input order upstream.

### `sources/base-system/efivar/tests/test.sbchooser.sha512.vs.sha256.vs.dbx.explain.goal.txt`
- **Purpose:** Explain output when one hash-trusted candidate is also revoked by dbx.
- **Important symbols/config:** Explicit “revoked by hash … in dbx” reason dominates for revoked sample.
- **Dependencies:** `sbchooser --explain` with both `-d` and `-x`.
- **Integration role:** Confirms revocation precedence over trust.
- **Risks / study notes:** Critical security behavior; regression here is high risk.

### `sources/base-system/efivar/tests/test.sbchooser.sha512.vs.sha256.vs.dbx.goal.txt`
- **Purpose:** Expected filtered output for trust-vs-revocation mixed hash scenario.
- **Important symbols/config:** Only non-revoked trusted file remains.
- **Dependencies:** Standard output from scenario above.
- **Integration role:** Functional security gate assertion.
- **Risks / study notes:** Small fixture but high signal for dbx enforcement.

### `sources/base-system/efivar/tests/test.sbchooser.sha512.vs.untrusted.explain.goal.txt`
- **Purpose:** Explain output for trusted SHA-512 candidate vs completely untrusted candidate.
- **Important symbols/config:** Includes “not trusted because no certs or hashes trust it”.
- **Dependencies:** `sbchooser --explain` with one hash db and no matching trust for other file.
- **Integration role:** Negative-path reasoning coverage.
- **Risks / study notes:** Useful for UX/error messaging stability.

### `sources/base-system/efivar/tests/test.sbchooser.sha512.vs.untrusted.goal.txt`
- **Purpose:** Expected plain output for trusted-vs-untrusted scenario.
- **Important symbols/config:** Only trusted shim listed.
- **Dependencies:** Non-explain run of same case.
- **Integration role:** Final functional assertion for exclusion of untrusted binaries.
- **Risks / study notes:** Minimal fixture but validates default-deny behavior.

