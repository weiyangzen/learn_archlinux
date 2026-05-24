# Research: sources/base-system/libarchive/contrib/oss-fuzz/libarchive_write_disk_fuzzer.options

Source group: `group-003611-5dfd9fe2a1ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/contrib/oss-fuzz/corpus.zip`
- **Purpose:** Seed corpus bundle for the generic `libarchive_fuzzer`; appears to contain one sample per major format (`seed.cab`, `seed.gz`, `seed.iso`, `seed.jar`, `seed.lz4`, `seed.lzh`, `seed.lzo`, `seed.rar`, `seed.tar.gz`, `seed.xz`, `seed.zip`, `seed.zst`, etc.).
- **Important symbols/config:** ZIP central directory entries indicate small handpicked seeds, likely for fast initial coverage.
- **Dependencies:** Consumed by OSS-Fuzz/libFuzzer as initial corpus input.
- **Integration role:** Bootstraps mutation from valid-ish format headers across many parser/filter paths.
- **Risks:** If stale/minimal, can bias coverage toward shallow magic-byte parsing; malformed seeds could waste cycles.
- **Study notes:** Compare this corpus with generated format-specific corpora in `oss-fuzz-build.sh` to check overlap/gaps.

## `sources/base-system/libarchive/contrib/oss-fuzz/fuzz_helpers.h`
- **Purpose:** Shared fuzzer utilities: input buffering, structured byte consumer, and safe recursive directory cleanup.
- **Important symbols/config:** `kDefaultMaxInputSize`, `Buffer`, `reader_callback`, `DataConsumer`, `remove_directory_tree()`.
- **Dependencies:** `archive.h`, libc (`memcpy`, `remove`), POSIX `nftw`.
- **Integration role:** Common plumbing used by multiple fuzz targets to avoid repeated callback/parsing boilerplate.
- **Risks:** `reader_callback` hands remaining input in one chunk (not streaming-like); `DataConsumer::consume_i64()` bit-assembly may generate many negative timestamps/sizes; global static buffer in `consume_string` is reused.
- **Study notes:** Central file for behavior consistency across fuzzers; any bug here propagates suite-wide.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_7zip_fuzzer.cc`
- **Purpose:** Format-specific read fuzzer for 7z parsing/decompression and encrypted metadata paths.
- **Important symbols/config:** `kMaxInputSize=512KB`; enables `archive_read_support_format_7zip`, `archive_read_support_filter_all`, passphrase `"password"`.
- **Dependencies:** libarchive read APIs + `archive_entry_*` metadata calls.
- **Integration role:** Targets 7z handlers that generic fuzzer may under-exercise.
- **Risks:** No cap on entry count/read loop besides EOF; relies on libarchive defenses for decompression amplification.
- **Study notes:** Good target to pair with 7z dictionary and encrypted sample corpus.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_7zip_fuzzer.dict`
- **Purpose:** Mutation hints for 7z structures.
- **Important symbols/config:** 7z magic, property IDs, method IDs, encryption marker + `"password"`.
- **Dependencies:** libFuzzer dictionary ingestion.
- **Integration role:** Speeds generation of parseable 7z headers/blocks.
- **Risks:** Tokens are mostly short; may still miss multi-field structural constraints.
- **Study notes:** Validate method/property coverage against actual 7z parser switch tables.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_7zip_fuzzer.options`
- **Purpose:** Runtime limits for fuzz engines.
- **Important symbols/config:** `max_len=524288`, `timeout=60`, `rss_limit_mb=2048`.
- **Dependencies:** libFuzzer/honggfuzz/AFL option readers.
- **Integration role:** Aligns with fuzzer’s 512KB guard and expensive 7z paths.
- **Risks:** 60s timeout may hide slow-path issues until OSS-Fuzz infra triage.
- **Study notes:** Compare with other format options for consistency.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_ar_fuzzer.cc`
- **Purpose:** Fuzz BSD/GNU `ar` archive parsing.
- **Important symbols/config:** `archive_read_support_format_ar`, metadata extraction including UID/GID.
- **Dependencies:** libarchive read + entry APIs.
- **Integration role:** Isolates `ar` parser behavior from multi-format noise.
- **Risks:** Broad `filter_all` may introduce non-AR decompression branches.
- **Study notes:** Check whether symbol-table special members (`/`, `//`, `/SYM64/`) are reached via dict.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_ar_fuzzer.dict`
- **Purpose:** AR-specific token hints.
- **Important symbols/config:** `"!<arch>\x0a"`, header trailer ``"`\x0a"``, special entries and field text patterns.
- **Dependencies:** libFuzzer dictionary.
- **Integration role:** Helps mutator build syntactically plausible member headers.
- **Risks:** Fixed-width spacing tokens may still be insufficient for full-header alignment.
- **Study notes:** Add long-name table patterns if coverage is low.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_cab_fuzzer.cc`
- **Purpose:** Fuzz Microsoft CAB reader.
- **Important symbols/config:** `archive_read_support_format_cab`, 512KB limit.
- **Dependencies:** libarchive CAB parser + filter stack.
- **Integration role:** Exercises CAB folder/file stream parsing.
- **Risks:** No entry cap; deep or fragmented CABs may stress timeout.
- **Study notes:** Correlate with CAB dict version/compression fields.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_cab_fuzzer.dict`
- **Purpose:** CAB grammar hints.
- **Important symbols/config:** `MSCF` signature, version bytes, compression types, header flags.
- **Dependencies:** libFuzzer dictionary.
- **Integration role:** Improves chance of valid CAB headers.
- **Risks:** Lacks multi-cab/chained cabinet markers.
- **Study notes:** Consider adding folder/file count edge values.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_cpio_fuzzer.cc`
- **Purpose:** Fuzz CPIO variants (binary/odc/newc/crc).
- **Important symbols/config:** `archive_read_support_format_cpio`; exercises inode/nlink/rdev/hardlink metadata.
- **Dependencies:** libarchive CPIO parser.
- **Integration role:** Drives legacy/new CPIO decoding and metadata conversions.
- **Risks:** Unbounded header loop; potential large-member parse overhead.
- **Study notes:** Good for testing integer handling in numeric field parsing.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_cpio_fuzzer.dict`
- **Purpose:** CPIO magic and common field token hints.
- **Important symbols/config:** binary magics, `"070701"/"070702"/"070707"`, `"TRAILER!!!"`.
- **Dependencies:** libFuzzer dictionary.
- **Integration role:** Guides mutator into each CPIO dialect.
- **Risks:** Sparse numeric patterns may miss boundary octal/hex edge cases.
- **Study notes:** Add max-width field values for overflow checks.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_encryption_fuzzer.cc`
- **Purpose:** Cross-format encryption/passphrase handling fuzzer (zip/7z/rar/rar5).
- **Important symbols/config:** `test_passphrases[]` callback, static `passphrase_idx`, `entry_count<100`.
- **Dependencies:** libarchive encrypted-entry APIs and passphrase callback registration.
- **Integration role:** Central target for auth/decryption state-machine behavior.
- **Risks:** Global `passphrase_idx` is non-thread-safe; callback sequence is deterministic; wrong-pass loops may still be expensive.
- **Study notes:** Inspect for coverage on “encrypted metadata only” and “has encrypted entries” reporting paths.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_encryption_fuzzer.options`
- **Purpose:** Engine limits for encryption target.
- **Important symbols/config:** `max_len=512KB`, `timeout=60`, `rss=2048MB`.
- **Dependencies:** Fuzz engine config parser.
- **Integration role:** Allows heavier encrypted parsing than default 30s targets.
- **Risks:** Long timeout can mask near-hangs.
- **Study notes:** Check if timeout is justified by profiling.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_entry_fuzzer.cc`
- **Purpose:** API-level fuzzer for `archive_entry_*` object logic (ACL/text/clone/clear).
- **Important symbols/config:** `DataConsumer`; ACL add/serialize/parse cycles; wide-char ACL conversion.
- **Dependencies:** libarchive entry/ACL APIs, `free()` ownership for returned ACL text.
- **Integration role:** Hits in-memory entry manipulation code not requiring archive parsing.
- **Risks:** Uses random ACL flags/tags without semantic validation; relies on API returning heap-allocated text buffers.
- **Study notes:** Strong target for uncovered utility logic and memory ownership bugs.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_filter_fuzzer.cc`
- **Purpose:** Fuzz decompression filters using raw format.
- **Important symbols/config:** `kMaxInputSize=256KB`; `archive_read_support_format_raw`; decompressed output cap `10MB`.
- **Dependencies:** All libarchive compression backends.
- **Integration role:** Isolates filter-layer bugs from container format parsing.
- **Risks:** `archive_read_next_header` gate may skip some malformed streams; 10MB cap may bypass deeper bomb-like behaviors.
- **Study notes:** Good for codec-specific OOB/DoS defects.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_filter_fuzzer.dict`
- **Purpose:** Magic-byte tokens for compressed stream families.
- **Important symbols/config:** gzip, bzip2, xz, lzma, zstd, lz4, `.Z`, lzip, lrzip signatures.
- **Dependencies:** libFuzzer dictionary.
- **Integration role:** Quickly routes mutations to active filter decoders.
- **Risks:** Header-only tokens can overfit early parser stages.
- **Study notes:** Add valid frame flags/checksum markers per codec if needed.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_filter_fuzzer.options`
- **Purpose:** Limits for filter fuzzing.
- **Important symbols/config:** `max_len=262144`, `timeout=30`, `rss=2048MB`.
- **Dependencies:** Fuzz engine configs.
- **Integration role:** Matches 256KB in-code input limit.
- **Risks:** 30s may still be tight for pathological compressed streams.
- **Study notes:** Tune with crash/timeout corpus trends.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_fuzzer.cc`
- **Purpose:** Baseline generic libarchive read fuzzer (all formats + all filters).
- **Important symbols/config:** no explicit input cap in target; `getpagesize()` data buffer; handles `ARCHIVE_RETRY`.
- **Dependencies:** core read APIs.
- **Integration role:** Broad umbrella target for parser regressions.
- **Risks:** Missing open-return checks; no hard max_len in code (relies on options); may spend cycles on unsupported random data.
- **Study notes:** Compare crashes here vs specialized fuzzers for minimization.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_fuzzer.dict`
- **Purpose:** Multi-format dictionary for generic target.
- **Important symbols/config:** magics for TAR/ZIP/7z/RAR/XAR/CPIO/CAB/LHA/AR/ISO + common paths/passphrase.
- **Dependencies:** libFuzzer dict.
- **Integration role:** Improves early format recognition in all-format fuzzer.
- **Risks:** Very broad token set can diffuse mutation focus.
- **Study notes:** Could split by format for A/B performance comparison.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_fuzzer.options`
- **Purpose:** Generic target runtime controls.
- **Important symbols/config:** `max_len=512KB`, `timeout=30`.
- **Dependencies:** fuzz engine options.
- **Integration role:** Prevents unbounded input sizes for broad parser target.
- **Risks:** No explicit RSS limit here unlike many specialized targets.
- **Study notes:** Consider aligning memory limit with others.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_iso9660_fuzzer.cc`
- **Purpose:** ISO9660/Joliet/RockRidge parser fuzzer.
- **Important symbols/config:** `kMaxInputSize=1MB`; options `"iso9660:joliet,iso9660:rockridge"`.
- **Dependencies:** ISO reader + filters.
- **Integration role:** Targets path encoding and extension-specific metadata logic.
- **Risks:** Large input budget increases timeout/memory pressure.
- **Study notes:** Watch symlink/hardlink handling in extension records.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_iso9660_fuzzer.dict`
- **Purpose:** ISO descriptor and extension token hints.
- **Important symbols/config:** `"CD001"`, Joliet escapes, Rock Ridge signatures.
- **Dependencies:** libFuzzer dict.
- **Integration role:** Helps create parseable descriptors/system-use entries.
- **Risks:** Missing sector alignment/context.
- **Study notes:** Add primary/terminator descriptor layout tokens if needed.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_iso9660_fuzzer.options`
- **Purpose:** ISO target limits.
- **Important symbols/config:** `max_len=1048576`, `timeout=60`, `rss=2048MB`.
- **Dependencies:** options parser.
- **Integration role:** Supports larger disk-image-style inputs.
- **Risks:** Longer timeout may allow expensive malformed directory trees.
- **Study notes:** Verify this target’s timeout rate in CI.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_lha_fuzzer.cc`
- **Purpose:** LHA/LZH format read fuzzer.
- **Important symbols/config:** `archive_read_support_format_lha`, metadata including wide pathname.
- **Dependencies:** lha parser + filters.
- **Integration role:** Covers less common but historically fragile legacy format.
- **Risks:** Wide-char path conversions can expose encoding edge bugs.
- **Study notes:** Pair with dictionary’s method strings to reach decompressor branches.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_lha_fuzzer.dict`
- **Purpose:** LHA header/method token hints.
- **Important symbols/config:** method IDs (`-lh5-`, etc.), OS type bytes, header levels.
- **Dependencies:** libFuzzer dict.
- **Integration role:** Boosts valid LHA header synthesis.
- **Risks:** Limited tokens for extended header chains.
- **Study notes:** Add checksum/size field patterns for deeper coverage.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_linkify_fuzzer.cc`
- **Purpose:** Directly fuzz `archive_entry_linkify` and linkresolver ownership transitions.
- **Important symbols/config:** strategy switch across TAR/CPIO formats; `entries[32]`; drain loop to flush resolver cache.
- **Dependencies:** entry/linkresolver APIs; `DataConsumer`.
- **Integration role:** Targets explicitly noted low/zero-coverage complex function.
- **Risks:** Ownership is subtle; code tracks `entry` nulling/swaps but correctness depends on API contract stability.
- **Study notes:** High-value target for UAF/double-free regressions in link resolution.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_match_fuzzer.cc`
- **Purpose:** Fuzz archive matching subsystem (pattern/time/owner filters).
- **Important symbols/config:** random `match_type` 0..5; includes/excludes by pattern/mtime/uid/gid; evaluates `archive_match_*_excluded`.
- **Dependencies:** `archive_match_new/free`, `archive_entry`.
- **Integration role:** Exercises selection logic used by archive listing/extraction filters.
- **Risks:** Uses one static test entry, so path diversity limited after rule creation.
- **Study notes:** Could add multiple synthetic entries to stress rule interactions.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_mtree_fuzzer.cc`
- **Purpose:** Fuzz mtree manifest parser.
- **Important symbols/config:** `archive_read_set_options(a, "mtree:checkfs")`; metadata accesses include flags text.
- **Dependencies:** mtree parser + filesystem-check behavior.
- **Integration role:** Covers keyword parsing and attribute handling in mtree reader.
- **Risks:** `checkfs` may depend on environment filesystem state; can introduce nondeterminism/perf variance.
- **Study notes:** Verify deterministic behavior in OSS-Fuzz sandbox.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_mtree_fuzzer.dict`
- **Purpose:** MTREE keyword/attribute dictionary.
- **Important symbols/config:** `/set`, `/unset`, type and many digest/flag attributes.
- **Dependencies:** libFuzzer dict.
- **Integration role:** Enables realistic mtree line construction.
- **Risks:** Digest tokens without valid lengths may still fail early.
- **Study notes:** Add newline/continuation patterns to improve parser depth.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_rar5_fuzzer.cc`
- **Purpose:** RAR5-specific parser/decompressor fuzzer.
- **Important symbols/config:** `archive_read_support_format_rar5`; passphrase `"password"`.
- **Dependencies:** rar5 read path + filters.
- **Integration role:** Isolates RAR5 code from RAR4/generic target.
- **Risks:** Minimal encryption permutations beyond single passphrase.
- **Study notes:** Monitor encrypted-header and service-block coverage.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_rar5_fuzzer.dict`
- **Purpose:** RAR5 structure token hints.
- **Important symbols/config:** RAR5 signature, header types/flags/methods, encryption marker, end-of-archive marker.
- **Dependencies:** libFuzzer dictionary.
- **Integration role:** Helps cross minimal parse barrier for RAR5 blocks.
- **Risks:** Byte-level tokens may not encode variable-length integer structure well.
- **Study notes:** Consider adding vints and block-size edge values.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_rar_fuzzer.cc`
- **Purpose:** RAR v4 read fuzzer.
- **Important symbols/config:** `archive_read_support_format_rar`; passphrase `"password"`.
- **Dependencies:** RAR4 parser + filters.
- **Integration role:** Keeps legacy RAR path separately fuzzed from RAR5.
- **Risks:** No dictionary file shown for this target in group (likely relies on generic corpus/dict elsewhere).
- **Study notes:** Confirm whether dedicated `.dict` is intentionally absent.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_read_disk_fuzzer.cc`
- **Purpose:** Fuzz `archive_read_disk_*` filesystem metadata/traversal interfaces.
- **Important symbols/config:** symlink mode flags (logical/physical/hybrid), behavior flags (`RESTORE_ATIME`, `HONOR_NODUMP`, `NO_TRAVERSE_MOUNTS`), fixed path `/tmp`.
- **Dependencies:** host filesystem, uid/gid name lookup.
- **Integration role:** Exercises disk-reading code paths separate from archive parsing.
- **Risks:** Environment-dependent results (`/tmp` metadata, UID 1000 presence); limited path diversity reduces traversal coverage.
- **Study notes:** Useful for security-sensitive symlink traversal semantics despite low input size.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_roundtrip_fuzzer.cc`
- **Purpose:** Stateful write-then-read consistency fuzzer.
- **Important symbols/config:** chooses one of 5 output formats; writes up to 5 entries; reads back via `archive_read_support_format_all`.
- **Dependencies:** both write and read stacks, `archive_write_open_memory`.
- **Integration role:** Catches cross-component invariants and serialization/deserialization mismatches.
- **Risks:** fixed in-memory buffer `len*4` may truncate very expansion-heavy formats; no explicit verification beyond successful reads.
- **Study notes:** High-value for differential-like bugs even without assertions.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_roundtrip_fuzzer.options`
- **Purpose:** Roundtrip target limits.
- **Important symbols/config:** `max_len=65536`, `timeout=30`.
- **Dependencies:** libFuzzer options.
- **Integration role:** Matches in-code 64KB guard.
- **Risks:** no RSS cap specified.
- **Study notes:** Monitor memory growth under compressed filters.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_seek_fuzzer.cc`
- **Purpose:** Fuzz seek-capable reading paths with custom read/seek/skip callbacks.
- **Important symbols/config:** `SeekableBuffer`; callbacks `seek_read_callback`, `seek_callback`, `skip_callback`; entry cap `50`.
- **Dependencies:** formats benefiting from seek (`zip_seekable`, `7zip`, `rar`, `rar5`, `iso9660`).
- **Integration role:** Targets random-access logic and callback contract handling.
- **Risks:** `skip_callback` does not guard negative `request`; cast to `size_t` after negative can be unsafe if API ever passes negative values.
- **Study notes:** Inspect libarchive skip-callback contract; this is the most obvious local correctness risk.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_seek_fuzzer.options`
- **Purpose:** Seek fuzzer limits.
- **Important symbols/config:** `max_len=262144`, `timeout=30`.
- **Dependencies:** libFuzzer.
- **Integration role:** Reasonable cap for callback-heavy random access.
- **Risks:** No RSS limit.
- **Study notes:** Could align with other high-cost targets if OOMs appear.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_string_fuzzer.cc`
- **Purpose:** Fuzz string/encoding conversion APIs on `archive_entry`.
- **Important symbols/config:** `test_type % 10` selects API families; allocates NUL-terminated `safe_str`; includes wide-char conversion path via `mbstowcs`.
- **Dependencies:** entry string APIs, locale-dependent multibyte conversion.
- **Integration role:** Targets frequent vulnerability class (encoding/conversion/normalization).
- **Risks:** `mbstowcs` return value unchecked; may produce partially initialized `wstr` semantics; locale variance.
- **Study notes:** Strong target for UTF-8/wchar regression detection.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_tar_fuzzer.cc`
- **Purpose:** TAR-family parser fuzzer including GNU/PAX features.
- **Important symbols/config:** enables `format_tar` + `format_gnutar`; options `read_concatenated_archives,mac-ext`; exercises sparse/xattr iterators.
- **Dependencies:** tar parser + entry metadata/xattr APIs.
- **Integration role:** Deep TAR coverage beyond generic fuzzer, especially sparse/xattr.
- **Risks:** duplicate format enables are harmless but redundant; no entry/data loop cap.
- **Study notes:** Good for hardening metadata-heavy TAR extensions.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_tar_fuzzer.dict`
- **Purpose:** TAR/PAX/GNU sparse token hints.
- **Important symbols/config:** ustar/gnutar magics, typeflags, pax keys, sparse headers.
- **Dependencies:** libFuzzer dict.
- **Integration role:** Enables crafting structured tar headers and pax records.
- **Risks:** Mostly field fragments; checksum correctness still hard.
- **Study notes:** Add octal checksum edge strings for deeper acceptance.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_warc_fuzzer.cc`
- **Purpose:** WARC parser fuzzer.
- **Important symbols/config:** `archive_read_support_format_warc`; standard metadata reads.
- **Dependencies:** warc reader + filters.
- **Integration role:** Covers web-archive format parser that generic fuzzing may under-hit.
- **Risks:** No WARC-specific options; may miss nuanced HTTP payload parsing paths.
- **Study notes:** Pair with rich header dictionary to trigger record variants.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_warc_fuzzer.dict`
- **Purpose:** WARC header/value dictionary.
- **Important symbols/config:** version strings, record types, standard WARC header keys, common content-types.
- **Dependencies:** libFuzzer dict.
- **Integration role:** Helps produce parseable WARC records.
- **Risks:** Lacks CRLF/layout tokens; parser may fail before semantic header handling.
- **Study notes:** Could add `\r\n` and block delimiter patterns.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_write_disk_fuzzer.cc`
- **Purpose:** Security-focused extraction-to-filesystem fuzzer (path traversal/symlink/hardlink protections).
- **Important symbols/config:** global temp-tree paths, `LLVMFuzzerInitialize`, `reset_temp_tree`, controlled path/link target generators, secure flags (`SECURE_SYMLINKS`, `SECURE_NODOTDOT`, `SECURE_NOABSOLUTEPATHS`), sentinel integrity check with `abort()`.
- **Dependencies:** filesystem syscalls, `archive_write_disk_*`, `remove_directory_tree`.
- **Integration role:** Explicitly validates extraction sandboxing invariants during fuzzing.
- **Risks:** heavy filesystem churn per input; global mutable state not thread-safe; assumes `/tmp` and permissions.
- **Study notes:** Highest security value target in this group; sentinel model is good for escape detection.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_write_disk_fuzzer.options`
- **Purpose:** write-disk target limits.
- **Important symbols/config:** `max_len=65536`, `timeout=30`.
- **Dependencies:** libFuzzer config.
- **Integration role:** Caps expensive FS operations.
- **Risks:** No explicit RSS limit.
- **Study notes:** Timeout tuning may be needed due per-iteration directory teardown/recreate.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_write_fuzzer.cc`
- **Purpose:** Fuzz archive writer APIs across formats/filters.
- **Important symbols/config:** global `g_output` vector + `write_callback`; format choice among tar/cpio/zip/7zip/xar/pax; filter choice includes gzip/bzip2/xz/zstd/none; up to 10 entries.
- **Dependencies:** write APIs + entry APIs + callback-based output sink.
- **Integration role:** Complements read fuzzers by stressing serialization logic.
- **Risks:** global `g_output` pointer is non-thread-safe; output is not read back here (limited semantic validation).
- **Study notes:** Pair with roundtrip fuzzer for end-to-end validation.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_xar_fuzzer.cc`
- **Purpose:** XAR-specific parser fuzzer.
- **Important symbols/config:** `archive_read_support_format_xar`; metadata includes filetype/uid/gid.
- **Dependencies:** XAR parser + filters.
- **Integration role:** Isolates XAR XML+table parsing from generic target.
- **Risks:** no entry cap; parser may reject many mutations early without structural XML.
- **Study notes:** Dictionary quality is crucial for this target.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_xar_fuzzer.dict`
- **Purpose:** XAR magic/XML/checksum token hints.
- **Important symbols/config:** `"xar!"`, XML element names, encoding/checksum/compression strings.
- **Dependencies:** libFuzzer dict.
- **Integration role:** Assists mutator in building plausible XAR TOC snippets.
- **Risks:** no explicit XML syntax glue, so tokens may remain disjoint.
- **Study notes:** Add attribute/value delimiters for deeper parse depth.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_xar_fuzzer.options`
- **Purpose:** XAR fuzzer runtime settings.
- **Important symbols/config:** `max_len=512KB`, `timeout=60`, `rss=2048MB`.
- **Dependencies:** fuzz-engine options.
- **Integration role:** Budget for expensive XAR parsing/decompression.
- **Risks:** Long timeout can reduce exec/s if too many heavy inputs.
- **Study notes:** Validate with coverage-per-second metrics.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_zip_fuzzer.cc`
- **Purpose:** ZIP-specific parser fuzzer including encryption behavior.
- **Important symbols/config:** multiple passphrases (`"password"`, `"test"`, `""`), option `"zip:ignorecrc32"`, encryption status accessors.
- **Dependencies:** zip reader + filter stack.
- **Integration role:** Focuses on ZIP variations and encrypted entries.
- **Risks:** Ignoring CRC32 may bypass checksum failure paths; no explicit entry cap.
- **Study notes:** Good place to detect zip crypto/parser state issues.

