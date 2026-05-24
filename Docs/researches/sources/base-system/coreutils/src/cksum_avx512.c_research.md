# Research: sources/base-system/coreutils/src/cksum_avx512.c

Source group: `group-001156-3d927db13d99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/coreutils/src/.gitignore`
- **Purpose**: Ignores generated binaries, helper headers, and build stamps in `src/` so source tree stays clean.
- **Important symbols/config**: `*.exe`, `/.dirstamp`, escaped `\[` entry, and a long explicit list of coreutils program outputs (`cat`, `chmod`, `cksum`, etc.).
- **Dependencies**: Build system naming conventions (Autotools-generated artifacts and utility binary names).
- **Integration role**: Prevents accidental commits of compiled outputs in a multi-binary source directory.
- **Risks**: Explicit binary list can drift if new tools are added/renamed; unusual escaped entry `\[` is easy to overlook.
- **Study notes**: Compare with `Makefile.am` targets to confirm ignore coverage.

## FILE: `sources/base-system/coreutils/src/basename.c`
- **Purpose**: Implements `basename(1)` argument parsing and basename/suffix stripping behavior.
- **Important symbols/config**: `PROGRAM_NAME`, `longopts`, `remove_suffix`, `perform_basename`; options `-a/-s/-z`.
- **Dependencies**: `base_name`, `strip_trailing_slashes`, path macros (`IS_RELATIVE_FILE_NAME`, `FILE_SYSTEM_PREFIX_LEN`) from coreutils/gnulib.
- **Integration role**: Small standalone utility integrated with shared i18n/help/version/error infrastructure.
- **Risks**: Subtle POSIX/path-root edge cases (`//`, drive prefixes), option-mode interactions (`-s` implies `-a`), and suffix removal rules.
- **Study notes**: Trace behavior for one-arg vs multi-arg modes and root-path suffix suppression.

## FILE: `sources/base-system/coreutils/src/basenc.c`
- **Purpose**: Implements `base32`, `base64`, and multi-encoding `basenc` (BASE_TYPE==42) encode/decode paths.
- **Important symbols/config**: Compile-time `BASE_TYPE`; runtime function-pointer dispatch in `basenc` mode (`base_encode`, `base_decode_ctx`, `required_padding`, `isubase`, etc.); options `--base*`, `-d`, `-i`, `-w`.
- **Dependencies**: `base32.h`, `base64.h`, GMP (`gmp.h`) for base58, shared I/O/error helpers, dynamic alloc helpers (`xpalloc`, `xrealloc`).
- **Integration role**: Unified streaming encoder/decoder with algorithm-specific adapters and normalization wrappers.
- **Risks**: High complexity in polymorphic decode state, finalize/autopadding behavior, `--ignore-garbage` memmove cost/correctness, and strictness differences between alphabets.
- **Study notes**: Start from `main` dispatch, then follow `do_encode`/`do_decode`; separately audit base58 (buffered finalize), z85 length constraints, and base64url/base32hex translation wrappers.

## FILE: `sources/base-system/coreutils/src/cat.c`
- **Purpose**: Implements `cat(1)` fast path and formatted path (`-n/-b/-s/-E/-T/-v` etc.).
- **Important symbols/config**: `simple_cat`, rich `cat` formatter state (`newlines2`, `pending_cr`), zero-copy helpers `copy_cat` (copy_file_range) and `splice_cat`.
- **Dependencies**: Low-level I/O wrappers (`full_write`, `ioblksize`, `splice`, `isapipe`, `fadvise`, `xbinary-io`, aligned alloc helpers).
- **Integration role**: Chooses best runtime transport (copy_file_range/splice/read+write) and falls back to formatting engine when needed.
- **Risks**: Stateful newline/CR handling across files, platform-specific syscall fallbacks, self-copy detection, and large-buffer logic for quoting expansion.
- **Study notes**: Map decision tree in `main`; test transitions between optimized and formatted modes.

