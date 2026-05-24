# Research: sources/base-system/systemd/test/fuzz/fuzz-json/leak-normalize-object

Source group: `group-008924-38ad44e3707f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-json/crash-5639441482252288`
- **Purpose**: Large JSON fuzz reproducer targeting deep/complex nesting behavior in `sd_json_parse_file()` and downstream variant operations in `src/fuzz/fuzz-json.c`.
- **Important symbols/configuration**: Exercised through `LLVMFuzzerTestOneInput`, then `sd_json_variant_dump`, `sd_json_variant_sort`, `sd_json_variant_normalize`, `sd_json_variant_by_index`, `sd_json_variant_merge_object`, `sd_json_variant_append_array`. Depth guard in parser is `DEPTH_MAX = 2048` (`-ELNRNG` on overflow).
- **Dependencies**: `sd-json` parser/variant implementation (`src/libsystemd/sd-json/sd-json.c`), fuzz harness infra (`data_to_file`, memstream, logging).
- **Integration role**: Seed corpus entry for the `fuzz-json` target (wired in `src/fuzz/meson.build`), likely retained as regression input after a historical crash.
- **Risks**: Extreme nesting stresses depth checks, allocation growth, recursive normalization/sort logic, and error-path cleanup; can expose stack/heap bugs or performance cliffs.
- **Study notes**: This file is effectively the same payload as `oss-fuzz-10908` plus one trailing newline byte (size 34224 vs 34223), so both should be treated as near-duplicate repro variants.

### `sources/base-system/systemd/test/fuzz/fuzz-json/github-15907`
- **Purpose**: Minimal malformed JSON numeric-token repro (`[7E73]`).
- **Important symbols/configuration**: Hits tokenizer/number parsing (`json_parse_number` path) via `sd_json_parse_file`; malformed exponent should fail parse before sort/normalize phase.
- **Dependencies**: `sd_json_parse_file()` and tokenizer state machine in `sd-json.c`.
- **Integration role**: Tiny deterministic regression corpus for a GitHub-reported parser bug class.
- **Risks**: Invalid-number handling bugs (mis-tokenization, incorrect error location, or leak on early failure).
- **Study notes**: Same content as `leak-normalize-fail`; naming suggests issue provenance differs, not payload.

### `sources/base-system/systemd/test/fuzz/fuzz-json/leak-normalize-fail`
- **Purpose**: Parse-failure regression input (`[7E73]`) focused on failure-path memory safety.
- **Important symbols/configuration**: Exercises negative return from `sd_json_parse_file`; harness exits early on parse error.
- **Dependencies**: Parser/tokenizer cleanup paths.
- **Integration role**: Leak-focused counterpart to issue-tagged malformed-number seeds.
- **Risks**: Resource leaks or inconsistent internal state on malformed numeric literals.
- **Study notes**: Because parse fails, later APIs (`sort`, `normalize`, object mutation helpers) are not reached in current harness flow.

### `sources/base-system/systemd/test/fuzz/fuzz-json/leak-normalize-object`
- **Purpose**: Valid JSON that includes an object with duplicate keys inside an array, intended to stress normalization semantics and cleanup.
- **Important symbols/configuration**: `sd_json_variant_is_normalized`, `sd_json_variant_normalize`; duplicates can cause normalization/sort failure (`-ENOTUNIQ`) by design.
- **Dependencies**: Object construction/order tracking (`sorted`/`normalized` flags), recursive normalize over arrays/objects.
- **Integration role**: Regression seed for normalize-related leak/cleanup issues after parse succeeds.
- **Risks**: Duplicate-key handling during deep-copy + recursive normalize can leak refs or leave partially transformed variants.
- **Study notes**: Input shape is small but strategic: top-level array ensures recursive normalize path, not just top-level object path.

### `sources/base-system/systemd/test/fuzz/fuzz-json/leak-sort`
- **Purpose**: Object-level duplicate-key sorter repro (`{"":2,"":6,"-":7}`).
- **Important symbols/configuration**: `sd_json_variant_sort` only accepts objects; duplicate keys can make post-sort object still “unsorted” and return `-ENOTUNIQ`.
- **Dependencies**: Pairwise object key sort (`qsort` over key/value pairs), sorted-flag validation in `sd_json_variant_new_object`.
- **Integration role**: Direct regression for sort error-path memory handling.
- **Risks**: Rebuild-on-sort + duplicate-key rejection path can expose leaks/dangling refs if replacement/cleanup is wrong.
- **Study notes**: Good probe for behavior differences between “not object” (`-EMEDIUMTYPE`) and “object but non-unique keys” (`-ENOTUNIQ`).

### `sources/base-system/systemd/test/fuzz/fuzz-json/oss-fuzz-10908`
- **Purpose**: OSS-Fuzz-sourced large nested JSON stress case, likely historical crash/regression material.
- **Important symbols/configuration**: Same high-pressure paths as `crash-5639441482252288` (parse, dump, sort, normalize, indexing, mutation helpers); parser depth constraint still central.
- **Dependencies**: `sd-json` parser + variant transformation and source-tracking APIs.
- **Integration role**: Upstream fuzz regression corpus seed preserving an OSS-Fuzz finding.
- **Risks**: Pathological structure can trigger depth-limit corner cases, high memory churn, and expensive normalization/sort traversals.
- **Study notes**: Byte-for-byte equal to the first 34223 bytes of `crash-5639441482252288`; that companion file adds a final newline variant for file-based parse behavior.

