# Research: sources/base-system/systemd/src/test/test-in-addr-prefix-util.c

Source group: `group-008853-60d239f70aeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/test/test-fs-util.c`
- **Purpose:** Large integration-style test suite for `fs-util` and related fd/path helpers across many inode types and edge conditions.
- **Important symbols/config:** `TEST(...)` blocks for `touch_file`, `xopenat_full`, `open_mkdir_at`, `conservative_renameat`, `xopenat_lock_full`, `XAT_FDROOT`; intro sets `arg_test_dir = saved_argv[1]`.
- **Dependencies:** Heavy use of systemd utility layers (`fd-util`, `path-util`, `tmpfile-util`, `rm-rf`, `capability-util`, `pidref`, `virt`) plus kernel syscalls (`mknod`, `linkat`, `rename`, locking, namespaces-like behavior).
- **Integration role:** Validates contract behavior relied on by higher-level unit/image/install code: type checks, safe open semantics, atomic replace/link behaviors, mount/root fd handling.
- **Risks:** Environment-sensitive outcomes (root vs non-root, containers, missing caps, unsupported fs features) and timing assumptions (`usleep` in lock contention path) can cause flaky/skip-heavy runs.
- **Study notes:** Track return-value conventions (`0` unchanged vs `>0` changed in `conservative_renameat`) and flag interactions (`XO_*`, `O_*`) since many semantics are encoded there.

### `sources/base-system/systemd/src/test/test-fstab-util.c`
- **Purpose:** Verifies parsing/filtering of fstab option strings, including escaping, repeats, and yes/no precedence.
- **Important symbols/config:** `do_fstab_filter_options()` central helper; tests for `fstab_filter_options`, `fstab_find_pri`, `fstab_test_yes_no_option`, `fstab_node_to_udev_node`.
- **Dependencies:** `fstab-util`, `strv`, string helpers; mostly pure parsing logic.
- **Integration role:** Guards mount option handling correctness used by mount/unit generation.
- **Risks:** Parsing behavior around escapes/empty tokens is subtle; regressions likely if tokenizer rules change.
- **Study notes:** Distinguish “last value” vs “all values” modes in `fstab_filter_options`; ordering of repeated options is intentionally tested.

### `sources/base-system/systemd/src/test/test-glob-util.c`
- **Purpose:** Tests glob wrappers for first-match/exists/safe globbing and non-glob-prefix extraction.
- **Important symbols/config:** `glob_first`, `glob_exists`, `safe_glob`, `glob_non_glob_prefix`; explicit `ENOENT` expectations.
- **Dependencies:** `glob-util`, tmp file creation/removal via `mkostemp_safe`, `mkdtemp`, `rm_rf`.
- **Integration role:** Ensures robust wildcard handling for config/path discovery code.
- **Risks:** Uses `/tmp` and filesystem state; potential race/noise from external files matching patterns.
- **Study notes:** `safe_glob` semantics intentionally treat unmatched patterns as errors, not empty success.

### `sources/base-system/systemd/src/test/test-gpt.c`
- **Purpose:** Validates GPT partition type metadata/mappings and low-level GPT probing logic.
- **Important symbols/config:** `gpt_partition_type_from_string/uuid`, `partition_verity_*` mapping helpers, `gpt_probe`, custom `make_gpt()` writing synthetic headers/entries to `memfd`.
- **Dependencies:** `gpt.h`, architecture enum, endian conversions, memfd and raw `pwrite`.
- **Integration role:** Protects disk/image discovery correctness and architecture-specific partition typing.
- **Risks:** Probe assumptions tied to header layout and sector-size detection rules; ambiguous header case explicitly expects `ENOTUNIQ`.
- **Study notes:** Good file for understanding how systemd interprets “valid enough” GPT without full-disk context.

### `sources/base-system/systemd/src/test/test-gunicode.c`
- **Purpose:** Checks Unicode width classification via `unichar_iswide`.
- **Important symbols/config:** Iteration through UTF-8 strings using `utf8_encoded_to_unichar`; includes known FIXME about cat emoji width misclassification.
- **Dependencies:** `gunicode`, `utf8`.
- **Integration role:** Terminal/text formatting behavior validation.
- **Risks:** Unicode width conventions vary by locale/terminal standard; known intentional mismatch documented.
- **Study notes:** Treat this as behavioral pinning of current implementation, not universal Unicode truth.

### `sources/base-system/systemd/src/test/test-hash-funcs.c`
- **Purpose:** Verifies path-normalizing hash/equality behavior in set operations.
- **Important symbols/config:** `path_hash_ops` with `set_ensure_put` and `set_contains` over normalized/non-normalized path variants.
- **Dependencies:** `hash-funcs`, `set`.
- **Integration role:** Ensures canonical path identity logic works without pre-normalizing callers.
- **Risks:** Easy to break with path normalization changes (`.`/`..`/slashes/trailing slash rules).
- **Study notes:** Strong reference for accepted equivalence classes of path strings.

