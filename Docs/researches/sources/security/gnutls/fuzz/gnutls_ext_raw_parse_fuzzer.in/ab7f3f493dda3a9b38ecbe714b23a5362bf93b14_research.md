# Research: sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/ab7f3f493dda3a9b38ecbe714b23a5362bf93b14

Source group: `group-026553-740937d0f89e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/079fcf4ccbfa444296055ae667ca53a4b2820761`
- Purpose: near-structured extension-list seed used as a baseline for mutation.
- Important symbols/config: starts with ext `0x0076` len `0x0005`; includes common TLS ext IDs (`0x000a`, `0x000b`, `0x000d`, `0x0016`, `0x0017`, `0x0023`, `0xff01`, `0x0010`, `0x001c`) and `example.com`.
- Dependencies/integration: consumed by `gnutls_ext_raw_parse` via the fuzzer in raw mode and CH/DTLS-CH modes.
- Risks/study notes: `0x0017` is lengthened (`0x0020`) so following ext headers become payload-like; good for length-accounting and re-sync checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/09a580388b6044acf7fa45fe1efd28cc1d66af5c`
- Purpose: close variant of the baseline corpus sample.
- Important symbols/config: same core ext sequence as previous file, but `0x0017` has zero length.
- Dependencies/integration: same harness path; likely intended as a “cleaner” parseable sibling for mutation crossover.
- Risks/study notes: useful A/B pair with `079f...` to isolate behavior differences from one length-field mutation.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/0b27b34d8f51ee34781a0ef21958275417324800`
- Purpose: short, partially structured ClientHello-like fragment with random bytes.
- Important symbols/config: TLS-ish prefix (`03 03`), tiny mixed payload, trailing `0x001c` len `2` value `0x4000`.
- Dependencies/integration: exercises CH parsing paths under `GNUTLS_EXT_RAW_FLAG_TLS_CLIENT_HELLO`.
- Risks/study notes: truncation and mixed ASCII/high-bit bytes test parser robustness before full extension-table decoding.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/0f9d7d280950fed6d4bf8f60d8da01e615e6eb31`
- Purpose: DTLS-style larger handshake seed.
- Important symbols/config: begins `fe fd`; contains large cipher-suite block followed by extension block patterns also seen in baseline seeds.
- Dependencies/integration: targets DTLS-CH parsing mode in `gnutls_ext_raw_parse`.
- Risks/study notes: stresses transition from handshake body to extension vector with nontrivial offsets and possibly malformed nested lengths.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/1349113d6125a640c4781c9e01ca06fb70adffc8`
- Purpose: jumbo “kitchen sink” seed mixing many fragments and long zero padding.
- Important symbols/config: multiple ext-like segments, duplicated patterns, oversized lengths (`0x00f4` etc.), long trailing NUL runs.
- Dependencies/integration: broad coverage seed for all three harness invocations.
- Risks/study notes: high value for OOB/read-ahead, loop/iteration bounds, and parser state-reset errors after malformed blocks.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/1489f923c4dca729178b3e3233458550d8dddf29`
- Purpose: minimal 2-byte seed.
- Important symbols/config: payload is only `00 00`.
- Dependencies/integration: sanity-checks early exit behavior across all parse modes.
- Risks/study notes: validates minimum-length guards and no-crash on empty-ish vectors.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/194b3a1b127bf188a0e72a72cb07d94afa968d11`
- Purpose: DTLS-style large seed, similar family to `0f9d...`.
- Important symbols/config: `fe fd` prefix, long cipher list, extension segment ending near `0x001c 0x0002 0x4000`.
- Dependencies/integration: DTLS ClientHello path coverage.
- Risks/study notes: additional leading zeros shift offsets; good for off-by-one/offset-calc defects.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/409e8394b4771935fcd87e231d16d947be8e9fc7`
- Purpose: tiny high-entropy structural mutant.
- Important symbols/config: short header-like fields with repeated `54 dd aa 1a f9 e2` chunks and extreme values.
- Dependencies/integration: likely fails deep structure checks quickly, exercising error paths.
- Risks/study notes: useful for integer/length overflow checks in pre-parse framing logic.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/51acf39a1dd8d1005c1b90b039ca204e7ede7a46`
- Purpose: baseline-derived mutation with altered early lengths.
- Important symbols/config: `0x0076` length changed (`0x0015`), `0x000a` length reduced (`0x0004`), rest resembles canonical ext chain.
- Dependencies/integration: raw extension vector parser coverage.
- Risks/study notes: targeted length inconsistency seed; good for partial-parse and residual-data handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/55cc256849841bee7b1b47b23fa6e51a05d92788`
- Purpose: intentionally malformed “sparse” extension list.
- Important symbols/config: early ext bytes collapse into zeros; duplicated later ext headers; includes odd `ff17` and terminal `0x0017` length `0x4000`.
- Dependencies/integration: raw vector parser stress.
- Risks/study notes: strong candidate for malformed-length chain reactions and parser desynchronization.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/58664dc14ddec3bd49e7136b4b6f6e338bc7d4d6`
- Purpose: short seed with repeated printable filler.
- Important symbols/config: starts `fe 00 88 00 30` then many `'` bytes, then `0x0023` block.
- Dependencies/integration: checks resilience to non-protocol filler embedded in ext-like layout.
- Risks/study notes: good for testing scan/skip logic around malformed extension lengths.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/6225dfb8e27d753c87feb751e974b36f7da9172a`
- Purpose: full TLS1.2 ClientHello-like corpus sample with heavy mutation.
- Important symbols/config: `03 03` prefix, realistic cipher-suite area, then malformed extension area including long zero runs and truncated hostname tail (`...ple.com`).
- Dependencies/integration: CH parse mode primary target.
- Risks/study notes: exercises transition correctness from handshake parsing into extension table under corruption.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/62571891215b4efc1ceab744ce59dd0b66ea6f73`
- Purpose: minimal 3-byte corpus seed.
- Important symbols/config: `00 01 00`.
- Dependencies/integration: early-termination path across all flags.
- Risks/study notes: catches unchecked reads when extension header is incomplete.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/6997fad603da245c0a4f645a4f86eb20d459c868`
- Purpose: baseline-derived but aggressively length-corrupted seed.
- Important symbols/config: `0x0076` length set to `0x00f3`, mixed embedded SNI bytes mid-stream, mutated signature list bytes.
- Dependencies/integration: raw parser deep bounds checks.
- Risks/study notes: strong probe for declared-length > remaining-buffer and cross-field contamination.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/71a3feeea029d82bba604f5bf87844d042471200`
- Purpose: very large mixed-mode CH seed (TLS/DTLS-like fragments combined).
- Important symbols/config: starts `03 01`, includes oversized length fields and repeated ext blocks with long padding.
- Dependencies/integration: stresses all parser entry modes, especially CH assumptions.
- Risks/study notes: useful for state-machine confusion and repeated-extensions handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/83ba81df90715055a39c8a2cb5a1115cf3e420cb`
- Purpose: maximal mixed-content mutation with multiple concatenated substructures.
- Important symbols/config: repeated ext chains, duplicated `example.com`/`ple.com` fragments, multiple high-value/invalid lengths.
- Dependencies/integration: broad corpus anchor for complex mutation paths.
- Risks/study notes: high chance to expose parser re-entry, duplicate-extension semantics, and long-buffer traversal bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/9c2ae6fa818cf0067ef0317db68e438af094a333`
- Purpose: compact DTLS-tagged noise sample.
- Important symbols/config: `fe fd` with repeated `0x01` bytes and trailing space.
- Dependencies/integration: fast-fail path testing for DTLS CH preconditions.
- Risks/study notes: validates strict structural checks and no pathological loop on repetitive bytes.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/9d517270135133ecc7a1928101281dc0ad7b9fc5`
- Purpose: medium-size malformed DTLS-style seed.
- Important symbols/config: starts `fe fd 00 2c...`; includes suspicious length/control fields and repeated `0xb4` bytes.
- Dependencies/integration: DTLS mode error-handling coverage.
- Risks/study notes: useful for integer edge cases in fragmented/offset-based parse logic.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/a5f38305c74f7fc47b4fb38524f5bbfce5c0af2a`
- Purpose: extension-list seed with unknown/high ext type and long zero tail.
- Important symbols/config: starts ext `0x00ea`, has `0x000a` len `0x0054`, later `0x001c` zero-length then heavy padding.
- Dependencies/integration: raw-mode parser stress on unknown extension IDs.
- Risks/study notes: checks whether unknown-type handling remains bounded and side-effect free.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/a979ef10cc6f6a36df6b8a323307ee3bb2e2db9c`
- Purpose: single-byte seed.
- Important symbols/config: only `0x2b`.
- Dependencies/integration: smallest nonzero input path.
- Risks/study notes: good for boundary checks where at least 2/4 bytes are required for headers.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/ab7f3f493dda3a9b38ecbe714b23a5362bf93b14`
- Purpose: short malformed frame with mixed plausible ext IDs.
- Important symbols/config: begins `fe 75`, has `0x0018/0x0019/0x001d`, then `0x0020 0x007f` and abrupt end.
- Dependencies/integration: probes parser tolerance to partially valid ext sequences.
- Risks/study notes: good for truncation mid-extension and malformed value-range handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/aef769458e4333dfdd8122717ffb23fe8d40ce86`
- Purpose: DTLS-like large seed variant in same family as `0f9d...`/`194b...`.
- Important symbols/config: `fe fd` header, long cipher-suite list, altered bytes in extension/signature areas.
- Dependencies/integration: DTLS ClientHello parser coverage.
- Risks/study notes: mutation around extension internals helps find per-extension decoder assumptions.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/b74607c2fadb9577ca3d93c4e21faa6473bf396c`
- Purpose: compact synthetic ClientHello-like seed.
- Important symbols/config: includes repeated `0x001d` and final `0x001c`; small body with atypical version/length bytes.
- Dependencies/integration: CH-mode logic under short buffers.
- Risks/study notes: useful for extension-offset computation when handshake framing is inconsistent.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/c34caab0c582dfbd4847146a2fe71f27f20fb3d6`
- Purpose: medium seed with formatted filler pattern.
- Important symbols/config: includes `%B%%%%` runs, ext-like tokens (`0x001e`, `0x0023`, `0x000b`), and unusual framing (`03 e7`, `03 e8`).
- Dependencies/integration: exercises parser with mixed human-readable filler and structured fields.
- Risks/study notes: tests parser’s ability to reject/skip corrupted values without misalignment.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/cdaa02eadf49f0727d207079bbb6ca95c6fc5784`
- Purpose: duplicated short block seed.
- Important symbols/config: two near-identical chunks containing `0x0023` and a trailing `0x0018`.
- Dependencies/integration: raw parser repeated-pattern behavior.
- Risks/study notes: useful for detecting duplicate-extension handling and deterministic error paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/d55e00a7fb24bad53d9302111440e4044fadaab8`
- Purpose: tiny seed focused on repeated ext headers.
- Important symbols/config: includes two `0x0017`/`0x0023` sequences with inconsistent lengths and abrupt terminator.
- Dependencies/integration: raw-mode extension-iterator edge coverage.
- Risks/study notes: good for loop termination and partial-header recovery checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/dcd1e97f17884d4f2cf9db0f218bc83d656db0d4`
- Purpose: another baseline-like structured extension list.
- Important symbols/config: very close to canonical chain; notable `0x000a` length is `0x0054` in this variant.
- Dependencies/integration: stability seed to keep common paths reachable during corpus minimization.
- Risks/study notes: compare against `079f...`/`09a5...` to isolate group-length sensitivity.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/e14d9e2f03124c9897a7f7a6ebd0eebf25f47961`
- Purpose: truncated TLS1.2 ClientHello-like sample.
- Important symbols/config: starts `03 03`; has partial ext/signature blocks and ends mid-structure.
- Dependencies/integration: CH parsing error paths.
- Risks/study notes: targeted for “valid prefix + abrupt EOF” behavior in extension extraction.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/e3757ea4b9a79d4213e4869ae193cd2736869b6c`
- Purpose: short high-entropy seed with minimal structure.
- Important symbols/config: `fe 6f 22 0b...` with abrupt transitions and tiny trailing bytes.
- Dependencies/integration: early parse/fail branches.
- Risks/study notes: good for checking no undefined behavior on nonconforming DTLS/TLS version fields.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/ebddaf7a8cacade3efebf287d9230dfb6d071dce`
- Purpose: baseline mutation with altered initial extension length.
- Important symbols/config: `0x0076` length set to `0x0045`; rest follows common ext chain and `example.com`.
- Dependencies/integration: raw extension parser depth tests.
- Risks/study notes: probes long-extension skipping and downstream alignment after large opaque payloads.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/f23b1af75a46269b07b07c6e2dd223f06455e275`
- Purpose: shortened baseline fragment ending mid-parse.
- Important symbols/config: starts like baseline but truncates around signature/extension transition; includes `0x0017`, `0x0023`, `0xff01` partial.
- Dependencies/integration: raw-mode incomplete-chain handling.
- Risks/study notes: strong for bounds checks where declared ext count/length exceeds available bytes.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/f37baa21d797a87ff7613d349cb3c71008439015`
- Purpose: tiny repetitive-byte corpus entry.
- Important symbols/config: pattern-heavy bytes (`0x06`, `0x92`) with almost no valid TLS structure.
- Dependencies/integration: fast reject path coverage.
- Risks/study notes: guards against accidental parser assumptions about minimum semantic validity.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/f84bb2e1414c011fd0fc2cd08503f709c7d90d77`
- Purpose: the most realistic full TLS1.2 ClientHello-like sample in this group.
- Important symbols/config: coherent handshake prefix, cipher-suite list, then common extension chain including SNI `example.com` and `0x001c`=`0x4000`.
- Dependencies/integration: CH-mode “near-valid” execution anchor.
- Risks/study notes: critical seed for deep-path coverage; mutations from this sample likely reach extension-specific decoders.

### FILE: `sources/security/gnutls/fuzz/gnutls_ext_raw_parse_fuzzer.in/fbe878c191d8a650783d99a24a0e993fabbc6b57`
- Purpose: short malformed ext-vector tail fragment.
- Important symbols/config: starts with `00 01 ff 00...`, includes `0x0016`, `0x003c`, `0x001c` repeated with abnormal lengths.
- Dependencies/integration: raw parser tail/fragment handling.
- Risks/study notes: good for testing behavior when input starts mid-extension rather than at vector boundary.

**Shared harness context (applies to all files):** each seed is fed to `gnutls_ext_raw_parse()` three times (`flags=0`, `GNUTLS_EXT_RAW_FLAG_TLS_CLIENT_HELLO`, `GNUTLS_EXT_RAW_FLAG_DTLS_CLIENT_HELLO`) with a no-op callback, so corpus value is primarily in parser robustness, bounds checks, and mode-specific framing logic.