## FILE: `sources/base-system/coreutils/src/chcon.c`
- **Purpose**: Implements SELinux context changes (`chcon`) including full context, component updates, reference mode, and recursion.
- **Important symbols/config**: `specified_context` vs `specified_{user,role,range,type}`, `compute_context_from_mask`, `change_file_context`, FTS traversal options.
- **Dependencies**: SELinux APIs (`getfilecon*`, `setfilecon*`, `context_*`), `xfts`, root-preserve helpers.
- **Integration role**: Traverses filesystem safely and applies SELinux context operations with symlink/dereference policy controls.
- **Risks**: Partial context on unlabeled files fails by design; symlink/recurse option compatibility is nuanced; preserve-root safety depends on correct FTS flow.
- **Study notes**: Follow option resolution (`-R`, `-H/-L/-P`, `--dereference/-h`) before reviewing per-entry handler logic.

## FILE: `sources/base-system/coreutils/src/chmod.c`
- **Purpose**: Implements `chmod` mode parsing, traversal, and permission changes.
- **Important symbols/config**: `mode_compile/mode_adjust`, `diagnose_surprises`, `verbosity`, `dereference`, `process_file`.
- **Dependencies**: `modechange.h`, `filemode.h`, `xfts`, root-preserve helpers, `fchmodat`.
- **Integration role**: Handles symbolic/octal/`--reference` mode application across recursive traversal with symlink policy.
- **Risks**: Non-portable shorthand mode parsing via getopt trickery is intentionally permissive; symlink behavior differs by recurse/bit-flags; special-bit post-check (`mode_changed`) needed for kernel-cleared bits.
- **Study notes**: Inspect constructed `mode` string path and surprise diagnostics (`chmod -w file` style).

## FILE: `sources/base-system/coreutils/src/chown-chgrp.c`
- **Purpose**: Build variant selector for `chgrp`.
- **Important symbols/config**: Defines global `chown_mode = CHOWN_CHGRP`.
- **Dependencies**: `chown.h`.
- **Integration role**: Tiny translation unit used to produce `chgrp` binary from shared `chown.c`.
- **Risks**: Minimal; depends on correct linkage against shared `chown.c`.
- **Study notes**: Check build rules to see executable naming and object composition.

## FILE: `sources/base-system/coreutils/src/chown-chown.c`
- **Purpose**: Build variant selector for `chown`.
- **Important symbols/config**: Defines global `chown_mode = CHOWN_CHOWN`.
- **Dependencies**: `chown.h`.
- **Integration role**: Counterpart to `chown-chgrp.c`, selecting owner+group semantics.
- **Risks**: Minimal; linkage/config mismatch would swap behavior.
- **Study notes**: Pair with `PROGRAM_NAME` macro logic in `chown.c`.

## FILE: `sources/base-system/coreutils/src/chown-core.c`
- **Purpose**: Shared ownership-change engine used by `chown` and `chgrp`.
- **Important symbols/config**: `Chown_option` lifecycle, `restricted_chown` race-mitigation path, `change_file_owner`, verbosity reporting helpers.
- **Dependencies**: passwd/group lookup APIs, `xfts`, root-preserve helpers, `lchownat/chownat/fchown`.
- **Integration role**: Core traversal/action logic separated from CLI parsing.
- **Risks**: TOCTOU handling is conditional (safe path falls back when unsupported); symlink semantics and `--from` filtering interactions are subtle.
- **Study notes**: Focus on `restricted_chown` return states and when fallback to ordinary `chown` occurs.

## FILE: `sources/base-system/coreutils/src/chown-core.h`
- **Purpose**: Shared types/APIs for ownership-changing programs.
- **Important symbols/config**: `enum Change_status`, `enum Verbosity`, `struct Chown_option`, `chown_files`.
- **Dependencies**: `dev-ino.h`, standard uid/gid types.
- **Integration role**: Contract between CLI front-end (`chown.c`) and core engine (`chown-core.c`).
- **Risks**: API drift risk if struct fields/enums change without synchronized updates.
- **Study notes**: Treat as authoritative interface for ownership traversal behavior knobs.

