# Research: sources/security/gnutls/fuzz/gnutls_pkcs8_key_parser_fuzzer.in/23b8efa10aa2b7e0880e1a32a6cdf072ce06507f

Source group: `group-026567-a9c8f9956020`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `01767aef212c7e5eb0fa4d89eaa77433ab3fd77b`
- Purpose: PKCS#12-PBE encrypted PKCS#8 seed (likely `1.2.840.113549.1.12.1.1`); Notables: normal salt + `INTEGER 3` iteration and long ciphertext; Deps/Integration: ASN.1 DER + PKCS#8 decrypt dispatch in `gnutls_pkcs8_key_parser_fuzzer`; Risks/Study: baseline for off-by-one and decrypt-error-path coverage.

### `0f60f429bb410fd9eb6fe229ef66b5c707d343d3`
- Purpose: very large PBES2-style seed; Notables: visible `1.2.840.113549.1.5.13`, `...1.5.12`, and `1.2.840.10045.3.1.7` text inside payload; Deps/Integration: PBES2+PBKDF2+cipher param parsing and deep length walking; Risks/Study: stack/memory pressure and malformed nested OID handling.

### `12636d41aac0e164ebdafe649853db11af2163b7`
- Purpose: compact PBES2/PBKDF2 parameter block seed; Notables: nested algorithm identifiers and short encrypted blob; Deps/Integration: parameter parser before actual key decode; Risks/Study: good for minimum-size valid-ish envelopes.

### `145d4b2b12a920a68263b25e7d5d59d0a8bbf28f`
- Purpose: near-clone of the large PBES2 corpus item; Notables: small integer/byte flips in params and ciphertext; Deps/Integration: same deep parser path with altered branch behavior; Risks/Study: differential triage against `0f60...`.

### `14968f6a86b62c0a556b62d4b3f1ec9ee152495e`
- Purpose: PKCS#12-PBE seed close to `01767...`; Notables: iteration changed (`INTEGER 1`) and minor ciphertext edits; Deps/Integration: legacy PBE parameter decoding; Risks/Study: iteration edge behavior.

### `169b8637f31d927e64c540bb7ac73b0a184deb3b`
- Purpose: tiny PKCS#12-PBE (`...1.12.1.6`) parameter case; Notables: short salt, odd/negative-looking iteration byte, nearly empty data; Deps/Integration: low-length DER path; Risks/Study: integer sign/underflow handling.

### `20369b3ada89ef467d14c012c8e55b560f24bfcc`
- Purpose: minimal PBE-with-empty-fields testcase; Notables: zero-length salt and payload; Deps/Integration: decoder acceptance/rejection at boundary lengths; Risks/Study: null-pointer and zero-len memcpy defenses.

### `23b8efa10aa2b7e0880e1a32a6cdf072ce06507f`
- Purpose: medium PBES2/AES-like encrypted key seed; Notables: visible AES OID family and large trailing data; Deps/Integration: PBKDF2 + cipher setup + ciphertext unwrap path; Risks/Study: parser robustness on mixed binary/text OID segments.

### `23fafe009f44e958fb2834e255c4fcc30137ec5b`
- Purpose: tiny PKCS#12-PBE testcase; Notables: odd iteration value (`0x61`) with empty encrypted data; Deps/Integration: iteration parsing and reject path; Risks/Study: nonstandard iteration bounds.

### `252b902c44d810cdf4d7ff55512528c27a53720b`
- Purpose: malformed PBES2 wrapper; Notables: truncated/garbled OID and broken tail sequence; Deps/Integration: ASN.1 length and OID decoder; Risks/Study: premature EOF handling.

### `26bd4e777a49aea07808783d4bd6d6875cae067d`
- Purpose: PBES2/PBKDF2 corpus seed with medium payload; Notables: mostly structured header then noisy tail; Deps/Integration: KDF param extraction + decrypt setup; Risks/Study: malformed ciphertext block boundaries.

