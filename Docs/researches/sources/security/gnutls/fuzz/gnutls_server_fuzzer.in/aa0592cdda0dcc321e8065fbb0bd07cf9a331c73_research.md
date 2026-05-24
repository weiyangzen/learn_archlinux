# Research: sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/aa0592cdda0dcc321e8065fbb0bd07cf9a331c73

Source group: `group-026589-710b5b6829bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8beeb46b3ddb2d407ddd9ce3a74765c0352047bf`
- **Purpose/deps/integration:** Massive TLS record-stream stress seed (`16/15 03 03` patterns), for GnuTLS server record parser/state machine.
- **Symbols/risks/study:** Repeated tiny records and malformed lengths likely test loop/fragment handling; risk of coverage skew toward record-layer churn.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8cc2d3b34331f444a32c19adc1638bf7761c6b2a`
- **Purpose/deps/integration:** Structured ClientHello-like seed with long ASCII-padded cert-like body; exercises handshake + cert parsing.
- **Symbols/risks/study:** Notable strings: `1.3.132.0.33`, `NONE`, `yyyy...`; likely targets ECC/OID/X.509 field decoding and length handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8d98d283d8889c62afe0bdc5488f3914dbcb1cbe`
- **Purpose/deps/integration:** Valid-ish handshake header followed by many short TLS records; pushes state transitions.
- **Symbols/risks/study:** Cipher/extension blocks plus repeated `16 03 01` records; useful for reassembly and per-record state reset bugs.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8dc9927297dc363f7858864279aba3d2e7f1abea`
- **Purpose/deps/integration:** TLS1.0 ClientHello variant with duplicate/odd extension blocks.
- **Symbols/risks/study:** Reused random/session fragments; likely checks extension parser robustness under partial duplication.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8dd2a6407311bacdacf8308101845603e2b1ed50`
- **Purpose/deps/integration:** Very short ClientHello path seed.
- **Symbols/risks/study:** Minimal ciphers/extensions (`test`-style template); good for boundary conditions at handshake minimum sizes.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8e06b88277e9681f4021e1aeec53da1508453382`
- **Purpose/deps/integration:** Record-layer seed dominated by repeated alerts/CCS-like tiny packets.
- **Symbols/risks/study:** Repeated `15 03 03 00 05` style chunks; targets alert handling loops and parser recovery.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8e301840e80cc852274de8d1e652c126605c63b7`
- **Purpose/deps/integration:** ClientHello plus duplicated long cert-like payloads.
- **Symbols/risks/study:** OID text `1.3.14.3.2.14`, repeated `I...` blobs; likely probes parser behavior on repeated subject/signature material.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8e3df0556be54cfda0c27453520f1a5114e7f632`
- **Purpose/deps/integration:** Two concatenated ClientHello-style segments with oversized ASCII bodies.
- **Symbols/risks/study:** Strings like `30dba13f...`, repeated cert-like chunks and null runs; targets multi-handshake desync.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8e570bbd1786cd57807cca862f97dd21684e00b4`
- **Purpose/deps/integration:** TLS1.2-ish ClientHello with odd signature-algorithm lists.
- **Symbols/risks/study:** Dense algo bytes and malformed extension sizes; useful for sigalgs negotiation parser hardening.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8e5c90a515bc4269c8ae67b71210992cc513401a`
- **Purpose/deps/integration:** Long chain of short records after a ClientHello.
- **Symbols/risks/study:** Many tiny record payloads with repeated type/version combos; checks fragmented handshake message handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8e8c1860e46e759dbfd748e8b5c6d9f1fc9f9b43`
- **Purpose/deps/integration:** Alert-heavy micro-seed.
- **Symbols/risks/study:** Repetitive `15 03 03 00 05` units and truncated tail; good for EOF/error-path consistency.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8efb5269606348b657c5bfac9b07676b7d62b06e`
- **Purpose/deps/integration:** ClientHello with cert-like material and long `K...` mutation run.
- **Symbols/risks/study:** Overlong contiguous chars and partially structured hash strings; likely length-field and ASN.1 stress.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/8f24644c89124a1bab4504b929e08c9cc74af967`
- **Purpose/deps/integration:** ClientHello variant with altered cipher list and extension bytes.
- **Symbols/risks/study:** Includes long repeated `0x02` style extension data; probes extension vector bounds.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/90091ac8639f91ed2e041cc7d658e0a0589c0324`
- **Purpose/deps/integration:** ASCII-heavy CH/cert seed including private-key labels.
- **Symbols/risks/study:** `DSAPrivateKey`, `2.5.29.19`, huge `w/H` blocks; targets key/cert parser confusion and OID handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9031fbca0fb9da65aca5e2423604341682d9d82a`
- **Purpose/deps/integration:** CH template with large filler fields (`U/C/;` runs).
- **Symbols/risks/study:** Likely crafted for certificate DN/string-type decoder and large contiguous printable fields.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/91309ecd933f81b4ea588f4ee7f134b263368479`
- **Purpose/deps/integration:** CH template using alphabetic mutation runs (`o/g/G/w`).
- **Symbols/risks/study:** OID-like text `013..95.3.3.29`; appears aimed at malformed OID and name-string parsing paths.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/91bb3e74fa4244947b37a60dab7bae553b215dce`
- **Purpose/deps/integration:** TLS1.2 ClientHello with unusual extension ordering/lengths.
- **Symbols/risks/study:** Mixed small and structured ext blocks; good for parser permutation coverage.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/91cf1d7baddcde29f323fb536d89137370fcb6e7`
- **Purpose/deps/integration:** Multi-message seed combining CH variants, alerts, and textual markers.
- **Symbols/risks/study:** `test`, `localhost`, `HEAD`, heavy backslash/repeat patterns; high-value for state-machine desynchronization.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/924cfe3a71abc702e7d011420acf71dc87ea8b92`
- **Purpose/deps/integration:** Minimal CH-like frame with short extensions.
- **Symbols/risks/study:** Compact and mostly zero-padded; boundary coverage for short vectors/empty fields.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9250d30444c488e0c23cc891f9a8c7385ff1d704`
- **Purpose/deps/integration:** Realistic TLS1.3-style CH with key_share and SNI (`localhost`).
- **Symbols/risks/study:** Strong seed for modern path coverage; includes cert/key_share bytes and post-CH application records.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/93529a81e1913736e10debb6a9fcb6fc38fdb8c3`
- **Purpose/deps/integration:** CH + long cert-body mutation with repeated numeric/char slabs.
- **Symbols/risks/study:** Mix of hashes and large literal runs (`2`, `U`, `C`); targets cert-field length/type confusion.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/937555916573158c5b2b7ea404ed7cad9f14009b`
- **Purpose/deps/integration:** CH template with duplicated key/cert token fragments.
- **Symbols/risks/study:** Repeats around `992ac...` and `f357cd...`; likely explores duplicate-field parsing and overwrite behavior.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/937c18f2c626f0bed4206ce9cc27228649d9d612`
- **Purpose/deps/integration:** Extremely short cipher-list/record-only seed.
- **Symbols/risks/study:** Primarily encoded suite IDs; good for early-dispatch and short-read checks.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/937ec088d6b27daae595b8225b817ae15eec2a47`
- **Purpose/deps/integration:** Very dense multi-CH cipher-suite mutation corpus sample.
- **Symbols/risks/study:** Repeated TLS1.3 suites, `HEAD`, `test`, mixed record types; high risk/coverage seed for parser recursion and state churn.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/938ccebf021b20d1d5c68d93a7e9d72a74b24a6a`
- **Purpose/deps/integration:** Near-real TLS1.3 CH with altered protocol labels (`VERS-TLS2.`).
- **Symbols/risks/study:** Good protocol-version string mutation target; exercises extension value validation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9420dd91fd6d61504d7839a38bfe3f05de0d5d89`
- **Purpose/deps/integration:** Tiny malformed TLS record sequence.
- **Symbols/risks/study:** Abnormal `03 34` record version and tiny fragments; valuable for unknown-version handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/94e23e423645b853d5d204067b4e93ea6f6ef766`
- **Purpose/deps/integration:** Micro-seed with TLS1.3-like preface and abrupt truncation.
- **Symbols/risks/study:** Tests short packet/error cleanup paths.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/95446c493db65751768499c7a4866e42e5f4932f`
- **Purpose/deps/integration:** CH/cert seed with ECC OID text and hash-like fields.
- **Symbols/risks/study:** `1.3.132.0.33`, `NONE`, long zero runs; cert parser robustness for textual OID/field mixtures.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9569f77d860f078d8161ba11901b936486b2d283`
- **Purpose/deps/integration:** Corrupted numeric-boundary CH seed (`73709551614...`) with noisy cert text.
- **Symbols/risks/study:** Mixed `NORM/NORH` tokens and malformed numbers; likely integer parsing overflow/underflow probe.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/963d3f0750297024822b13a6952ebd3b1b03195b`
- **Purpose/deps/integration:** Small TLS1.0 CH with altered hostname token (`tfst`).
- **Symbols/risks/study:** Good for SNI/text path and minor-field mutation checks.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9679829b125e3d1481bd3bd287fbdc5ad04b101d`
- **Purpose/deps/integration:** CH seed embedding many `DSAPrivateKey` fragments.
- **Symbols/risks/study:** Targets cert/private-key string parsing and repeated token dedup/overflow behavior.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/968d9f7d5bf7e11e205dedf844a771f185c777a0`
- **Purpose/deps/integration:** Ultra-short binary fragment.
- **Symbols/risks/study:** Decoder sanity test for random/no-header input.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/96a8544d9070e94a7b5a52b0f7799c22661d4575`
- **Purpose/deps/integration:** Short malformed handshake records with odd version bytes.
- **Symbols/risks/study:** Useful for parser dispatch on uncommon record versions and partial handshake headers.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/96c740cb445cb8e310d379fc5534899d33d911ee`
- **Purpose/deps/integration:** Sequence of tiny alert/handshake records plus one ECDH-like payload.
- **Symbols/risks/study:** Repeated short alerts + one larger payload can expose state reset assumptions.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/96e88c6539e937f868152998ba46a8decab25bf6`
- **Purpose/deps/integration:** ClientHello with unusual cipher set and compact extension list.
- **Symbols/risks/study:** Good seed for negotiation path differences and sparse extension handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/973b3ff541825e5cd80c2f36009d5ddfed8ddefa`
- **Purpose/deps/integration:** TLS1.3 CH with mostly realistic structure.
- **Symbols/risks/study:** Good baseline seed; mild corruption in cipher suite list and extension ordering.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/97bcb80165965cbe5b4ed036bf26be309c83e9d8`
- **Purpose/deps/integration:** TLS1.0 CH with numeric-string-heavy padding.
- **Symbols/risks/study:** Partial EC key_share-like payload; checks ASN.1/EC parser on zero-filled blobs.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9829e6ac7dc8461e054ae8dbecf0f5f83655b1e4`
- **Purpose/deps/integration:** Minimal dual-record seed with almost empty payload.
- **Symbols/risks/study:** Boundary test for smallest record/handshake combinations.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/98b43a1f7204c89944c8012325ddd286c500d48c`
- **Purpose/deps/integration:** CH + multiple app/handshake fragments with repeated `L` payloads.
- **Symbols/risks/study:** Repeated post-handshake records useful for record-fragment and renegotiation edge paths.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/99a0a501db0674810eec892a4bd6855f826b5076`
- **Purpose/deps/integration:** CH with negative-like numeric field and long `f...` runs.
- **Symbols/risks/study:** Integer-boundary and oversized string patterns; likely targets length/offset arithmetic safety.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/99ae03d785473cfc9ebb3fe5c562b1e0495a48ec`
- **Purpose/deps/integration:** TLS CH with short EC payload and trailing mixed headers.
- **Symbols/risks/study:** Mixed structured/unstructured tail may expose parser resync bugs.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/99c2afa56328878e9168298f8504bf5307e103aa`
- **Purpose/deps/integration:** CH variant with corrupted certificate-like payload and `BBBB...`.
- **Symbols/risks/study:** Good for X.509 decoder hardening under malformed ECDSA structures.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9a093e7ab7920e905aa08b7499d7ae826fb4ea81`
- **Purpose/deps/integration:** Tiny malformed record with odd version and short extensions.
- **Symbols/risks/study:** Record-version dispatch and tiny-length guards.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9a127d06a80b9c9568ce1a76f0b3ca5ad386e435`
- **Purpose/deps/integration:** Very short alert/handshake fragment.
- **Symbols/risks/study:** EOF and fixed-header parsing checks.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9a1c0b889505e0223b13e5f4ad972fc00c166df7`
- **Purpose/deps/integration:** CH variant with modified suite order and extension flags.
- **Symbols/risks/study:** Sparse extension vectors and mixed protocol bytes target negotiation edge cases.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9a396fd0ce7e948e49041313441f82c99d54e369`
- **Purpose/deps/integration:** Tiny seed with `NULL` token and malformed handshake framing.
- **Symbols/risks/study:** Likely crafted for cipher-name/string parsing and invalid-length handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9a785aa2e18f8a3cb4be5b12d445b2a9ea2977d5`
- **Purpose/deps/integration:** Single short alert record.
- **Symbols/risks/study:** Ensures alert-only inputs don’t crash state machine.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9b10fa1240bd8c8bc1f2062b3438c37b9158a736`
- **Purpose/deps/integration:** CH/cert seed with `NORM`/`universalString` textual injections.
- **Symbols/risks/study:** Targets ASN.1 string-type and DN attribute decoding paths.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9b89788e47befb73d63e9713e05efbc44a7ade66`
- **Purpose/deps/integration:** TLS CH + ECDH payload + large trailing malformed record.
- **Symbols/risks/study:** Good for transitioning from valid handshake to corrupted continuation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9c12cf78c8fd0a2d9bfb4f3f87131b0d4330228f`
- **Purpose/deps/integration:** CH with huge zero body and `printableString` marker.
- **Symbols/risks/study:** String-type plus long padding stresses ASN.1 length and memory handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9c40244a92af2353c35a8cd467000c52d0d02b40`
- **Purpose/deps/integration:** CH + multiple chained mini-handshake records (`z,d,...`).
- **Symbols/risks/study:** Repetition with subtle byte diffs helps find parser state leakage.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9cba91c4df72386f402a201fea660f95b1f9b9e1`
- **Purpose/deps/integration:** Large CH/cert body with boundary numeric `18446744073709551615`.
- **Symbols/risks/study:** Good integer-overflow sentinel plus massive repeated blocks (`M/d/u`).

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9dac9bd5c3e392445ec3f330285745e9d7451bb8`
- **Purpose/deps/integration:** TLS CH fragment with truncated continuation.
- **Symbols/risks/study:** Abrupt cutoff in extension/cipher parsing path; valuable crash triage seed.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9f3972d3c4840cf59b94e4547b70f0cbb57ccf09`
- **Purpose/deps/integration:** CH/cert seed using long `A...` runs inside hash-like fields.
- **Symbols/risks/study:** Mutation of cert signature/serial-like bytes; potential ASN.1 decoder stress.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9fb1999e186969d7c5bf810664e64bcf971b5102`
- **Purpose/deps/integration:** CH template with long lexical mutation payloads and duplicated headers.
- **Symbols/risks/study:** Re-embedded CH bytes mid-payload can trigger parser desync/reparse behavior.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/9fbad2794cac43a526e771577f5bd84614892440`
- **Purpose/deps/integration:** Dense multi-record cipher-suite mutation with textual `HEAD`.
- **Symbols/risks/study:** Excellent state-machine stress: repeated suite vectors, record interleaving, and corrupted labels.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a012d49749b3203bbaae64744bd318814b9526ec`
- **Purpose/deps/integration:** Composite CH/alert/record corpus with deep repetition.
- **Symbols/risks/study:** Heavy duplicated blocks and long structured tails; useful for persistence and resumption edge logic.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a06888d16eed492f3029cca24313282fc7b84bb8`
- **Purpose/deps/integration:** Boundary-value CH (`18446744073709551615`) with long `u/B` fill.
- **Symbols/risks/study:** Primarily integer and oversized field stress for cert parsing.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a0c78112deb49cc5b8fad9ba59e7023aa6cbf8de`
- **Purpose/deps/integration:** Short CH with altered extension vectors and small tail.
- **Symbols/risks/study:** Good for extension parser under short/zeroed lists.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a0d9e783d46acfd7452db7d870ac902f5b40d0c4`
- **Purpose/deps/integration:** CH with appended corrupted short record (`BBB...`).
- **Symbols/risks/study:** Valid-to-invalid transition checks cleanup/error propagation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a10c1dbc29000e36c89c34b7cf271e9608c31183`
- **Purpose/deps/integration:** CH with huge zero-filled handshake payload.
- **Symbols/risks/study:** Large contiguous zero area probes allocation/pathological scan behavior.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a1a37ff5020144604673648d65a6cab375add2dc`
- **Purpose/deps/integration:** Numeric-boundary CH with repeated extension-value bytes.
- **Symbols/risks/study:** `18446744073709551615` motif and repeated `0x1d` style lists; integer + list-size robustness.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a1a5c69770c6f2b91a5e78a5865e592c0c82a3be`
- **Purpose/deps/integration:** CH with absurdly long repeated cipher/record IDs.
- **Symbols/risks/study:** Massive suite vector repetition can expose O(n²) behavior and bounds bugs.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a1a6fbd7d7940ad43632bff5478f39b94de97ce2`
- **Purpose/deps/integration:** CH variant with modified cipher IDs and reduced extension payload.
- **Symbols/risks/study:** Good delta seed versus common baseline CH templates.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a1b79ef879d9eacce6d08d82e6a058580a44cd9f`
- **Purpose/deps/integration:** Minimal malformed record.
- **Symbols/risks/study:** Header-only robustness check.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a1e12a6767b59623e0510e770eca9defb497b2ea`
- **Purpose/deps/integration:** Tiny CH-like zeroed payload seed.
- **Symbols/risks/study:** Empty-value and minimal-length extension behavior.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a1ef28472d3dbf5f5104ecb2fde52b2e35fe8d38`
- **Purpose/deps/integration:** CH with post-handshake short records and altered SNI.
- **Symbols/risks/study:** `tfst`, multiple tiny follow-ups; good for parser continuation logic.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a21a59c2acb8af99b02e6b036a69bba367f7b654`
- **Purpose/deps/integration:** Byte-by-byte exploded handshake template (many 1-byte records).
- **Symbols/risks/study:** Excellent for per-byte state progress, but may over-index on pathological fragmentation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a2a436b36aa9232cc5f93610fcab077276a5c377`
- **Purpose/deps/integration:** Complex CH + repeated cert verify fragments and `BBBB/lo:` text.
- **Symbols/risks/study:** Multi-stage interleaving stresses cert verify and app-record transitions.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a316e32c44b703e56b6d88ce3471d81c6334a0ab`
- **Purpose/deps/integration:** Short nonstandard binary frame.
- **Symbols/risks/study:** Good for unknown-content rejection paths.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a33bde27de361a1d7a1e81fd372c6c36213686de`
- **Purpose/deps/integration:** Large mixed TLS1.3 + TLS1.0 composite with duplicated sections.
- **Symbols/risks/study:** Contains long cert blobs and repeated handshake restart; high-value for parser resync.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a35841b58a668bdbb3d82855c0da5b6a20ec6325`
- **Purpose/deps/integration:** Short malformed CH with punctuation mutations.
- **Symbols/risks/study:** Minimal but good for lexer/number field rejection.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a3d3fdf1d2312edc426dc348d5395681007a2401`
- **Purpose/deps/integration:** CH/cert seed with heavy `NORM` token corruption.
- **Symbols/risks/study:** Targets cert textual type interpretation and parser resilience to injected control chars.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a3d4d3dcc7e20c5825625c6e62457046190c66db`
- **Purpose/deps/integration:** Tiny malformed record with odd version `03 00`/`03 29`.
- **Symbols/risks/study:** Record layer unknown-version and short-length test.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a3e81c4b0ed0485e718cbbeb9858ffad73329e6b`
- **Purpose/deps/integration:** Near-valid TLS1.3 CH baseline with small suite mutation.
- **Symbols/risks/study:** Keeps realistic structure for deep-path reachability.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a4280486d0831cabb7bd4c2a84c81594c29316ec`
- **Purpose/deps/integration:** Lexical mutation CH (`o/g/W/X` runs) with long filler.
- **Symbols/risks/study:** Good for cert string parser and oversized text blobs.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a43c15bec43163064d7c6fd22959e65a6135f16b`
- **Purpose/deps/integration:** CH seed embedding cert OID/hash-like substrings and `loca` tags.
- **Symbols/risks/study:** Likely SNI/cert-field crossover test (hostname-like + cert-like content).

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a4572ec25a37e02be6d58311ae6e5c09ff0cbc91`
- **Purpose/deps/integration:** Byte-sliced handshake template with record-by-record 1-byte payloads.
- **Symbols/risks/study:** Similar to `a21a...`; useful for finite-state edge exploration.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a45ff4b39ac104d6df198befd54fb3fa3a977838`
- **Purpose/deps/integration:** Boundary-value CH with huge `u/h` filler and duplicated hash blocks.
- **Symbols/risks/study:** Integer limits + large mutable string regions for memory/path stress.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a4f931fe547a27e62d08f8c754495e63e036f644`
- **Purpose/deps/integration:** TLS1.0 CH with oversized certificate blob containing long zeros.
- **Symbols/risks/study:** Tests cert decode with sparse meaningful bytes and large null padding.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a51268f09cc83a4e02836206d836f79f111d0134`
- **Purpose/deps/integration:** Boundary CH with very large repeated alphabetic payload.
- **Symbols/risks/study:** Focus on parser throughput and allocation behavior under giant text vectors.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a51c687f387c60d8a455f29a264640c6f082ff32`
- **Purpose/deps/integration:** Rich ClientHello with extensive extension and random bytes.
- **Symbols/risks/study:** High-entropy extension payloads likely target deep extension decoding paths.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a61f96f4a94fb831f1c3667737161d8901d8b5fe`
- **Purpose/deps/integration:** Semi-structured CH with many zeros and mixed extension blocks.
- **Symbols/risks/study:** Good for mixed valid/invalid ext decoding and null-heavy field handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a66fd8177442ae960cee14e0ae064b92ceb65c2a`
- **Purpose/deps/integration:** Small CH variant with typoed SNI (`tI�t`).
- **Symbols/risks/study:** Text decoding and non-ASCII handling in name paths.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a69a8fb7eab2213297c7d1fcf857ee63d1e2da67`
- **Purpose/deps/integration:** Compact CH/extension vector with malformed `+` extension bytes.
- **Symbols/risks/study:** Short extension parsing edge case.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a6b78e07e416104c9ff4af64cdfbfc0482739d0d`
- **Purpose/deps/integration:** CH baseline with signature-alg list tweaks and short trailer.
- **Symbols/risks/study:** Good for algorithm-negotiation parser under subtle mutation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a6f78b2657fdc06c0dd573eb3d41253e99dcafea`
- **Purpose/deps/integration:** Small CH + tiny post-CH record.
- **Symbols/risks/study:** Useful for transition from handshake to abrupt termination.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a72d674d8fed5df613b830b5f088a745a3464350`
- **Purpose/deps/integration:** Short CH seed variant (numeric SNI `4644`).
- **Symbols/risks/study:** SNI lexical edge plus tiny extension list.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a762e5700c3d9aa3c819fbf4835bdfa5523d94d9`
- **Purpose/deps/integration:** Highly repetitive nonstandard binary block with repeated `V` markers.
- **Symbols/risks/study:** Likely targets allocator/loop behavior on repetitive control bytes.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a774de6e5e25a62a3064a521d73ca0d81c0b2210`
- **Purpose/deps/integration:** CH template with duplicated cert/hash strings and partial truncation.
- **Symbols/risks/study:** Repeated `p018...` chunks likely stress cert-field concatenation logic.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a78403ce37531b309159cee32af375843dcf442d`
- **Purpose/deps/integration:** TLS1.2 CH with compact cipher list and malformed ext tail.
- **Symbols/risks/study:** Includes `localhost`; useful for SNI path and ext-length error handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a792d3ecfa028c20db3032c5135c4d503c661866`
- **Purpose/deps/integration:** CH with nearly-empty EC payload (`A^4` mostly zero).
- **Symbols/risks/study:** Tests parser against degenerate public-key blobs.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a8ad93cd9a02bd1c66e3f2b80156e22e8315ccd7`
- **Purpose/deps/integration:** TLS1.3 preface + repeated alert records.
- **Symbols/risks/study:** Length/value mutation in tiny records and odd final chunk.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a8ff9a092272b8d3bbb630c5d1a412e4b481b501`
- **Purpose/deps/integration:** CH with `loca`/OID/cert hash fields and altered hex segments.
- **Symbols/risks/study:** Certificate extension OID path and hostname-adjacent string parsing.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a98f80454ff4aa31588f4d719d326c4068f7149a`
- **Purpose/deps/integration:** Realistic TLS1.3 CH with SNI and key_share plus app-data tail.
- **Symbols/risks/study:** Strong baseline for deep handshake path, with slight field corruptions.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a99ec6e68d563c331b33a5294f32c49a7c2656b0`
- **Purpose/deps/integration:** Short CH with zeroed key-share payload.
- **Symbols/risks/study:** Targets public-key length/content validation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a9aee8944d8e988d817c5b28de30a6c49e6b4818`
- **Purpose/deps/integration:** Cipher-suite vector repetition stress sample.
- **Symbols/risks/study:** Extremely long repeated suite IDs (`0x01??`) and trailing `V` run; useful for list-bound checks.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/a9da8edaa04c84686df57c96a801f3162fe4de6f`
- **Purpose/deps/integration:** CH with duplicated inner CH and lexical mutation payload.
- **Symbols/risks/study:** Parser resync and nested-message confusion test.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/aa0052f03175fafc6ec6dfc23fbb9b2e5c31dfb2`
- **Purpose/deps/integration:** CH/cert seed with huge integer marker and repeated cert chars.
- **Symbols/risks/study:** `18446744073709551615` and large `J/C/2` runs suggest integer and ASN.1 length fuzzing.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/aa0592cdda0dcc321e8065fbb0bd07cf9a331c73`
- **Purpose/deps/integration:** TLS1.3 CH with altered extension bytes and key-share.
- **Symbols/risks/study:** Slightly malformed extension flags; good for tolerant vs strict parsing behavior.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/aa66ec91725fb2725e1fd93f51509fe701f62519`
- **Purpose/deps/integration:** Extremely large multi-record corruption corpus seed with many repeated blocks.
- **Symbols/risks/study:** Contains pseudo-headers (`RUT`, `XTXXX`) and massive binary noise; high crash potential, may dominate fuzz energy.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/aa9aaa6a29f1b4708146e848abbd3d6fe3470204`
- **Purpose/deps/integration:** CH/cert-like payload with repeated tokens and large numeric blobs.
- **Symbols/risks/study:** Mix of `E/k/F` runs and large zeros; likely targets cert parser branch explosion.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/aaf663765e33e26e5e361c2ce96cf60304285b93`
- **Purpose/deps/integration:** CH with duplicated hash/key substrings and malformed separators.
- **Symbols/risks/study:** Repetition with small character mutations ideal for differential parser behavior.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ab1c2830de3bfcc93e47116bba5d4ec594128803`
- **Purpose/deps/integration:** CH/cert filler using large `R/C/J` runs.
- **Symbols/risks/study:** Emphasizes oversized printable fields and empty tails.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ab24061c98de7903d76bd4d12b0b0568ef223a29`
- **Purpose/deps/integration:** Tiny malformed record variant of short `03 00` seed family.
- **Symbols/risks/study:** Useful for record header validation coverage.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ab872d0752b5568e2f72069bea438ecf770d5db0`
- **Purpose/deps/integration:** Minimal binary fragment seed.
- **Symbols/risks/study:** Pure robustness/early reject path.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ac09ef5e60227a840ef98d6abf46d7be089f58d6`
- **Purpose/deps/integration:** CH with altered ciphers/ext plus lexical tail (`oooo...`).
- **Symbols/risks/study:** Mixed structured/unstructured tail helps detect parser boundary mistakes.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ac3c99e10957074fbe6d988115ccb94f3372579b`
- **Purpose/deps/integration:** Very short random seed.
- **Symbols/risks/study:** Ensures no assumptions about minimum TLS framing.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ac779be195785f1e3ef5e76f45eb9da5b3429816`
- **Purpose/deps/integration:** CH + several server-record fragments (certificate/app-data-like).
- **Symbols/risks/study:** Good for mid-handshake parsing after client input, including cert chain fragment handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ac7b00e7ba07eea77fd1da662cf5ce44e5c96164`
- **Purpose/deps/integration:** CH with huge lexical mutation body and embedded TLS1.3 preface fragment.
- **Symbols/risks/study:** Combines cert-text corruption and nested record injection; strong desync seed.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/acac93bf8ced37b3e08a28c68a464a7273c1f816`
- **Purpose/deps/integration:** CH/cert filler with long `J/E/T` runs and sparse structure.
- **Symbols/risks/study:** Targets long printable fields and parser performance under repetitive text.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/acb602d6425a9712d8e339bbc4f36356608b4ee9`
- **Purpose/deps/integration:** Tiny malformed handshake with odd extension bytes.
- **Symbols/risks/study:** Boundary test for very small record + short extension combos.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ad55fb1270b7a51e61f79e7a59568649b3349600`
- **Purpose/deps/integration:** Byte-sliced CH template including partial post-CH server records.
- **Symbols/risks/study:** Long 1-byte record stream with occasional realistic chunks; high state-machine coverage.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/add1646e66bfcbbc636c86ce7d3ca3b6e39466e3`
- **Purpose/deps/integration:** CH with repeated large `E/Q` text and huge zero padding.
- **Symbols/risks/study:** Stresses cert parser and memory usage with large mostly-printable content.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ae03dce7a9e49b23bae2ba9adbe93ed91f8e7184`
- **Purpose/deps/integration:** Tiny malformed record with odd version nibble.
- **Symbols/risks/study:** Unknown-version and tiny payload validation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ae09eee7c432a63d4e4169212f6e0e9e4924c767`
- **Purpose/deps/integration:** CH plus repeated inner CH and OID-like text (`1.2.840.113549.1.1.11`).
- **Symbols/risks/study:** Likely cert-signature algorithm parser target with nested-message confusion.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ae7a80d0a6837fff7ed49b5c911a5a07901ae665`
- **Purpose/deps/integration:** Short CH with partial extension vectors and truncated end.
- **Symbols/risks/study:** Good for parser EOF behavior after extension parsing starts.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ae84fd80cbf543a37341ce03c900b040033362f5`
- **Purpose/deps/integration:** CH baseline merged with long cipher-vector repetition block.
- **Symbols/risks/study:** Combines realistic handshake and pathological suite list expansion.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/aea040caf5b6b45de55dcec3d1f840084d6ddee9`
- **Purpose/deps/integration:** Realistic TLS1.3 CH followed by encrypted/application records.
- **Symbols/risks/study:** Valuable end-to-end seed for post-handshake record processing and extension correctness.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/aeabc370e1677ead61f9d2ecca67362da3f06150`
- **Purpose/deps/integration:** CH/cert body with long `v/C` fills and sparse structure.
- **Symbols/risks/study:** Text-heavy mutation for cert string/length stress.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/aeec060965e6098e2c7861e204a3b59547302318`
- **Purpose/deps/integration:** Large complex seed with repeated CH blocks, massive extension repetitions, and cert chunks.
- **Symbols/risks/study:** Contains repeated loops (`:`, `NONE`, key_share chunks); very high mutation surface, but high timeout risk.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/af23a9eebe825d351e777d51c2cb7b3f2740e237`
- **Purpose/deps/integration:** CH with duplicated cert extension fragments (`2.5.29.19`) and malformed hex.
- **Symbols/risks/study:** Good for cert-extension OID parser and duplicated-field conflict behavior.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/afee3fdea3a479e5d4d430c6ad4ea150a105294d`
- **Purpose/deps/integration:** Rich CH with many signature-algorithm variants and mixed constants.
- **Symbols/risks/study:** Dense algorithm list is useful for negotiation parser validation and bounds checks.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b01b0e2a4571391965093fda76cecc7d56adefa9`
- **Purpose/deps/integration:** Minimal malformed record.
- **Symbols/risks/study:** Early record dispatch guard coverage.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b02ddbef0cb04a94c1c46d5c324ed5006fe3a594`
- **Purpose/deps/integration:** CH-like seed with anomalous version byte and long zero payload.
- **Symbols/risks/study:** Version mismatch + short trailing record helps test strictness options.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b0883e5a81ef4c79f156ddbb24019fac8e764934`
- **Purpose/deps/integration:** CH template with duplicated hash text fields (`c800e7b4v61...`).
- **Symbols/risks/study:** Useful for cert hash parser and duplicate-field consistency checks.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b14240235348817e64932293fa160b7ad6ee2490`
- **Purpose/deps/integration:** CH/cert seed with giant `G...` run and repeated hash segments.
- **Symbols/risks/study:** Targets oversized DN/serial-like fields and repeated data reconciliation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b1750486c7bb105cc2fc1bbb5389f6ed62217ae0`
- **Purpose/deps/integration:** Byte-sliced template with inserted long `0x13` run.
- **Symbols/risks/study:** Tests parser behavior under repeated same-byte records.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b18030a5d3a17ffcbf7a1c88fe574f9810452ff2`
- **Purpose/deps/integration:** Tiny cipher-list fragment.
- **Symbols/risks/study:** Minimal list decoding boundary.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b19c45eb47ecdb5613c56dee221fb68ba4f419b0`
- **Purpose/deps/integration:** TLS1.3 CH with altered fields and ext list.
- **Symbols/risks/study:** Contains realistic key_share and extension framework; good semi-valid mutation seed.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b1dc2bffaecfd24d3a41c40b20d58ecc363035cc`
- **Purpose/deps/integration:** Very short random fragment.
- **Symbols/risks/study:** Basic parser hardening for garbage input.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b204b1b95a6d19ad178f385a1fd04a7467ed8956`
- **Purpose/deps/integration:** Small CH with malformed app-data/public-key tail.
- **Symbols/risks/study:** Good for public-key length checks and transition to empty records.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b208e903431e86f0134b1712675ec17f28b3399c`
- **Purpose/deps/integration:** TLS1.2/1.3 mix with realistic extension block and cert fragment.
- **Symbols/risks/study:** Includes `localhost`; useful for SNI + signature/algo coverage.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b23aeedb87861ac0584da34ad3b34e01f6e66944`
- **Purpose/deps/integration:** CH with duplicated mini-template appended.
- **Symbols/risks/study:** Nested CH bytes and truncated tail help expose parser re-entry flaws.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b23c137c97c8bbfa30cac7e904f400700fda4d2d`
- **Purpose/deps/integration:** Repeated tiny alert records with one malformed control byte.
- **Symbols/risks/study:** Excellent for alert parser robustness and off-by-one handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b26ac2880dc4b4b73d78351ef9b52bd34060e262`
- **Purpose/deps/integration:** CH/cert string mutation with long `L` runs and OID text.
- **Symbols/risks/study:** Targets ASN.1 string type / OID parsing with repeated printable fields.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b2a5e774f13350096d0078806bd9e8668a72bd3f`
- **Purpose/deps/integration:** Complex CH variant with long repeated `0x01` extension payload.
- **Symbols/risks/study:** Potentially high-value for extension vector length checks and memory pressure.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b323539785331a32c9d3b6676a01304ffb0fb83c`
- **Purpose/deps/integration:** CH baseline followed by byte-sliced mini-record stream.
- **Symbols/risks/study:** Good combined seed for standard negotiation plus fragmented follow-up handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b3943b42e82360fcd539913ee10659b242f49384`
- **Purpose/deps/integration:** Mostly-zero CH with compact extension vectors.
- **Symbols/risks/study:** Minimal structured seed for low-length parser branches.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b39bb3f6ea8cba54306614406a9f707d5b7f0829`
- **Purpose/deps/integration:** Realistic TLS1.3 CH with slightly corrupted suite/extension bytes.
- **Symbols/risks/study:** Keeps deep path reachability while mutating strict validation fields.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b3bbf24d6112184e2a7b01348783369777c2ef0b`
- **Purpose/deps/integration:** CH/cert filler with long `b` runs inside hash fields.
- **Symbols/risks/study:** Cert parser stress around repeated character substitution in structured-looking hex.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b47eb6efb06daa15bacdaf7601edcece667cabc8`
- **Purpose/deps/integration:** Boundary/integer CH with duplicated sub-CH and large filler.
- **Symbols/risks/study:** Combines max-int style strings and nested templates; high risk for length arithmetic bugs.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b499e81023c6900c5ac0f2cb95ff31e984541498`
- **Purpose/deps/integration:** Composite seed: oversized CH payload + appended secondary record sequence.
- **Symbols/risks/study:** Long repetitive `d/D/n` runs and trailing malformed records; good for timeout/crash balance testing.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b587abf1cac2c4b21756eea0101fc4087336deea`
- **Purpose/deps/integration:** CH/cert with `DSAPrivateKey` and OID text plus repeats.
- **Symbols/risks/study:** Key-token duplication and malformed OID/context strings for ASN.1 robustness.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b587e847cb63474c6d7925edd1b1f5f69d6373e2`
- **Purpose/deps/integration:** Short CH + mostly-zero key material.
- **Symbols/risks/study:** Degenerate EC/key parsing edge-case.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b62aba4d7d6dbfdd0b996ed77bcc31d7c391b4d4`
- **Purpose/deps/integration:** Truncated small CH with malformed extension tag.
- **Symbols/risks/study:** End-of-input handling during extension decode.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b697d1dfd493f59111a443b0b0f2af84fe18c583`
- **Purpose/deps/integration:** CH baseline with extension-length corruption and minor field flips.
- **Symbols/risks/study:** Good for signature algorithm list bounds and parser strictness.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b69ce08dba531f5dec2d6d80002be179abd7187f`
- **Purpose/deps/integration:** TLS1.3 CH with version-label mutation (`VERS-TLS8`) and app-data tail.
- **Symbols/risks/study:** Useful for protocol-version string/value mismatch handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b6cda6b0bdc4f8ab6061736eec9c6fad26bf93a5`
- **Purpose/deps/integration:** Short CH with malformed extension bytes and tiny continuation.
- **Symbols/risks/study:** Targets extension parser resilience to malformed/partial vectors.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b736b8e9aeb2565e6966e7cffdec7b96c52e5f12`
- **Purpose/deps/integration:** Compact modern-CH variant.
- **Symbols/risks/study:** Reduced field sizes and altered cipher order help cover narrow negotiation branches.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b7dcbba77174c4a08c659a593ec3f5ebe5094343`
- **Purpose/deps/integration:** Tiny malformed record stream with unusual type/version bytes.
- **Symbols/risks/study:** Parser dispatch hardening for unknown record types.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b7f234ff058a718a2ee63a2234912c3398025d1d`
- **Purpose/deps/integration:** Short CH variant (`1615` token) with minimal ext.
- **Symbols/risks/study:** Good low-complexity differential seed in `a72d` family.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b8768a9166a8c56444d954e1126efe6fe7ab0134`
- **Purpose/deps/integration:** Post-CH server-record fragment sequence (cert/app-data-like).
- **Symbols/risks/study:** Exercises non-ClientHello record parsing in server-side fuzzer pipeline.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b8853fe2ee5d45b76cadcaac629b21aa62547324`
- **Purpose/deps/integration:** CH with `DSAPrivateKey` text and long repetitive fillers.
- **Symbols/risks/study:** Mixed key-label repetition and OID fragments target cert/key parser robustness.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b8c0f03cf0e51d644fe16c798632e14606292eae`
- **Purpose/deps/integration:** CH + extremely long zero key payload.
- **Symbols/risks/study:** Good for large-input handling and key blob validation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b93ae9fd8502dc40c2d735879ca464c5f6302b38`
- **Purpose/deps/integration:** Multi-part CH/cert seed with duplicated chunks and `1.3.101.112`.
- **Symbols/risks/study:** Targets curve/signature OID parsing and nested/duplicated section handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/b9d864da50444ac6d57e21a1a35b92a79b325777`
- **Purpose/deps/integration:** CH with embedded certificate chain blocks (ASN.1-looking).
- **Symbols/risks/study:** High-value cert validation/decode path seed; repeated full cert-like structures may expose chain-processing bugs.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ba1d6ee2c6b1028471323659658f3bedc43b0445`
- **Purpose/deps/integration:** Small CH with slight suite/extension mutation.
- **Symbols/risks/study:** Minimal delta seed for coverage around common handshake path.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/ba69cd473e3682ae727e86bc8b42cd837ce525f6`
- **Purpose/deps/integration:** CH with very large malformed payload and repeated corrupted blocks.
- **Symbols/risks/study:** Strong stress candidate for allocator, length checks, and error propagation.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/babd84335bd619c57ff6013114842be79f63f1ad`
- **Purpose/deps/integration:** CH/cert seed mixing valid OID-like text and corrupted key labels.
- **Symbols/risks/study:** `1.3.132.0.33`, `NONE/N6gOEN`; OID and string-field mismatch testing.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/baf0d60e7255a4317e9907695f2ad0a0e50f4019`
- **Purpose/deps/integration:** CH with huge zero body and `printableString` token.
- **Symbols/risks/study:** Same family as `9c12/bd1b`; good for ASN.1 printable string length handling.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bbc13f4d7cf8964bcde2cacd50d62ce415a02689`
- **Purpose/deps/integration:** Lexical-mutation CH (`z/o/g` heavy) with malformed OID text.
- **Symbols/risks/study:** Likely targets parser normalization and string-type decoding branches.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bbea215f19d30bf34c8801492d6967bf7aaf58c5`
- **Purpose/deps/integration:** Short CH with altered extension id (`SEED`) and compact tail.
- **Symbols/risks/study:** Good targeted check for extension-ID parsing.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bc1e273ebe35a91e327182e2fb93566bd4516221`
- **Purpose/deps/integration:** TLS1.2 CH with heavily corrupted extension and padding regions.
- **Symbols/risks/study:** Large repeated `0x01`/pattern fields likely stress bounds and parser loops.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bc31ef1d5eeaf9563a9ba2c4cf62cfd05a2b467e`
- **Purpose/deps/integration:** CH baseline merged with malformed compressed-like sub-block.
- **Symbols/risks/study:** Mixed structured CH and packed suite vectors; good for layered parser safety.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bc633603554d92a83f3d0b6d9e0ef0d6c42de4c8`
- **Purpose/deps/integration:** CH with realistic ECDH extension and malformed surrounding lists.
- **Symbols/risks/study:** Balanced valid/mutated ext content improves deep-path and error-path coverage.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bc750f0da3d2d1e4bf7bb22026d251d89c3082c0`
- **Purpose/deps/integration:** CH/cert filler with repeated `Q/4` slabs.
- **Symbols/risks/study:** Large repeated printable areas stress cert-field scanner performance.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bcb4a4d9647bc5918b58125cbadea565c3ac2428`
- **Purpose/deps/integration:** Lexical CH mutation with huge `X/W/o` runs.
- **Symbols/risks/study:** Similar to `a428`; useful for string-heavy parser fuzzing.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bd0eb595abc176bb4daf833b69efa38730b7983a`
- **Purpose/deps/integration:** Byte-sliced template mixed with `b7dcb...` tiny record injection.
- **Symbols/risks/study:** Hybrid of deterministic template + malformed mini-seed, good for transition bugs.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bd1b76ca01a6c8006fb8235d97f3ac67d8b2fd42`
- **Purpose/deps/integration:** CH with giant null body and `printableS�ring` mutation.
- **Symbols/risks/study:** Explicit string-token corruption targets UTF/ASN.1 string validator robustness.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bd6b2669e16a11fe9121c81af5258e72fdaf76ce`
- **Purpose/deps/integration:** CH with large alpha payload around `DSAPrivateKey` variants.
- **Symbols/risks/study:** Heavily mutated key-label strings likely target cert/key parser heuristics.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bd91431820eb106b9fd22112c8c60037fefe9e62`
- **Purpose/deps/integration:** CH/cert seed with huge `P` filler and repeated corrupted OID strings.
- **Symbols/risks/study:** Integer-like and OID-like corruption for parser normalization and overflow checks.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bda6da9b0ac99a8a0bffe8a05bf281a268ce6efb`
- **Purpose/deps/integration:** TLS1.3 CH variant with `VERS-TLS1` text mutation and altered exts.
- **Symbols/risks/study:** Version-label/data mismatch and realistic key_share block for strictness testing.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bdb1ec43d0c10f186a8213446d27d2af649b4b0c`
- **Purpose/deps/integration:** Repeated CH-like records with duplicated chunks and `BBBB...` tail.
- **Symbols/risks/study:** Good for duplicate-message handling and parser idempotency assumptions.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/bdd29d7314ec392b9b50dcbe0f7d3fc02fb67c36`
- **Purpose/deps/integration:** Highly composite mega-seed merging many seed families in one stream.
- **Symbols/risks/study:** Includes TLS1.0/1.2/1.3-like fragments, `HEAD`, `localhost`, cert blobs, repeated giant zero regions; highest complexity but may cause long runtimes.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/be568d8693906fa5198a0749594300644403496e`
- **Purpose/deps/integration:** CH/cert text seed with repeated `NORL/NORM` corrupted tokens.
- **Symbols/risks/study:** Targets parser robustness for malformed textual identifiers and long repeated fields.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/be73c9759f40f840907ba622da13a00c5d0d3682`
- **Purpose/deps/integration:** Byte-sliced CH template with many 1-byte records and long generated tail.
- **Symbols/risks/study:** High state-machine granularity coverage; risk of overfitting to fragmented-path behavior.

### `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/beb2c06ef381e687852e97007a9a97be86c5d73d`
- **Purpose/deps/integration:** CH/cert hybrid with OID text (`1.2.840.10045.2.1`) and long null padding.
- **Symbols/risks/study:** Strong target for ECC algorithm OID decoding and cert-body length validation.

---

### Cross-file study notes (group-level)
- The corpus is dominated by a few families: realistic ClientHello seeds, byte-sliced/fragmented record storms, cert-text/ASN.1 mutation blobs, and tiny truncated frames.
- Dependencies are consistently GnuTLS record parser, handshake state machine, cipher/ext negotiation code, and X.509/ASN.1 decoders.
- Main risk is **energy skew** toward huge repetitive seeds; consider dedup/minimization buckets by family to preserve edge-path coverage without timeout bias.