## FILE: `sources/base-system/coreutils/src/chown.c`
- **Purpose**: CLI front-end for both `chown` and `chgrp`, delegating execution to `chown_files`.
- **Important symbols/config**: `PROGRAM_NAME` depends on `chown_mode`; options include `--from`, `--reference`, recurse/symlink policies.
- **Dependencies**: `chown-core`, `userspec` parser, `xfts`, root-preserve helpers.
- **Integration role**: Parses and validates user/group specs, builds `Chown_option`, invokes shared engine.
- **Risks**: Complex option compatibility matrix (`-R` with dereference modes), warning-vs-fatal parse paths from `parse_user_spec_warn`.
- **Study notes**: Track `uid/gid` derivation for plain `chgrp` path (`":" + group` synthesis).

## FILE: `sources/base-system/coreutils/src/chown.h`
- **Purpose**: Declares mode selector enum used to compile/run shared `chown.c` as `chown` or `chgrp`.
- **Important symbols/config**: `enum chown_modes { CHOWN_CHOWN, CHOWN_CHGRP }`, external `chown_mode`.
- **Dependencies**: Linked by tiny selector C files.
- **Integration role**: Small ABI bridge for multi-binary composition.
- **Risks**: Very low; incorrect definition causes wrong command identity.
- **Study notes**: Verify one-definition linkage from `chown-chown.c` / `chown-chgrp.c`.

## FILE: `sources/base-system/coreutils/src/chroot.c`
- **Purpose**: Implements `chroot` command with optional user/group/supplementary group setup and command execution.
- **Important symbols/config**: options `--userspec`, `--groups`, `--skip-chdir`; helpers `parse_additional_groups`, `is_root`.
- **Dependencies**: passwd/group/NSS lookups, `parse_user_spec_warn`, `mgetgroups`, `setgroups/setgid/setuid`, `execvp`.
- **Integration role**: Performs environment transition (root dir + identity/groups) then execs target command/shell.
- **Risks**: Dual pre/post-chroot identity lookup complexity, platform `setgroups` behavior differences, and `--skip-chdir` safety gating to old `/`.
- **Study notes**: Understand why lookups occur both outside and inside chroot (NSS/plugin loading and differing identity DBs).

## FILE: `sources/base-system/coreutils/src/cksum.c`
- **Purpose**: Unified checksum CLI supporting many algorithms and modes (print/verify, tagged/untagged, hex/base64/raw).
- **Important symbols/config**: Heavy compile-time specialization via `HASH_ALGO_*`; runtime `cksum_algorithm` (for cksum build); parser/validator `split_3`, `digest_check`, `digest_file`.
- **Dependencies**: Multiple hash libs (`md5`, `sha*`, `blake2`, `sm3`), crc/sum backends, base64, argmatch, i18n/error/shared I/O.
- **Integration role**: Front-end orchestrator over backend digest stream functions and output/check formatting.
- **Risks**: Very complex format parsing (BSD/reversed/tagged/base64 ambiguity), many option interlocks, and algorithm-length validation edge cases.
- **Study notes**: First map macro-selected program personality, then audit `--check` parsing and strict/warn/status behaviors.

## FILE: `sources/base-system/coreutils/src/cksum.h`
- **Purpose**: Declares checksum algorithm enum and global selection variable for cksum multi-algorithm mode.
- **Important symbols/config**: `enum Algorithm` values (`bsd`, `sysv`, `crc`, `sha*`, `blake2b`, `sm3`, etc.), `extern cksum_algorithm`.
- **Dependencies**: Consumed by `cksum.c` and related backend code.
- **Integration role**: Shared algorithm identifier contract.
- **Risks**: Enum ordering must match arg/tag/function tables in `cksum.c`.
- **Study notes**: Keep synchronized with `algorithm_args`, `algorithm_tags`, `algorithm_bits`.