### `2962ce95986e161c60be2d296bbddefa0075ad14`
- Purpose: PKCS#12-PBE seed variant of `14968...`; Notables: small salt/ciphertext byte flips and altered interior tags; Deps/Integration: same legacy PBE branch; Risks/Study: subtle branch flips in decoder.

### `2a871e01cba97eb425f6b42440821e75ad61f069`
- Purpose: large PBES2 corpus variant; Notables: iteration bytes changed (`08 00`-like) with long shared blob; Deps/Integration: deep nested parser path; Risks/Study: iteration-size and cost-limit behavior.

### `2ad7ddba409ad6c92e18b049b9da5e438512c180`
- Purpose: PBES2/AES encrypted-key seed (mid-size); Notables: coherent KDF+cipher prefix and mutated ciphertext body; Deps/Integration: decrypt-capable parse flow; Risks/Study: post-decrypt sanity checks.

### `2ca044e6b9c6b5c68a0e159216d502c0fd5188d4`
- Purpose: another PBES2/AES sample with shorter body; Notables: parameter section looks intact, payload perturbed; Deps/Integration: parameter-to-cipher wiring; Risks/Study: key/IV length mismatch handling.

### `2f6de9f12b6e7a05466784068c1f3b8f1f03a769`
- Purpose: intentionally broken ASN.1 around PBE id `...1.5.3`; Notables: invalid tag/length placement and tiny payload; Deps/Integration: strict DER validation; Risks/Study: malformed constructed/primitive tag confusion.

### `30753812d4ba520bad25a0cb8b11bf72b8c33adc`
- Purpose: PKCS#12-PBE near-clone baseline; Notables: one-character changes in plaintext-looking region (`W5+` etc.); Deps/Integration: regression comparator for parser determinism; Risks/Study: mutation sensitivity.

### `30ada575f67cc648d1fcfb9c142c3ab3490a7db7`
- Purpose: short malformed PBE envelope; Notables: inconsistent lengths and abrupt end; Deps/Integration: early-stage DER walk; Risks/Study: bounds-check enforcement.

### `341c2c665a2d1e71797496713a7b40289ee5a707`
- Purpose: PBES2-like seed with unusual nested OIDs (`...2.7`-style); Notables: mixed zero/large integers and short extra octets; Deps/Integration: algorithm-id dispatch resilience; Risks/Study: unsupported-OID fallback path.

### `35edef122a6cacc3796989b07d2b20ef1ff08164`
- Purpose: duplicate family with `2ad7.../4876...`; Notables: tiny byte change in later payload; Deps/Integration: stable repro for near-identical corpus pair diffing; Risks/Study: branch-coverage deltas from 1-byte mutation.

### `48762d30a7e905cec11a1989f204a2b4ebc3e005`
- Purpose: same PBES2-family seed as `35edef...`; Notables: minute change in one counter/marker byte; Deps/Integration: deterministic parser behavior check; Risks/Study: useful for flaky crash minimization.

### `4b33790b8f739639aa8867f55245a5152889738a`
- Purpose: non-RSA (likely GOST) private-key structure seed; Notables: OIDs in `1.2.643.*` space and fixed-size key blob; Deps/Integration: alternative key algorithm parser path; Risks/Study: algorithm-routing correctness beyond PKCS#12/PBES2.

### `4b3a734760892f5f5e0d843c04b0bc068974c405`
- Purpose: malformed PKCS#12-PBE params; Notables: impossible length (`$`) and odd iteration (`0x0c`/`?`); Deps/Integration: DER length and integer parsing; Risks/Study: integer decode hardening.

### `4f2bd9017ef5a6dd60f9eb83d8a45eb46d738320`
- Purpose: PKCS#12-PBE (`...1.12.1.6`) long blob variant; Notables: legacy PBE id with full ciphertext; Deps/Integration: pkcs12 pbe-id dispatch table path; Risks/Study: unsupported/legacy algorithm acceptance policy.

