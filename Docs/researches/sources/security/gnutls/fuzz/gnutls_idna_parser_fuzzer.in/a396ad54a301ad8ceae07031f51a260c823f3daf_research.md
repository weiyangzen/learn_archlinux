# Research: sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/a396ad54a301ad8ceae07031f51a260c823f3daf

Source group: `group-026556-b1b76d4a8015`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

Shared context for all items: these are seed corpus entries consumed by `fuzz/main.c` for `gnutls_idna_parser_fuzzer`, whose core path is `gnutls_idna_map((const char*)data, size, &out, 0)` in `gnutls_idna_parser_fuzzer.c`; on success it asserts C-string consistency (`out.size == strlen(out.data)`) and frees `out.data`.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/2a7b49f1574a7d3a658569e38665009503fd4075`
- Purpose: tiny symbolic seed (`R*+`) to exercise short-token parsing and early error/accept branches.
- Important symbols/config: hits `gnutls_idna_map(..., flags=0)` with minimal length.
- Dependencies: GnuTLS IDNA mapping path, libidn2/unistring stack via `libgnutls`.
- Integration role: base mutation anchor for punctuation-heavy 3-byte inputs.
- Risks: parser edge handling around non-label chars (`*`, `+`), off-by-one logic on short inputs.
- Study notes: useful as a “minimal invalid-ish token” baseline when triaging new crashes.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/30d35b34efc06971550f25a5cb170edcc83e95d6`
- Purpose: mixed printable/control/high-byte sequence; stresses UTF-8 validation and normalization paths.
- Important symbols/config: likely reaches reject paths before successful output assertion.
- Dependencies: byte decoding/Unicode conversion inside IDNA backend.
- Integration role: broad-entropy seed for mutational exploration of malformed multibyte text.
- Risks: decoder robustness with embedded control chars and non-UTF-8 fragments.
- Study notes: high value for sanitizer runs (ASAN/UBSAN) due to heterogeneous byte classes.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/3feac0ff721993aae72a2f34efbbc2e6bb9b4d42`
- Purpose: uppercase alpha run plus punctuation/paren (`LOC...ALHO(IT1`), resembling label-like tokens with invalid separator use.
- Important symbols/config: exercises token scanning and label boundary logic.
- Dependencies: IDNA label parsing, ASCII fast paths.
- Integration role: semi-structured corpus input bridging random bytes and domain-like patterns.
- Risks: long repeated chars with trailing structural chars can expose boundary bugs.
- Study notes: good candidate for minimizing if any crash clusters around `(` handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/41331f8d93c54c97667b91d08fdb5b5a8058bfb0`
- Purpose: very short non-ASCII/binary-like seed (`J�\`�`) for malformed encoding coverage.
- Important symbols/config: tests behavior when input is not valid UTF-8 text.
- Dependencies: low-level conversion/error propagation in `gnutls_idna_map`.
- Integration role: minimal binary seed for mutation toward nearby malformed sequences.
- Risks: signedness/continuation-byte parsing corner cases.
- Study notes: track whether this input is always rejected cleanly (no allocation side effects).

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/5ba93c9db0cff93f52b521d7420e43f6eda2784f`
- Purpose: single NUL byte seed.
- Important symbols/config: key check for `size`-bounded parsing vs C-string assumptions.
- Dependencies: `gnutls_idna_map` length-respecting API contract.
- Integration role: canonical corpus case for embedded-NUL handling.
- Risks: accidental `strlen`-style truncation in internal code; inconsistent reject/accept behavior.
- Study notes: high-priority regression seed whenever string-handling code is refactored.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/5f0a3e8f105892ca794b155846d55eac61692737`
- Purpose: short punctuation-interleaved alpha input (`a))aa`).
- Important symbols/config: stresses parser reaction to repeated invalid delimiter chars.
- Dependencies: label grammar checks in IDNA map routine.
- Integration role: mutation base for bracket/paren-heavy malformed labels.
- Risks: repeated invalid punctuation may trigger loop/state-machine mistakes.
- Study notes: compare behavior against similarly structured seeds (`... ) ...` variants).

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/7cc4d67180c0f1f5bf00f4737d2811db258c37fd`
- Purpose: alpha string with uppercase prefix and lowercase run (`COMALHOjjjjjjjSD`).
- Important symbols/config: exercises case handling plus long same-char streaks.
- Dependencies: ASCII normalization and label validation paths.
- Integration role: semi-domain-like text seed for case-mapping mutations.
- Risks: normalization or fold logic inconsistencies across mixed case segments.
- Study notes: useful for differential checks with reverse IDNA fuzzer behavior.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/8d5332adaf4fe14d81e85624de2b018c261c83ae`
- Purpose: punctuation-focused input (`?]%'?]%T`).
- Important symbols/config: probes rejection paths dominated by non-alnum tokens.
- Dependencies: syntax filter layer before/inside IDNA mapping.
- Integration role: drives parser into error handling branches quickly.
- Risks: malformed-token loops, poor diagnostics, or inconsistent status codes.
- Study notes: good seed to validate no unexpected successful mapping occurs.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/a396ad54a301ad8ceae07031f51a260c823f3daf`
- Purpose: long `g` run with punctuation and terminal NUL (`g)ggg...*BSq\0`).
- Important symbols/config: combines length stress + embedded NUL + punctuation.
- Dependencies: allocation sizing, per-byte scanning, Unicode conversion guardrails.
- Integration role: high-value composite seed for deep mutation.
- Risks: boundary errors from long run + terminator-like byte; partial-parse inconsistencies.
- Study notes: prioritize in coverage-guided minimization if it reaches unique edges.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/bb7519e36a5abd1baef609abb95db1b0e42e03dc`
- Purpose: structured prefix then very long `a` tail.
- Important symbols/config: length-heavy ASCII case for allocation and loop performance.
- Dependencies: buffer growth/path length constraints in IDNA mapping backend.
- Integration role: corpus anchor for long-label mutation trajectories.
- Risks: potential quadratic behavior or length-bound bugs.
- Study notes: track max accepted/rejected lengths around this seed in perf fuzzing.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/d1cd3d5d399f3549ef5cd10d0bb8405e0f41eb0f`
- Purpose: tiny two-byte alpha seed (`RT`).
- Important symbols/config: minimal valid-looking ASCII token path.
- Dependencies: fast-path checks in `gnutls_idna_map`.
- Integration role: simple seed for mutational expansion from shortest non-empty input.
- Risks: low direct risk, but useful for catching “too-short input” branch mistakes.
- Study notes: keep for baseline reproducibility and mutation diversity.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/ee659943acfb1a3987af79040c7dd55b5c51b6b7`
- Purpose: very long repeated `V`/`T` sequence with case variation (`...t...`).
- Important symbols/config: stresses long-run processing and case normalization logic.
- Dependencies: loop stability and output-length/accounting logic.
- Integration role: large repetitive seed likely to mutate into boundary-reaching cases.
- Risks: performance hot spots, overflow/size accounting defects on large repetitive input.
- Study notes: pair with sanitizer + timeout monitoring to detect pathological runtime.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/ee6973261fac12bcf2f09b513438641d479ef9d3`
- Purpose: domain-like text with punctuation anomalies (`b!er.dede)er.de`).
- Important symbols/config: closest to realistic hostname pattern but intentionally invalid chars.
- Dependencies: label separator handling (`.`) and invalid-char rejection.
- Integration role: realistic malformed-domain seed for security-relevant parser behavior.
- Risks: improper acceptance/sanitization of near-domain strings.
- Study notes: strong candidate for policy/regression assertions about reject semantics.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/f44217a81173869e08671753c52553646ff5d95b`
- Purpose: repeated asterisk seed (`****`), pure punctuation.
- Important symbols/config: forces non-alphanumeric-only path.
- Dependencies: invalid-label checks.
- Integration role: minimal punctuation repetition case for mutation around symbol classes.
- Risks: state-machine repetition handling bugs.
- Study notes: useful when bisecting crashes that involve repeated identical delimiters.

### FILE: `sources/security/gnutls/fuzz/gnutls_idna_parser_fuzzer.in/fc7d0618ee6f0a1dc0eb22ce0dd7bee0e328698d`
- Purpose: short mixed uppercase + punctuated token (`CTQQO)G`).
- Important symbols/config: exercises transition between valid ASCII run and invalid separator.
- Dependencies: scanner/parser branch from accept-like prefix to error suffix.
- Integration role: compact “prefix-valid then fail” seed for branch coverage.
- Risks: partial-state cleanup bugs after late invalid character.
- Study notes: useful for checking deterministic error handling after long valid prefixes.