## FILE: `sources/base-system/coreutils/src/cksum_avx2.c`
- **Purpose**: AVX2+VPCLMUL accelerated POSIX CRC computation backend.
- **Important symbols/config**: `BUFLEN`, folding constants, multi-stage fold loops (parallel then single), byte-tail fallback.
- **Dependencies**: x86 intrinsics (`x86intrin.h`), `crctab`, checked length arithmetic (`ckd_add`).
- **Integration role**: Optional fast path selected by runtime CPU capability checks in `cksum_crc.c`.
- **Risks**: Intrinsic-heavy logic is hard to verify; correctness depends on constants/shuffles and endian handling.
- **Study notes**: Compare algorithm structure against pclmul/avx512 siblings and Intel whitepaper mapping.

## FILE: `sources/base-system/coreutils/src/cksum_avx512.c`
- **Purpose**: AVX-512 accelerated CRC backend with wider folding blocks.
- **Important symbols/config**: Similar structure to AVX2 version but 512-bit vectors and larger fold factors.
- **Dependencies**: AVX-512 intrinsics, `crctab`, checked length accounting.
- **Integration role**: Highest-performance x86 backend when `avx512f+bw+vpclmulqdq` are available.
- **Risks**: Same intrinsic correctness risks plus feature-detection mismatch potential across CPUs/toolchains.
- **Study notes**: Validate fallback behavior when partial CPU feature sets exist.

## FILE: `sources/base-system/coreutils/src/cksum_crc.c`
- **Purpose**: CRC32 core implementation, optional table generator (`CRCTAB` mode), runtime backend selection, and output helpers.
- **Important symbols/config**: Hardware detection wrappers (`avx512_supported`, `avx2_supported`, `pclmul_supported`, `vmull_supported`), `cksum_slice8`, `crc_sum_stream`, `crc32b_sum_stream`.
- **Dependencies**: `crctab`, `cpu-supports`, optional `getauxval`/HWCAP for ARM, `crc.h`.
- **Integration role**: Central CRC backend used by `cksum.c`; mediates between optimized and portable paths.
- **Risks**: Runtime dispatch correctness, debug messaging assumptions, endian conversions (`htobe32`) and length finalization for POSIX CRC.
- **Study notes**: Distinguish POSIX `crc` finalization from `crc32b` raw update path.

## FILE: `sources/base-system/coreutils/src/cksum_crc.h`
- **Purpose**: Public header for CRC stream/output functions and hardware backend entry points.
- **Important symbols/config**: `crc_sum_stream`, `crc32b_sum_stream`, `output_crc`, hardware funcs (`cksum_vmull/pclmul/avx2/avx512`), `crctab`, `cksum_debug`.
- **Dependencies**: stdint/stdio + gnulib attributes.
- **Integration role**: Shared interface between cksum front-end and CRC backend implementations.
- **Risks**: Header guard uses reserved-style identifier (`__CKSUM_CRC_H__`); interface changes must stay in sync with all backend C files.
- **Study notes**: Good map of callable CRC variants and expected signatures.

## FILE: `sources/base-system/coreutils/src/cksum_pclmul.c`
- **Purpose**: SSE/PCLMULQDQ optimized CRC backend for x86.
- **Important symbols/config**: 128-bit fold constants, parallel fold of 8 blocks -> 4 blocks -> 1 block, byte-tail fallback.
- **Dependencies**: x86 intrinsics, `crctab`, checked length arithmetic.
- **Integration role**: Mid-tier acceleration path when AVX2/AVX512 unavailable.
- **Risks**: Constant/shuffle or fold-step mistakes can silently corrupt CRC; complex loop invariants.
- **Study notes**: Use as baseline when comparing AVX2/AVX512 port variants.

## FILE: `sources/base-system/coreutils/src/cksum_vmull.c`
- **Purpose**: ARM NEON/PMULL optimized CRC backend.
- **Important symbols/config**: `bswap_neon`, VMULL-based fold loops mirroring pclmul structure, byte-tail fallback.
- **Dependencies**: ARM NEON intrinsics (`arm_neon.h`), `crctab`, checked length arithmetic.
- **Integration role**: ARM hardware-accelerated backend selected via HWCAP PMULL detection.
- **Risks**: Endianness/byte-swap correctness is critical; ARM feature probing and intrinsic behavior portability.
- **Study notes**: Compare fold pipeline to x86 versions; verify identical CRC outputs across backends.