### `502e897dd464ccc44b6d02d0826ac38a9f942f7f`
- Purpose: malformed PBES2 shell; Notables: nested `...1.5.12` then broken continuation and duplicated prefix; Deps/Integration: parser resync behavior; Risks/Study: malformed nested sequence recovery.

### `514e4d503c26e7583ff6ddecda121b39bd6afd86`
- Purpose: large PBES2/AES corpus seed; Notables: shared body with `23b8...` family plus small local edits; Deps/Integration: heavy decrypt-path fuzzing; Risks/Study: large-input performance and memory lifetime.

### `51ee29bf7c6e84a59db1762a9083501964fa9d04`
- Purpose: PBES2 variant with parameter corruption; Notables: one KDF field/tag looks replaced (`...01 10...`-style); Deps/Integration: KDF param validation branch; Risks/Study: reject path for malformed PBKDF2 params.

### `5952e649bd664ebe1a7142f645ab6a9007103ef3`
- Purpose: large PBES2 family seed (close to `145d...`); Notables: early parameter byte changed (`...00 03...`); Deps/Integration: same deep parser traversal; Risks/Study: differential behavior from tiny control-byte mutation.

### `5e56e574afbd5206b3f06dbfd94c5a1e6af93de1`
- Purpose: large PBES2/AES sample with many interior edits; Notables: shared framing but altered middle blocks; Deps/Integration: decrypt + post-decrypt parse error paths; Risks/Study: helps isolate which subtree is crash-triggering.

### `60e170cfe684a7933bd0ba06059f0bef953a4f19`
- Purpose: PBES2 seed with repeated ciphertext segment pattern; Notables: duplicated medium chunk inside encrypted data; Deps/Integration: long OCTET STRING handling; Risks/Study: dedup/copy logic stress.

### `676fd4e6c294ac33bd9a24bf0f775d64f6c38238`
- Purpose: very large PBES2 family variant; Notables: payload mostly same as `5952...` with scattered byte flips; Deps/Integration: wide parser coverage for same structural grammar; Risks/Study: mutation-based branch unlocking.

### `6b27464674c9db8da586e3b62962817403f303fd`
- Purpose: truncation seed; Notables: effectively just SEQUENCE prefix; Deps/Integration: top-level entrypoint robustness; Risks/Study: shortest-input crash guard.

### `7163d5b213dc54336c81a1c94b484c586bcafaaf`
- Purpose: PKCS#12-PBE-like blob with duplicated internal records; Notables: repeated chunks and embedded zero blocks; Deps/Integration: parser behavior on duplicated sub-structures; Risks/Study: state machine re-entry issues.

### `735d24eb8742f88d4174a79949f63dc970cec057`
- Purpose: large PBES2 seed containing explicit curve OID text; Notables: includes `1.2.840.10045.3.1.7` string in body; Deps/Integration: OID parser with mixed encoded/plain segments; Risks/Study: accidental text-as-DER confusion surfaces.

### `74cecfaafb5c0e8824a466d86646aa2d5c1dea2b`
- Purpose: PBES2 family near-clone; Notables: tiny arithmetic/data-byte drift in ciphertext region; Deps/Integration: deterministic regression sample; Risks/Study: isolate nondeterministic behavior.

### `77069a06018f180f044aae55c67398d8ba369976`
- Purpose: malformed short `...1.5` algorithm identifier sample; Notables: nested empty sequences and invalid tag ordering; Deps/Integration: generic AlgorithmIdentifier parser; Risks/Study: malformed constructed type handling.

### `793b3f75c35a9db3d038f4bfecb9909b5749c16c`
- Purpose: short malformed PBE seed (`...1.5.3`); Notables: abnormal integer (`0x0a`) and tiny payload; Deps/Integration: legacy PKCS#5 branch; Risks/Study: integer-bound checks and reject consistency.