### `sources/base-system/systemd/src/test/test-hashmap-ordered.awk`
- **Purpose:** Code generator that transforms plain hashmap tests into ordered-hashmap variant.
- **Important symbols/config:** Rewrites tokens: `hashmap`→`ordered_hashmap`, `HASHMAP`→`ORDERED_HASHMAP`, `Hashmap`→`OrderedHashmap`; prepends `#define ORDERED`.
- **Dependencies:** AWK text transform in build pipeline.
- **Integration role:** Keeps parity between hashmap and ordered-hashmap tests with one source of truth.
- **Risks:** Token-level substitution can mis-handle unexpected identifiers/comments if source style changes.
- **Study notes:** Explains `#ifdef ORDERED` branches in `test-hashmap-plain.c`.

### `sources/base-system/systemd/src/test/test-hashmap-plain.c`
- **Purpose:** Comprehensive functional/perf-ish coverage of hashmap API (also reused for ordered variant via generation).
- **Important symbols/config:** Tests for put/get/update/remove/move/merge/reserve/iteration/dump sorting, custom hash ops, path-hash behavior, string-strv helper map; `ensure_extern_hashmap_tests` increments shared counter.
- **Dependencies:** `hashmap`, `strv`, time/log utilities, custom destructors/hash ops.
- **Integration role:** Core regression suite for a foundational container used broadly in systemd.
- **Risks:** Some tests depend on ordering only under `ORDERED`; large-entry tests vary under `slow_tests_enabled`; misuse of ownership semantics can hide leaks/UAF in API changes.
- **Study notes:** Key file for API return conventions (`1` inserted, `0` no-op, negative errno error).

### `sources/base-system/systemd/src/test/test-hashmap.c`
- **Purpose:** Tests hashmap features not shared with ordered variant, and orchestrates cross-compilation-unit test coverage checks.
- **Important symbols/config:** Defines `boring_hash_ops`, `custom_hash_ops`, `custom_counter`; tests `ordered_hashmap_next`, compare funcs, iterated cache, `hashmap_put_strdup`; intro/outro enforce `n_extern_tests_run == 2`.
- **Dependencies:** `hashmap`, shared externs from `test-hashmap-plain.c`.
- **Integration role:** Ensures both plain and generated ordered test objects are linked/executed.
- **Risks:** Global counter coupling can fail if build/test composition changes.
- **Study notes:** Read with generated ordered test unit to understand full hashmap test matrix.

### `sources/base-system/systemd/src/test/test-hexdecoct.c`
- **Purpose:** Exhaustive encoding/decoding tests for hex, base32hex, base64, octal/decimal helpers and dump routines.
- **Important symbols/config:** Character conversion primitives, `hexmem/unhexmem_full`, `base32hexmem/unbase32hexmem`, `base64mem/base64_append/unbase64mem_full`, line-break handling, base64url compatibility.
- **Dependencies:** `hexdecoct`, `random-util`, string/memory helpers.
- **Integration role:** Validates serialization primitives used in IDs, crypto-adjacent blobs, and textual transport.
- **Risks:** Edge-case-heavy; whitespace/padding/error-code semantics are strict and easy to regress.
- **Study notes:** Includes RFC 4648 vectors and randomized round-trips; useful as behavioral spec.

### `sources/base-system/systemd/src/test/test-hmac.c`
- **Purpose:** Validates `hmac_sha256` output against known-good vectors.
- **Important symbols/config:** `hmac_sha256_by_string`, `hexmem` for digest comparison; fixed expected SHA256 HMAC hex strings.
- **Dependencies:** `hmac`, `hexdecoct`.
- **Integration role:** Sanity check for cryptographic helper correctness.
- **Risks:** Vector-only coverage; no malformed-input or key-size boundary testing here.
- **Study notes:** Acts as regression pin for exact digest behavior.

### `sources/base-system/systemd/src/test/test-hostname-setup.c`
- **Purpose:** Tests hostname file parsing, wildcard substitution, default hostname paths, and PID/namespace-based hostname retrieval.
- **Important symbols/config:** `read_etc_hostname`, `hostname_substitute_wildcards`, `hostname_setup`, `pidref_gethostname_full`; uses UTS namespace via `unshare(CLONE_NEWUTS)`.
- **Dependencies:** hostname/file utilities, machine-id (`sd_id128_get_machine`), pidref/process helpers.
- **Integration role:** Ensures system hostname setup/query logic works across static files and per-namespace contexts.
- **Risks:** Privilege-dependent (`geteuid()==0` for namespace test), machine-id availability can skip wildcard tests.
- **Study notes:** Useful for understanding “don’t touch output arg on error” contract in parsing function.