## `sources/base-system/libarchive/contrib/oss-fuzz/libarchive_zip_fuzzer.dict`
- **Purpose:** ZIP header/token dictionary.
- **Important symbols/config:** local/central/end signatures, versions, methods, flags, extra field IDs, encryption IDs.
- **Dependencies:** libFuzzer dict.
- **Integration role:** Helps generate structurally meaningful ZIP records.
- **Risks:** Missing ZIP64 size/offset edge value tokens.
- **Study notes:** Add ZIP64 locator/EOCD structures if coverage lacking.

## `sources/base-system/libarchive/contrib/oss-fuzz/oss-fuzz-build.sh`
- **Purpose:** OSS-Fuzz build script compiling libarchive + 25 fuzz targets, copying dict/options, generating seed corpora from test fixtures.
- **Important symbols/config:** static link list (`libarchive.a` + bz2/lzo/xml2/lzma/z/crypto/lz4/icu), `FUZZERS` array, `create_corpus()` using `uudecode`, per-format corpus generation, copies `corpus.zip` to generic seed.
- **Dependencies:** autotools build, `$SRC/$OUT` OSS-Fuzz env, `zip`, `uudecode`, libarchive test `.uu` files.
- **Integration role:** Single orchestration point for reproducible OSS-Fuzz target builds and initial corpora.
- **Risks:** hardcoded libs may fail if dependency set changes; glob loops without `nullglob` rely on `-f` checks; static/dynamic link split may be brittle across images.
- **Study notes:** Script quality is good for scale; biggest maintenance point is keeping `FUZZERS`/deps aligned with source files and CI image packages.