### `83433abf2a6f9680f2d5a998872645d1f00bdad7`
- Purpose: PBES2 medium seed variant; Notables: one KDF integer altered (`...00` where `...01` expected); Deps/Integration: KDF setup validation; Risks/Study: weak/zero iteration handling.

### `83abfdeb1c7c9ec5c675b7195bd5cc84f5ffd7e6`
- Purpose: large PBES2/AES seed with injected zero run near tail; Notables: explicit long NUL block replacement in body; Deps/Integration: ciphertext length and downstream parsing robustness; Risks/Study: zeroized buffer edge cases.

### `867efd16288bdf0c805594455c6c8ca3f6cdf984`
- Purpose: PBES2 medium seed close to `9320...`; Notables: mostly identical framing with small payload perturbation; Deps/Integration: coverage of normal parse then decrypt failure; Risks/Study: comparative minimization pair.

### `87e260e33c325abce3611c8a03a67dc8bd8279fa`
- Purpose: large PBES2 family variant with in-band zero insertion; Notables: explicit zero block in middle and changed header integer (`08 08`-like); Deps/Integration: large-input + corrupted-field path; Risks/Study: parser desync under embedded zeros.

### `8884806aadafa1c12aa49956c3e67937a945d207`
- Purpose: malformed PBES2 header; Notables: weird tagged bytes (`$`, `?`) and corrupted tail OID bytes; Deps/Integration: strict DER/type validation; Risks/Study: tag-class confusion defense.

### `88d4acdaa7cfc9d986e92acc8ed9eacece464fbe`
- Purpose: PBES2-like seed with broken secondary OID block; Notables: nonsensical `0x30 0x14 0x0f...` subsection; Deps/Integration: nested sequence length checking; Risks/Study: malformed inner-sequence termination.

### `8c6784bfdbad69913ca5e378fda9a6431f3373bb`
- Purpose: tiny legacy PBE (`...1.12.1.6`) testcase; Notables: minimal length + 2-byte payload; Deps/Integration: shortest valid-ish legacy algorithm path; Risks/Study: edge acceptance boundary.

### `91d38c7f8b6fee2ca741d0c78022d210593c4996`
- Purpose: large PBES2 family item with altered KDF/cipher params; Notables: parameter lengths modified (`*`, `:`-like changes); Deps/Integration: PBKDF2 param decode robustness; Risks/Study: type/length mismatch error paths.

### `91d3e4913cc4e3c81e3c2276fa92168a39e75055`
- Purpose: compact malformed PBE sample; Notables: duplicated short octet strings and inconsistent integer bytes; Deps/Integration: tiny-structure parser branch; Risks/Study: duplicate field handling.

### `91ec5cd6967820d1680f7f6b4aa1048b34fc53c5`
- Purpose: PBES2 medium seed with many injected zeros and broken fields; Notables: long zero run in later section; Deps/Integration: malformed but deep-ish path traversal; Risks/Study: null-data and truncated subtree handling.

### `932018d39238ebd685a8f3e97ddaa2e9fad19141`
- Purpose: PBES2 medium canonical-ish variant; Notables: consistent framing and one mutated byte region; Deps/Integration: baseline for this family; Risks/Study: compare with `867e.../8343...` deltas.

### `93ccaf2d995717c6ba4028d1c16566a736a01d4d`
- Purpose: large PBES2 variant with iteration/control byte change (`0x20`-like); Notables: rest follows large shared corpus body; Deps/Integration: parameter sensitivity testing; Risks/Study: branch gating by one integer byte.

### `947c0abe46ef7c0d7ebb1272b72ff7f2bb83dde1`
- Purpose: large PBES2 variant similar to `93cc...`; Notables: another small control-byte mutation (`0x04`-like); Deps/Integration: same path, different reject points; Risks/Study: mutation-to-crash correlation.

### `96acc81b802a3211e97a7cde47a8092bc41aaa02`
- Purpose: ultra-truncated input; Notables: incomplete top-level bytes only; Deps/Integration: top-level ASN.1 sanity path; Risks/Study: immediate EOF handling.

