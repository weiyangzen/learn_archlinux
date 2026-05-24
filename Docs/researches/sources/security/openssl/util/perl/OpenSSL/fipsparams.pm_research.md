# Research: sources/security/openssl/util/perl/OpenSSL/fipsparams.pm

Source group: `group-027229-d788ef53828b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/util/perl/OpenSSL/Glob.pm`
- **Purpose:** Tiny portability wrapper exporting `glob`; uses `File::Glob::bsd_glob` on non-VMS and `CORE::glob` on VMS.
- **Important symbols/config:** Exported `glob`; OS check via `$^O ne "VMS"`.
- **Dependencies:** `File::Glob`, `Exporter`.
- **Integration role:** Normalizes glob behavior for OpenSSL perl utilities across platforms.
- **Risks/study notes:** Very small surface; behavior differences are intentionally OS-specific, so tests on VMS/non-VMS matching patterns are the main check.

## `sources/security/openssl/util/perl/OpenSSL/OID.pm`
- **Purpose:** Parse ASN.1 OID textual forms, register symbolic names, and DER-encode OIDs.
- **Important symbols/config:** `parse_oid`, `encode_oid`, `encode_oid_nums`, `register_oid`, `%name2oid`, regexes for bracketed and dotted forms, internal `_pairmap`.
- **Dependencies:** `Carp`, `Exporter`; pure-perl helpers instead of newer `List::Util` pairwise APIs.
- **Integration role:** Shared OID parsing/encoding utility for OpenSSL build/tooling scripts that need stable OID handling.
- **Risks/study notes:** Global `%name2oid` is mutable process state; parser only supports limited relative-name usage; `encode_oid_nums` enforces second arc `<=39` always (strictness to review vs broader OID rules).

## `sources/security/openssl/util/perl/OpenSSL/Ordinals.pm`
- **Purpose:** Load, mutate, validate, and rewrite OpenSSL `.num` ordinal files (symbol export maps).
- **Important symbols/config:** `OpenSSL::Ordinals` object state (`contents`, `name2num`, `maxnum`, stats), `add`, `add_alias`, `validate`, `write`, filters/comparators (`f_name`, `f_number`, `by_number`, etc.), nested `OpenSSL::Ordinals::Item`.
- **Dependencies:** `Carp`, `Scalar::Util`, `OpenSSL::Util::cmp_versions`.
- **Integration role:** Core plumbing for maintaining ABI-stable ordinal assignments and conditional symbol metadata across releases/platforms.
- **Risks/study notes:** Consistency rules in `_putback` are strict and failure-prone if upstream generators diverge; alias/platform inversion logic is subtle; relies on process correctness around `?`/`?+` numbering lifecycle.

## `sources/security/openssl/util/perl/OpenSSL/ParseC.pm`
- **Purpose:** Lightweight C/preprocessor parser tailored to OpenSSL headers, emitting structured declarations/macros with active preprocessor conditions.
- **Important symbols/config:** `parse`, handler pipelines (`@opensslcpphandlers`, `@cpphandlers`, `@opensslchandlers`, `@chandlers`), global `@preprocessor_conds`, `_run_handlers`.
- **Dependencies:** `Exporter`; no external parser generator, regex/stack-based tokenizer.
- **Integration role:** Feeds higher-level generators (ordinals/metadata/autogen flows) by normalizing OpenSSL macro-heavy C APIs into machine-readable records.
- **Risks/study notes:** Regex-driven parser is intentionally partial; complex `#if` expressions can degrade to warnings; global parser state and injected-line rewriting make edge-case debugging nontrivial.

## `sources/security/openssl/util/perl/OpenSSL/Template.pm`
- **Purpose:** OpenSSL-specific extension of `Text::Template` with default delimiters and output gating helpers.
- **Important symbols/config:** `new` sets `DELIMITERS => ['{-','-}']`; `fill_in` injects helpers (`quotify1`, `quotify_l`, `output_on`, `output_off`); `append_text_to_output` respects `_output_off`.
- **Dependencies:** `Text::Template`, `File::Basename`, `File::Spec::Functions`.
- **Integration role:** Used by code/config generation templates where conditional suppression of emitted text is needed.
- **Risks/study notes:** Output gating is counter-based; mismatched `output_off`/`output_on` calls can hide blocks unexpectedly.

## `sources/security/openssl/util/perl/OpenSSL/Test.pm`
- **Purpose:** OpenSSL test harness layer over `Test::More`, with build-tree path resolution and command execution helpers.
- **Important symbols/config:** `setup`, `indir`, command constructors (`cmd`, `app`, `test`, `perlapp`, `perltest`, `fuzz`), `run`, `pipe`, `with` hook system, path helpers (`srctop_*`, `bldtop_*`, `data_*`, `result_*`), FIPS-aware assertions.
- **Dependencies:** `Test::More`, filesystem/path modules, `Cwd`, `OpenSSL::Util`.
- **Integration role:** Standard framework for OpenSSL perl test recipes; centralizes environment, command wrapping, redirection, and result directory handling.
- **Risks/study notes:** Heavy dependence on env vars (`TOP`/`SRCTOP`/`BLDTOP`); dynamic cwd/env rewrites can cause subtle path bugs; `run` shell invocation and quoting rely on platform-specific fixups.

