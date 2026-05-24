# Research: sources/base-system/glibc/sysdeps/arm/armv6/rawmemchr.S

Source group: `group-002651-61c4197a6389`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/arm/armv6/rawmemchr.S`
- **Purpose:** ARMv6 optimized `__rawmemchr`/`rawmemchr` that finds the first matching byte in an unsized buffer, assuming the match exists.
- **Key symbols/config:** `ENTRY (__rawmemchr)`, `weak_alias (__rawmemchr, rawmemchr)`, `libc_hidden_def`; compile-time branches on `ARCH_HAS_T2` and `__ARMEL__`.
- **Core algorithm:** Short byte loop to reach 8-byte alignment (capped by ~16 bytes), then 8-byte scanning via `ldrd`; replicates target byte across a word, uses `eor` + `uqsub8` trick to detect zero bytes (i.e., matches), `clz` to locate first matching byte.
- **Dependencies:** `sysdep.h` macros, ARMv6 DSP instruction `uqsub8`, `pld` prefetch, endianness-aware `rev`.
- **Integration role:** Architecture-specific fast path for libc byte-search primitives where caller guarantees presence of target.
- **Risks:** If target byte is absent, behavior is undefined for `rawmemchr` and loop can overread/fault; correctness is sensitive to endianness and bit-offset math (`clz` + byte index adjustment).
- **Study notes:** Compare this with `strlen.S` and `strchr.S`; all share the same alignment + word-scan skeleton and `0x01010101` byte-detection pattern.

### `sources/base-system/glibc/sysdeps/arm/armv6/stpcpy.S`
- **Purpose:** Placeholder source noting `stpcpy` implementation is provided in `strcpy.S`.
- **Key symbols/config:** No code/symbols defined here.
- **Dependencies:** Build/system layout dependency on `strcpy.S` containing `__stpcpy` logic.
- **Integration role:** Keeps per-function source tree structure while sharing implementation.
- **Risks:** Easy to misread as missing implementation if browsing file-by-file only.
- **Study notes:** Treat `strcpy.S` as authoritative for both `strcpy` and `stpcpy` behavior.

### `sources/base-system/glibc/sysdeps/arm/armv6/strchr.S`
- **Purpose:** ARMv6 optimized `strchr`/`index` to find first `C` in NUL-terminated string, returning `NULL` on no match.
- **Key symbols/config:** `ENTRY (strchr)`, `weak_alias (strchr, index)`, hidden builtin def; uses `ARCH_HAS_T2`, `__ARMEL__`, CFI directives for unwind info.
- **Core algorithm:** Initial bytewise alignment probe (also checks EOS), then 8-byte loop detecting both EOS and target byte in parallel using `uqsub8` on raw and XOR-transformed words.
- **Dependencies:** `sysdep.h` macros, `ldrd`, `uqsub8`, `pld`, `clz`, endian handling via `rev`.
- **Integration role:** Primary architecture-specific implementation of `strchr` for ARMv6 libc.
- **Risks:** Subtle disambiguation between EOS and target in final word; off-by-one/endianness errors would break return pointer or NULL semantics.
- **Study notes:** Final label `99` centralizes return disambiguation; this is a good pattern reference for mixed “find target or terminator” scans.

### `sources/base-system/glibc/sysdeps/arm/armv6/strcpy.S`
- **Purpose:** Shared ARMv6 implementation of `strcpy` and `stpcpy` with fast aligned/unaligned copy paths.
- **Key symbols/config:** `ENTRY (__stpcpy)` and `ENTRY (strcpy)` share core at label `0`; `ip` encodes mode (`0` for stpcpy, original dest for strcpy); endian macros `lsh_gt`/`lsh_ls`; `ARCH_HAS_T2`, `__ARMEB__`.
- **Core algorithm:** Byte loop until source alignment or EOS, then 8-byte loads with EOS detection via `uqsub8`; separate fast path for word-aligned dest and macro-generated rotated paths for dest misalignments 1/2/3.
- **Dependencies:** `sysdep.h`, ARMv6 instructions (`ldrd`, `uqsub8`, `pld`), macro expansion (`unaligned_copy`), CFI unwind annotations.
- **Integration role:** High-performance string copy primitive used broadly by libc and applications.
- **Risks:** Complex unaligned macro paths are correctness-sensitive; overlapping src/dst remains undefined per `strcpy`; return-value multiplexing through `ip` is efficient but easy to break during refactors.
- **Study notes:** This file is the most intricate in the set; trace each `.Lunaligned{1,2,3}` path with concrete byte examples to verify shift/or behavior.

### `sources/base-system/glibc/sysdeps/arm/armv6/strlen.S`
- **Purpose:** ARMv6 optimized `strlen` scanning for first NUL byte.
- **Key symbols/config:** `ENTRY (strlen)`, hidden builtin def; `ARCH_HAS_T2`, `__ARMEL__`.
- **Core algorithm:** Initial bytewise phase to alignment, then 8-byte word scan with `uqsub8` zero-byte detection; `clz` locates first zero byte; returns `r0 - r1` (current pointer minus original start).
- **Dependencies:** `sysdep.h`, `ldrd`, `uqsub8`, `pld`, `clz`, optional `rev` for little-endian bit ordering.
- **Integration role:** Core libc length primitive with no stack frame in fast path.
- **Risks:** Relies on legal memory past current byte until detection point (standard for optimized strlen-style scans); bit-offset conversion must remain exact.
- **Study notes:** Minimal variant of the same search framework used in `rawmemchr.S`, useful as the cleanest template for understanding the `uqsub8` detection idiom.

### `sources/base-system/glibc/sysdeps/arm/armv6/strrchr.S`
- **Purpose:** ARMv6 optimized `strrchr`/`rindex` to find last occurrence of `C` before EOS.
- **Key symbols/config:** `ENTRY (strrchr)`, `weak_alias (strrchr, rindex)`, hidden builtin def; `ARCH_HAS_T2`, `__ARMEB__`, CFI stack metadata.
- **Core algorithm:** Tracks latest match pointer while scanning bytes to alignment, then processes 8-byte blocks; detects EOS and `C` with `uqsub8`; when EOS found, masks out matches after EOS in final block before computing last-set byte position.
- **Dependencies:** `sysdep.h`, `ldrd`, `uqsub8`, `eor`, `clz`, endian normalization via `rev`.
- **Integration role:** Architecture-specific reverse-character search primitive.
- **Risks:** Final-word masking logic (`sub/eor/and`) is subtle and easy to regress; endianness conversions are critical for correct “last match” location.
- **Study notes:** Unlike `strchr`, this routine must preserve state across iterations (`r0`/`r2` as last hit), making it a good case study in streaming vector-like scan with deferred finalization.