### `99b8db005c9c36c75029d14e39791c5b74ea7bd0`
- Purpose: PKCS#12-PBE long blob variant; Notables: body mostly baseline with minor salt/ciphertext drift; Deps/Integration: legacy pbe-id path; Risks/Study: decrypt-then-fail branch stability.

### `99f8cdde23a21b959b04dbcff190bce3c2743649`
- Purpose: PKCS#12-PBE variant with duplicated prefix inside ciphertext; Notables: repeated `0x00 .. #..6` pattern and altered tail; Deps/Integration: large octet parsing with internal repeats; Risks/Study: nested-copy/length confusion.

### `9a6a4e53b0a0f2387b0c3216612713e40137e337`
- Purpose: minimal PKCS#12-PBE with zeroed salt and empty data; Notables: iteration = 1, huge zero block marker; Deps/Integration: legacy PBE boundary parser; Risks/Study: all-zero parameter handling.

### `9dfa459bb069fd719900aaa7c2674efedf10f9a6`
- Purpose: large PBES2 seed with injected zero blocks and altered counters; Notables: visible long NUL ranges in mid-body; Deps/Integration: long-input corrupted-parameter path; Risks/Study: heap lifetime and cleanup on partial parse.

### `9e1f0c4aa420412611e7516b091e4aa0366b42ea`
- Purpose: PBES2-like compact seed with unusual OID branch (`...2.11`-ish); Notables: altered inner algorithm ID; Deps/Integration: unsupported OID path routing; Risks/Study: graceful fail for unknown KDF/cipher ids.

### `9f3917bb8d320f848e3bc9ed1c88f6aa23cb9926`
- Purpose: PBES2 compact seed with malformed length/value fields; Notables: impossible integer/length mix (`...03 00 21 05...`); Deps/Integration: DER length parser stress; Risks/Study: integer overflow and bounds checks.

### `a2f6338e484ad1007a36dae9eb5d62b3ba85e261`
- Purpose: PKCS#12-PBE long seed with duplicated phrase fragments; Notables: repeated mid-block substrings and abrupt truncation tail; Deps/Integration: parser resilience to in-stream repetition; Risks/Study: state desynchronization.

### `a8c97f1c13d3567562b1896960115166b701a593`
- Purpose: very large, heavily duplicated PBES2 payload; Notables: multiple repeated chunks and stitched segments; Deps/Integration: extreme-size parser/decrypt setup path; Risks/Study: O(n²) behavior and memory blow-up risk.

### `aa30264dda3bce4357df898afb2a99f3badb82c3`
- Purpose: PBES2 medium seed variant of `2ad7...`; Notables: one altered integer field (`w`/`R` region); Deps/Integration: same KDF/cipher parsing path; Risks/Study: subtle integer mutation effects.

### `b01a3b9bea66a9689071f9bf63fb47071bcb0aa7`
- Purpose: tiny PKCS#12-PBE malformed seed; Notables: odd salt bytes and 1-byte encrypted payload; Deps/Integration: minimal legacy PBE path; Risks/Study: reject path for undersized ciphertext.

### `b1998fc16b8b288a572ec2b161be73682fd99729`
- Purpose: PKCS#12-PBE long variant with unusual iteration (`0x11`); Notables: otherwise baseline body; Deps/Integration: iteration parsing for larger small-int; Risks/Study: cost/loop boundary conditions.

### `b24d5d4a8193bdd98307a4963a05f6e0634909ec`
- Purpose: PBES2 medium sample with corrupted algorithm bytes (`+` in OID sequence); Notables: malformed inner algorithm identifier; Deps/Integration: OID decoder robustness; Risks/Study: unknown/invalid OID reject path.