### `sources/base-system/systemd/src/test/test-hostname-util.c`
- **Purpose:** Unit tests for hostname validation/cleanup and host-related string parsers/tag parsers.
- **Important symbols/config:** `hostname_is_valid` flags (`VALID_HOSTNAME_TRAILING_DOT`, `VALID_HOSTNAME_QUESTION_MARK`), `hostname_cleanup`, `split_user_at_host`, `machine_tag_*`.
- **Dependencies:** `hostname-util`, `strv`, string helpers.
- **Integration role:** Guards normalization/validation rules consumed by hostname setup and machine metadata features.
- **Risks:** Policy-level semantics (allowed chars, max lengths) are strict and can break compatibility if changed.
- **Study notes:** `machine_tags_from_string` dual modes (`graceful` vs fatal) are important for caller behavior.

### `sources/base-system/systemd/src/test/test-image-filter.c`
- **Purpose:** Tests parser for partition image filter expressions.
- **Important symbols/config:** `image_filter_parse`, `ImageFilter.pattern[PartitionDesignator]`; valid forms like `root=*`, multi-field `key=glob` separated by `:`.
- **Dependencies:** `dissect-image` definitions, test framework.
- **Integration role:** Validates selection/filtering syntax for image partition handling paths.
- **Risks:** Duplicate keys and unknown keys intentionally rejected; parser strictness may impact UX.
- **Study notes:** Good minimal spec for accepted grammar and error cases.

### `sources/base-system/systemd/src/test/test-image-policy.c`
- **Purpose:** Extensive tests for image policy parsing/formatting/equivalence, set operations, and deriving policy from dissected images.
- **Important symbols/config:** `image_policy_from_string/to_string`, `image_policy_intersect/union`, `image_policy_ignore_designators`, `partition_policy_flags_extend`, `partition_policy_determine_fstype`, `image_policy_new_from_dissected`.
- **Dependencies:** `image-policy`, `dissect-image`/`VeritySettings`, partition designator/flags enums.
- **Integration role:** Core contract tests for policy engine used by image verification/mount/boot-like workflows.
- **Risks:** Very high combinatorial complexity; small enum/flag changes can silently alter behavior.
- **Study notes:** Distinguish `equal` vs `equivalent` policy semantics; “graceful parse” swallows many token errors by design.

### `sources/base-system/systemd/src/test/test-import-util.c`
- **Purpose:** Tests URL utility helpers for path component extraction and suffix replacement.
- **Important symbols/config:** `import_url_last_component`, `import_url_change_suffix`; extensive valid/invalid URL/path-style cases.
- **Dependencies:** `import-util`.
- **Integration role:** Supports import/download naming logic.
- **Risks:** Mixed URL and generic `x:y` scheme handling may be surprising; path trimming of `/`, query, fragment is strict.
- **Study notes:** Error codes distinguish malformed input (`-EINVAL`) vs valid URL lacking component (`-EADDRNOTAVAIL`).

### `sources/base-system/systemd/src/test/test-in-addr-prefix-util.c`
- **Purpose:** Validates address-prefix string conversion and set reduction/parsing for address allow/deny style lists.
- **Important symbols/config:** `IN_ADDR_PREFIX_TO_STRING`, `config_parse_in_addr_prefixes`, `in_addr_prefixes_reduce`, `in_addr_prefixes_is_any`.
- **Dependencies:** `in-addr-prefix-util`, `set`.
- **Integration role:** Protects policy parsing and normalization used by network ACL-like config options.
- **Risks:** Large generated sets (IPv4+IPv6 loops) can mask performance regressions; relies on exact dedup/reduction logic.
- **Study notes:** Reduction progression (`specifics` → `link-local`/`multicast`/`any`) is explicitly asserted.

### `sources/base-system/systemd/src/test/test-in-addr-util.c`
- **Purpose:** Broad unit tests for IP address/prefix parsing, formatting, randomization, set relationships, and arithmetic on prefixes.
- **Important symbols/config:** `in_addr_prefix_from_string(_auto/_full)`, `in_addr_prefix_intersect`, `in_addr_prefix_next/nth/range`, `in_addr_prefixlen_to_netmask`, `in_addr_prefix_covers_full`.
- **Dependencies:** `in-addr-util`, `fnmatch`, network structs.
- **Integration role:** Foundational validation for networking config and address math across IPv4/IPv6.
- **Risks:** Boundary-heavy behavior (prefix lengths, overflow, family mismatch) can regress silently without this breadth.
- **Study notes:** `PREFIXLEN_REFUSE` branch behavior (`-ENOANO` when missing explicit prefix) is important caller contract.

### `sources/base-system/systemd/src/test/test-install-file.c`
- **Purpose:** Tests atomic install/link-style file deployment semantics and flags.
- **Important symbols/config:** `install_file` with `INSTALL_FSYNC`, `INSTALL_FSYNC_FULL`, `INSTALL_REPLACE`, `INSTALL_READ_ONLY`; inode sameness checks and non-regular replacement scenarios.
- **Dependencies:** `install-file`, file I/O/path helpers, `rm-rf`, umask helpers.
- **Integration role:** Validates safe file installation behavior used by tooling that writes managed files.
- **Risks:** Behavior differs by source target type/existing target; replacing directories/special files can be platform-sensitive.
- **Study notes:** Test asserts identity preservation (same inode after install) and mode toggling (writable vs read-only) as key guarantees.