## `sources/security/openssl/util/perl/OpenSSL/Util.pm`
- **Purpose:** Shared low-level helpers for version comparison, quoting, command argument normalization, and data dumping.
- **Important symbols/config:** `cmp_versions`, `quotify1`, `quotify_l`, `fixup_cmd_elements`, `fixup_cmd`, `dump_data`.
- **Dependencies:** `Carp`, `Exporter`; OS-sensitive behavior via `$^O`.
- **Integration role:** Utility backbone for other OpenSSL perl modules (`Test`, `Ordinals`, template/generator scripts).
- **Risks/study notes:** Command quoting behavior is platform-branchy and security-sensitive; VMS-specific command rewriting (`MCR`) should be regression-tested separately.

## `sources/security/openssl/util/perl/OpenSSL/config.pm`
- **Purpose:** Platform/compiler detection engine used to map host/toolchain state to OpenSSL `Configure` targets and related flags.
- **Important symbols/config:** `guess_system`, `determine_compiler_settings`, `map_guess`, `get_platform`; large pattern tables (`$guess_patterns`, `$map_patterns`); env inputs (`CC`, `CROSS_COMPILE`, `KERNEL_BITS`, `CONFIG_OPTIONS`).
- **Dependencies:** `Getopt::Std`, `IPC::Cmd`, `POSIX`, `Config`, `File::*`, `Carp`.
- **Integration role:** Encapsulates autodetection logic that drives configure-time target selection across many OS/arch/compiler combinations.
- **Risks/study notes:** High maintenance mapping matrix; many shell probes and legacy heuristics; platform drift/new architectures can silently misclassify without targeted CI coverage.

## `sources/security/openssl/util/perl/OpenSSL/copyright.pm`
- **Purpose:** Determine copyright year(s), preferring git history.
- **Important symbols/config:** `year_of($file)`, `latest(@files)`, env override `OSSL_COPYRIGHT_YEAR`.
- **Dependencies:** Perl core + `git` executable availability.
- **Integration role:** Used by tooling that stamps or validates copyright headers.
- **Risks/study notes:** Falls back to local current year when git metadata unavailable; can mask historical year issues in shallow/non-git source distributions.

## `sources/security/openssl/util/perl/OpenSSL/fallback.pm`
- **Purpose:** Compile-time `@INC` appender (fallback search paths), opposite precedence from `lib`.
- **Important symbols/config:** `import` accepts directories or `MODULES.txt`; VMS path compatibility handling for `.` vs `_`.
- **Dependencies:** `Carp`.
- **Integration role:** Lets OpenSSL perl tools load optional bundled modules only when default perl paths lack suitable versions.
- **Risks/study notes:** Only Unix-style path syntax accepted; `MODULES.txt` contents are trusted as directories and validated strictly.

## `sources/security/openssl/util/perl/OpenSSL/fipsparams.pm`
- **Purpose:** Code generator that emits C header/source fragments for FIPS provider parameter storage, fetch, and query APIs.
- **Important symbols/config:** `produce_fips_params(@params)`; generates `enum fips_config_id`, `FIPS_PARAMS` struct, init/fetch/return helpers, and `ossl_fips_config`.
- **Dependencies:** `Exporter`; string generation via captured `STDOUT`.
- **Integration role:** Centralizes boilerplate generation for FIPS config parameter wiring from core to provider internals.
- **Risks/study notes:** Input tuple schema is positional (`[field,name,type,default,use]`); malformed entries can generate invalid C silently.

## `sources/security/openssl/util/perl/OpenSSL/paramnames.pm`
- **Purpose:** Canonical parameter-name registry plus generators for public macros and fast parameter decoders.
- **Important symbols/config:** Huge `%params` map with alias indirection (`*OTHER_MACRO`), `generate_public_macros`, `produce_param_decoder`, trie generation (`generate_trie`, `generate_decoder_from_trie`), conditional emission (`ifdef` logic).
- **Dependencies:** `Exporter`; no external parser.
- **Integration role:** Drives consistent param-name constants and generated decode structures used by provider/libcrypto parameter handling.
- **Risks/study notes:** Very large hand-maintained map (duplication/alias mistakes are easy); generated decoder behavior depends on case-sensitivity and conditional compile tags.

## `sources/security/openssl/util/perl/OpenSSL/stackhash.pm`
- **Purpose:** Macro text generator for typed `STACK_OF` and `LHASH_OF` wrappers.
- **Important symbols/config:** `generate_stack_macros*`, `generate_lhash_macros`, core template `generate_stack_macros_int`.
- **Dependencies:** `Exporter`.
- **Integration role:** Produces compatibility/type-checking macro blocks that map typed stack/hash operations to generic OpenSSL container APIs.
- **Risks/study notes:** Output is pure textual macros; correctness depends on consistent type names and thunk/check helper availability in consuming headers.

