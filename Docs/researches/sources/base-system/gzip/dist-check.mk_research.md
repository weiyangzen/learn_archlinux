# Research: sources/base-system/gzip/dist-check.mk

Source group: `group-003296-4497a66461dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gzip/configure.ac`
- **Purpose:** Autoconf/Automake entrypoint for building gzip with gnulib, compiler capability checks, optional IBM Z DFLTCC support, and assembler-path probing.
- **Important symbols/config:** `AC_INIT` version via `build-aux/git-version-gen`; `--enable-gcc-warnings`; `--enable-dfltcc`; `GNULIB_NO_VLA`; `GNULIB_SIGPROCMASK_SINGLE_THREAD`; `ASFLAGS_config`; transformed program name vars (`GZIP_TRANSFORMED`, etc.).
- **Dependencies:** Autoconf/Automake, gnulib macros (`gl_EARLY`, `gl_INIT`, warning helpers), toolchain tools (`CC`, `CPP`, `NM`, assembler).
- **Integration role:** Produces `Makefile` trees and compile-time defines consumed across `gzip.c`, `deflate.c`, `dfltcc.c`, and tests.
- **Risks/study notes:** GCC warning policy is highly toolchain-sensitive; assembler detection has platform exceptions (e.g., musl TEXTREL concern); feature behavior depends heavily on configure-time environment.

### `sources/base-system/gzip/deflate.c`
- **Purpose:** Core software DEFLATE compressor (LZ77 matching + block emission), including fast mode and lazy-match mode.
- **Important symbols/config:** `HASH_BITS`, `HASH_SIZE`, `TOO_FAR`, `RSYNC_WIN`, `configuration_table[0..9]`, `INSERT_STRING`, `UPDATE_HASH`, `FLUSH_BLOCK`, `deflate_fast`, `gzip_deflate`, `longest_match`, `fill_window`.
- **Dependencies:** Global buffers/state from `gzip.h`; Huffman/block output via `ct_tally`/`flush_block` in `trees.c`; I/O via `read_buf`; optional asm hooks with `ASMV`.
- **Integration role:** Main compression engine used for normal gzip deflation (or fallback when hardware offload is unavailable).
- **Risks/study notes:** Many performance/correctness invariants rely on window and lookahead bounds; macro-heavy code is hard to reason about; rsync mode alters flush behavior and can affect compression ratio.

### `sources/base-system/gzip/deflate.h`
- **Purpose:** Small header exporting deflate internals shared with other modules.
- **Important symbols/config:** Externs for `block_start`, `prev_length`, `strstart`, `match_start`, `max_chain_length`, `good_match`.
- **Dependencies:** Includes `config.h` and `tailor.h` for portability/compile settings.
- **Integration role:** Lets related compression code reference deflate state without duplicating declarations.
- **Risks/study notes:** Exposed mutable globals increase coupling and make refactors/thread-safety harder.

### `sources/base-system/gzip/dfltcc.c`
- **Purpose:** IBM Z hardware acceleration path for deflate/inflate via DFLTCC instruction, with software fallback.
- **Important symbols/config:** `dfltcc()` inline-asm wrapper, `is_dfltcc_enabled()`, parameter block `struct dfltcc_param_v0`, env knobs (`DFLTCC`, `DFLTCC_LEVEL_MASK`, `DFLTCC_BLOCK_SIZE`, `DFLTCC_FIRST_FHT_BLOCK_SIZE`, `DFLTCC_RIBM`), entrypoints `dfltcc_deflate`/`dfltcc_inflate`.
- **Dependencies:** Global gzip buffers/state (`inbuf`, `outbuf`, `window`, CRC helpers, bit output helpers); optional SystemTap probes (`sys/sdt.h`).
- **Integration role:** Optional high-performance backend selected at runtime; falls back to `gzip_deflate`/`gzip_inflate` when unsupported or disabled.
- **Risks/study notes:** Architecture-specific inline asm and bitfield layout are fragile; correctness depends on exact parameter semantics and buffer bookkeeping; env-driven tuning can create hard-to-reproduce bugs.

### `sources/base-system/gzip/dist-check.mk`
- **Purpose:** Extra distribution-quality checks beyond default `distcheck`.
- **Important symbols/config:** Custom targets `my-distcheck` and `taint-distcheck`; path-poison checks (`coreutils-path-check`, `generic-path-check`); install transform check; tarball extraction mode selection.
- **Dependencies:** GNU make, test shell tools, generated tarballs, test suite.
- **Integration role:** Hardens release process by validating installs, PATH assumptions, tainted directory handling, and source-tarball reproducibility.
- **Risks/study notes:** Highly GNU/coreutils-centric; environment-sensitive (tool availability, path behavior); can be noisy on nonstandard CI hosts.