### `b3ce5e21b98eb6c21b23b21040302ba11102fdf5`
- Purpose: PBES2 large seed with tampered cipher OID nibble (`...01*` style); Notables: single-byte mutation in algorithm selector; Deps/Integration: cipher dispatch validation; Risks/Study: wrong-cipher selection defense.

### `b7794cf538c2e34e75dd6b17cb84d72e0ba0993d`
- Purpose: PKCS#12-PBE long baseline variant; Notables: near-identical to `01767...` family with tiny ciphertext changes; Deps/Integration: regression anchor for legacy PBE branch; Risks/Study: consistency checks.

### `b7eae3320831d71d88c58c5f695cecf67412d02c`
- Purpose: PKCS#12-PBE long variant with local corruption around key bytes; Notables: altered mid fields (`...F�L...` / swapped bytes); Deps/Integration: deep legacy path; Risks/Study: malformed plaintext decode after decrypt attempt.

### `bc1d0c3c056c7c40d21a2558bad94bd673a2f1d8`
- Purpose: PBES2 large seed with altered length/tag near ciphertext start; Notables: `01 20`-like tweak and zero runs; Deps/Integration: OCTET STRING length enforcement; Risks/Study: oversized/undersized payload protection.

### `c150b1ee8402c6a3f1aa8b957b298ed8220decc9`
- Purpose: PBES2 large variant with multiple body corruptions; Notables: mutated bytes in KDF result/ciphertext and altered ASCII-like chunks; Deps/Integration: parse-through-corruption behavior; Risks/Study: cleanup safety after partial decode.

### `c17320b85939580c99fee2d78617ae45fe9037a0`
- Purpose: compact PBES2-like structured seed; Notables: nested integers include zeros and short algorithm subsection; Deps/Integration: parameter normalization path; Risks/Study: zero/empty field semantics.

### `c1eb093789afd8d65c333b0dd10e47cdb6466c37`
- Purpose: tiny PKCS#12-PBE testcase; Notables: odd iteration (`0x21`) + empty encrypted data; Deps/Integration: legacy PBE integer validation; Risks/Study: high small-int edge case.

### `c26b4d6ae940452b5a022731e30d8c14e83408be`
- Purpose: PKCS#12-PBE long variant with algorithm/ciphertext mutations; Notables: OID tail still `...1.12.1.1`, body changed (`#2` etc.); Deps/Integration: legacy decrypt setup path; Risks/Study: decrypt failure hardening.

### `c2cf384dff485c778b0d4bf480cde56f22b0c278`
- Purpose: non-PBES2 private-key algorithm seed (likely GOST set); Notables: `1.2.643.7...` style OIDs plus fixed 64-byte key blob; Deps/Integration: alternative key parser, not just encrypted-PKCS8; Risks/Study: multi-algorithm coverage.

### `c4bf6f95417fa701474f75756312b06e6eaa89ab`
- Purpose: PKCS#12-PBE long seed with embedded textual OID in ciphertext area; Notables: literal `1.2.840.113549.1.5.12` appears midstream; Deps/Integration: robust handling when random bytes resemble OID text; Risks/Study: false-positive parser transitions.

### `c4c7bf33d8158eb62abbdc5fe68ce529c82a0fdb`
- Purpose: PBES2 medium seed with slight header mutation (`&` vs `0` context); Notables: mostly canonical prefix then noisy data; Deps/Integration: normal parse then error in deeper stage; Risks/Study: branch comparison with `aa3026...`.

### `c81a771896c988dae82c47e0a60f0cb750742914`
- Purpose: minimal PKCS#12-PBE (`...1.12.1.3`) zero-heavy seed; Notables: all-zero salt area and 1-byte data; Deps/Integration: shortest RC2/3DES legacy id path; Risks/Study: zero-IV/salt guard rails.

### `cd39456de3dfba9c20878500c671c5b0328cfe25`
- Purpose: compact non-PBES2 key structure (GOST-like OIDs); Notables: small sequence ending with 33-byte key material; Deps/Integration: raw private key ASN.1 route; Risks/Study: key-length exactness checks.