### `sources/base-system/gzip/gunzip.1`
- **Purpose:** Manpage alias shim for `gunzip`.
- **Important symbols/config:** Single roff directive `.so man1/gzip.1`.
- **Dependencies:** `gzip.1` must be installed and reachable by man.
- **Integration role:** Avoids duplicated documentation by sharing the main gzip manpage.
- **Risks/study notes:** Packaging/manpath issues can break alias visibility if `gzip.1` is missing.

### `sources/base-system/gzip/gunzip.in`
- **Purpose:** Shell wrapper implementing `gunzip` CLI identity while delegating work to `gzip -d`.
- **Important symbols/config:** Embedded `usage`/`version` text; handles `--help` and `--version`; final `exec 'gzip' -d "$@"`.
- **Dependencies:** Runtime `gzip` executable in PATH.
- **Integration role:** Provides expected command name/interface compatibility without duplicating decompression logic.
- **Risks/study notes:** PATH resolution controls which `gzip` runs; wrapper behavior intentionally minimal.

### `sources/base-system/gzip/gzexe.1`
- **Purpose:** Manpage for `gzexe`, which converts executables to self-decompressing shell wrappers.
- **Important symbols/config:** Documents `-d` decompression mode and caveats/security implications.
- **Dependencies:** `gzexe` script plus standard shell utilities.
- **Integration role:** User-facing guidance and warnings for a niche tool in the gzip suite.
- **Risks/study notes:** Explicitly warns about security exposure from shell-wrapper execution and PATH dependence.

### `sources/base-system/gzip/gzexe.in`
- **Purpose:** Script to compress/decompress executables in place using a prepended self-extracting shell stub.
- **Important symbols/config:** `decomp` mode switch, temp-file handling with `mktemp` fallback, `skip=` line protocol, setuid/setgid refusal, self-dependency blacklist, backup as `FILE~`.
- **Dependencies:** Shell tools (`sed`, `tail`, `gzip`, `mktemp`, `cp`, `mv`, `ln`, etc.).
- **Integration role:** Adds optional executable-wrapping utility around core gzip compression.
- **Risks/study notes:** Complex shell quoting/portability paths; relies on runtime PATH tools; wrapper execution model can be security-sensitive.

### `sources/base-system/gzip/gzip.1`
- **Purpose:** Canonical user manual for `gzip`, `gunzip`, and `zcat`.
- **Important symbols/config:** Full option semantics (`-1..-9`, `--rsyncable`, `--synchronous`, naming/timestamp flags), format compatibility notes, diagnostics, environment behavior (`GZIP`).
- **Dependencies:** Reflects behavior implemented mainly in `gzip.c` and codec modules.
- **Integration role:** Contract/documentation baseline for CLI behavior and expected compatibility.
- **Risks/study notes:** Must track implementation changes closely; subtle behavior (multi-member streams, suffix handling, metadata restore) is easy to drift.

### `sources/base-system/gzip/gzip.c`
- **Purpose:** Main program orchestration: argument parsing, file traversal, format detection, dispatch to compress/decompress backends, and filesystem-safe output handling.
- **Important symbols/config:** Global option/state variables (`decompress`, `to_stdout`, `level`, `rsync`, `synchronous`, etc.); dispatch pointer `work`; key functions `treat_file`, `treat_stdin`, `get_method`, `create_outfile`, `copy_stat`, signal cleanup path.
- **Dependencies:** Core APIs from `gzip.h`; gnulib helpers (`dirname`, `yesno`, `xalloc`, `utimens`); codec entrypoints (`zip`, `unzip`, `unlzw`, `unlzh`, etc.).
- **Integration role:** Central control plane tying CLI, I/O safety, metadata preservation, and codec modules into the final utility behavior.
- **Risks/study notes:** Large global mutable state and many mode combinations (`-c/-t/-l/-r/-f`) increase regression surface; careful signal/unlink logic is critical for data safety.

### `sources/base-system/gzip/gzip.h`
- **Purpose:** Shared core header for types, constants, globals, macros, and cross-module function declarations.
- **Important symbols/config:** Buffer sizing (`INBUFSIZ`, `OUTBUFSIZ`, `WSIZE`), format constants (`GZIP_MAGIC`, flags), I/O macros (`get_byte`, `put_byte`), global externs (buffers, counters, filenames), module function prototypes.
- **Dependencies:** Pulls common libc headers and project portability context.
- **Integration role:** ABI-like contract among all gzip C modules.
- **Risks/study notes:** Macro-heavy design and shared globals make accidental coupling easy; changing sizes/types has wide blast radius.