### `cd3aba0fdcd2689ef4e03c0b5c367bcd3ea0310b`
- Purpose: malformed tiny `...1.12.1.6` case with impossible long length marker; Notables: huge length then almost no data; Deps/Integration: DER length-overrun protection; Risks/Study: integer overflow / allocation guard.

### `d1b4a5bc35e96fab2d8798e742a476d70db9f597`
- Purpose: PBES2 large family item with mid-body mutation; Notables: one local token changed near repeated block; Deps/Integration: same deep parse/decrypt path; Risks/Study: useful crash reproducer variant.

### `d331bb5ac066fe1867d9a09a2c78d4dccbcd601c`
- Purpose: PKCS#12-PBE long seed with broken sequence punctuation (`...1.12.1.6` then NUL); Notables: abnormal tag/zero insertion after OID; Deps/Integration: parser tolerance to malformed AlgorithmIdentifier; Risks/Study: tag-state corruption checks.

### `d42f86a87ebf0654d74a758caf8ab52469ada8c5`
- Purpose: very small malformed PKCS#12-PBE sample; Notables: short salt and invalid mixed integer layout; Deps/Integration: tiny-input DER parser path; Risks/Study: immediate reject path coverage.

### `d5fb7b1a0a72cf0c2ec63e890e8b783ee0c6d1e2`
- Purpose: short PBE seed with shuffled salt bytes; Notables: order-mangled octets and minimal ciphertext; Deps/Integration: parameter extraction robustness; Risks/Study: endian/order assumptions.

### `da59d34eacdf50a0019a457fb7c4916be48c99a5`
- Purpose: PBES2 seed with duplicated KDF/cipher preamble inside itself; Notables: repeated `...1.5.12`/AES-looking blocks and tampered integers; Deps/Integration: nested repetition + malformed subtree handling; Risks/Study: parser recursion/loop safety.

### `db4abbcf75dd55f4162034298d963c73b82f18d4`
- Purpose: PKCS#12-PBE long baseline variant; Notables: one subsection replaced by high-byte noise near salt tail; Deps/Integration: legacy pbe parse + decrypt failure path; Risks/Study: robustness against corrupted salt/iv params.

### `dbd0ef5257d76869ab26424a42a18a7dc24a7db8`
- Purpose: malformed PBES2 shell with wrong tags in parameter block; Notables: `0x30 00` where OCTET STRING/integer expected; Deps/Integration: strict parser conformance checks; Risks/Study: malformed-but-structured rejection.

### `dc93b57de6a13d4e54f3b2770a8b2eef148abc18`
- Purpose: large PBES2 family baseline-like sample; Notables: mostly canonical shared body; Deps/Integration: stable deep-coverage seed; Risks/Study: reference item for minimizing failures in this cluster.

### `e2184a7e3ea2947e384379ed1ddb6dccaa75573e`
- Purpose: PBES2 large sample with broad random corruption; Notables: many mutated bytes across KDF and ciphertext areas; Deps/Integration: broad negative testing of full pipeline; Risks/Study: good for discovering multi-site validation gaps.

### `e443a44ae266049bc4e61d08e3212b34a1ce8ea5`
- Purpose: PKCS#12-PBE long seed with corrupted OID byte (`...1.12.? .1`); Notables: one OID arc damaged while rest preserved; Deps/Integration: algorithm-id lookup fail path; Risks/Study: unknown OID handling without crash.

### `e52b8ca1ab0376631427a5373f869e7747658819`
- Purpose: PBES2 large seed with malformed algorithm-id length (`0x19`-like anomaly); Notables: altered algorithm OID segment and normal long body; Deps/Integration: algorithm parser strictness; Risks/Study: reject malformed OID length cleanly.

### `e577c8fd2f259c9bb1fbef31b5035b780e442a90`
- Purpose: PBES2 compact structured seed; Notables: short leading octet string, small integers, plausible nested layout; Deps/Integration: near-minimal structured PBES2 path; Risks/Study: baseline for “small but parseable” cases.

### `e57ab863c812d404540edadb273a6c93784b8464`
- Purpose: compact PBES2 variant with broken inner OID/value block; Notables: anomalous `0x30 0x14 0x0f...` fragment; Deps/Integration: inner-sequence validation path; Risks/Study: malformed nested algorithm parameters.

### `e5f40ce601b441ed4509d7e5090d479084bda667`
- Purpose: PBES2 medium seed with OID corruption (`... \t ` pattern); Notables: algorithm arc altered early; Deps/Integration: OID decode + fallback handling; Risks/Study: parser should fail fast, not mis-dispatch.

### `e62e5a99a863f9f89e37a1ff9d76246400ddbe43`
- Purpose: compact structured seed with many zero integers; Notables: explicit zeroed nested fields and short final blob; Deps/Integration: normalization of empty/zero params; Risks/Study: division-by-zero / invalid iteration guards.

### `ed4e40344a8e53ea347f563a676dfdc6ea824101`
- Purpose: tiny malformed PKCS#12-PBE entry; Notables: 6-byte salt-ish field and odd 3-byte integer; Deps/Integration: primitive integer and octet validation path; Risks/Study: non-canonical DER integer encoding.

### `f08a2beb03439ebb854ec3264c84c2c2fad0d0ef`
- Purpose: PBES2 medium seed with duplicated full header fragment in body; Notables: repeated `0T ... 0G ...` sequence; Deps/Integration: resilience to nested header-like bytes inside ciphertext; Risks/Study: parser must not resync incorrectly.

### `f571251e3265bd460b61f94c27a9e6c66836f38c`
- Purpose: truncated PBES2-looking sample ending mid-structure; Notables: altered OID arc and abrupt stop; Deps/Integration: EOF handling after partial nested parse; Risks/Study: cleanup of partially allocated parse state.

### `f7063dee93c9fc4f8619ccf7ef06f75c0675be75`
- Purpose: PBES2 medium seed with malformed tag in KDF subsection (`...5...`); Notables: single tag/length corruption early; Deps/Integration: strict tag-class/length checks; Risks/Study: malformed KDF block rejection.

### `f7e1377832d630e51268716b90d30839f3fc7759`
- Purpose: large PBES2 family sample similar to `514e...`; Notables: minor payload/counter differences; Deps/Integration: deep-path regression coverage; Risks/Study: compare with `23b8.../514e...` for mutation impact.

### `f897e74b2035a1cce4615bbcc662c4153772ff31`
- Purpose: PKCS#12-PBE long variant with several early-byte edits (`...H�H...W0...`); Notables: structure preserved, content perturbed; Deps/Integration: legacy PBE path robustness; Risks/Study: ensures parser not overfitted to one canonical sample.

### `fafa19522b9b6d652e5fbf2a8c40fec16e1e5f1e`
- Purpose: extremely large PBES2 seed with duplicated long subtrees; Notables: repeated massive chunks and local zero/counter mutations; Deps/Integration: maximal stress case for nested parse, memory, and decrypt setup; Risks/Study: high-value for OOM/timeouts and parser re-entry bugs.

### `fbafa6f3d47416fa939a6122cc555089c7a28b72`
- Purpose: PBES2 medium seed with zero-filled cipher-param block and OID distortion; Notables: KDF/cipher area partially zeroed and stray `H` byte in OID region; Deps/Integration: parse with semi-valid outer shell; Risks/Study: robustness to partially clobbered parameters.

### `fbda36af19a698494d1b714f556f8ecfdaeb2d93`
- Purpose: PKCS#12-PBE long variant with iteration/control tweak (`INTEGER 2`) and minor body changes; Notables: same family as `99b8.../b779...`; Deps/Integration: legacy PBE decrypt path; Risks/Study: small-iteration mutation coverage for regression triage.