### `sources/base-system/gzip/inflate.c`
- **Purpose:** Software DEFLATE decompressor (stored/fixed/dynamic Huffman block decoding) derived from classic Mark Adler implementation.
- **Important symbols/config:** `huft` table structure, `huft_build`, `inflate_codes`, `inflate_stored`, `inflate_fixed`, `inflate_dynamic`, bit-buffer macros (`NEEDBITS`, `DUMPBITS`), entrypoint `gzip_inflate`.
- **Dependencies:** Shared buffers/state from `gzip.h` (`window`, `inbuf`, `outcnt`, `fill_inbuf`, `flush_window`).
- **Integration role:** Primary software inflate path and fallback when hardware inflate is unavailable.
- **Risks/study notes:** Manual bitstream parsing/table building is sensitive to malformed input; correctness depends on strict bounds and edge-case handling.

### `sources/base-system/gzip/lzw.h`
- **Purpose:** Definitions for legacy LZW (`compress` format) interoperability.
- **Important symbols/config:** `BITS`, `INIT_BITS`, `LZW_MAGIC`, dictionary control flags (`BLOCK_MODE`, `CLEAR`, `FIRST`), `maxbits`, `unlzw` prototype.
- **Dependencies:** Included by modules that need format constants or compatibility checks.
- **Integration role:** Keeps gzip able to read old `.Z`-style streams.
- **Risks/study notes:** Legacy format constraints and reserved bits are compatibility traps; mostly maintenance burden for backward compatibility.

### `sources/base-system/gzip/revision.h`
- **Purpose:** Legacy revision metadata constants.
- **Important symbols/config:** `PATCHLEVEL`, `REVDATE`.
- **Dependencies:** Included where historical revision identifiers are needed.
- **Integration role:** Minimal metadata hook; modern versioning is largely elsewhere.
- **Risks/study notes:** Values look historical and may not reflect current release branding unless synchronized intentionally.

### `sources/base-system/gzip/tailor.h`
- **Purpose:** Platform/target adaptation layer defining OS-specific macros, defaults, and portability shims.
- **Important symbols/config:** OS detection blocks (MSDOS/OS2/WIN32/ATARI), `Z_SUFFIX`, path limits, `SET_BINARY_MODE`, allocation wrappers (`fcalloc`/`fcfree`), fallback macros (`EXPAND`, `FALLTHROUGH`).
- **Dependencies:** Used across most C modules before logic headers.
- **Integration role:** Centralizes compile-time behavior differences for filesystems, suffix policy, memory model, and binary/text mode.
- **Risks/study notes:** Dense conditional logic for legacy platforms can hide dead paths and platform-specific bugs.

### `sources/base-system/gzip/trees.c`
- **Purpose:** Huffman-tree construction and block encoding for DEFLATE output.
- **Important symbols/config:** Tree descriptors (`l_desc`, `d_desc`, `bl_desc`), static/dynamic trees, `ct_init`, `ct_tally`, `flush_block`, `build_tree`, `send_all_trees`, `compress_block`.
- **Dependencies:** Bit output (`send_bits`, `bi_windup`) and shared buffers from `gzip.h`; uses deflate globals (`block_start`, `strstart`).
- **Integration role:** Converts match/literal stream from `deflate.c` into stored/static/dynamic DEFLATE blocks.
- **Risks/study notes:** Algorithmic complexity and bit-level correctness are critical; small miscalculation in lengths/codes causes stream corruption.

### `sources/base-system/gzip/unlzh.c`
- **Purpose:** Decoder for SCO `compress -H` (LZH) streams.
- **Important symbols/config:** LZH constants (`DICBIT`, `NC`, `NP`), table builders (`make_table`, `read_*_len`), decoders (`decode_c`, `decode_p`, `decode`), entrypoint `unlzh`.
- **Dependencies:** Shared I/O/buffers from `gzip.h`; overlay storage with `prev/head/outbuf/d_buf` conventions; includes `lzw.h` for consistency checks.
- **Integration role:** Optional legacy decompression backend selected by magic detection in `gzip.c`.
- **Risks/study notes:** Buffer overlay and bitstream decode logic are hard to audit; malformed-input handling relies on conservative table validation.

