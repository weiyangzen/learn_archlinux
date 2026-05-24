# Research: sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/fe2681d2f547cfbd520511e4facd387af76df6fb

Source group: `group-026590-6a9adb623881`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Common baseline (applies to all files)
These are seed-corpus entries for `sources/security/gnutls/fuzz/gnutls_server_fuzzer.in/*`: raw/mutated TLS/DTLS-like byte streams consumed by the GnuTLS server-side fuzz target.  
Shared dependencies/integration: TLS record parser (`0x16/0x15/0x17`), ClientHello/ServerHello decoding, extension parsing (SNI/ALPN/sigalgs/groups), cipher-suite selection, and often X.509/certificate path handling.  
Shared risks: length-field mismatches, duplicated/contradictory extensions, integer-overflow edges, deep parser loops, state-machine confusion, and CPU/memory blowups from oversized/repeated blocks.

### `bf43194e408f0244253ca4721ae92eb0f9bb2fc8`
Purpose: extreme large malformed corpus stressor; symbols: repeated `0x16 0x03 0x01` frames plus massive padding; risk focus: parser endurance/DoS, truncation, and pathological length handling; study: treat as “max-noise” baseline for timeout and OOM behavior.

### `bf6e7b706c7885584071035165506bdfb6e2f4f6`
Purpose: structured ClientHello-ish seed; symbols: TLS1.2/1.3 ciphers, ext blocks, odd cipher repetition; risk: cipher/ext list bounds and duplicate handling; study: compare with cleaner TLS1.3 seeds.

### `bfbe738f814337d2ffaa0bef10c7d6a687cd352e`
Purpose: many tiny record fragments sequence; symbols: repeated short `16 03 01 00 01 xx`; risk: state desync and incremental parse edge cases; study: good for record reassembly logic.

### `bfc2cfcd32cb2394a21cd1dcfbfe544757d74b59`
Purpose: fragment-storm variant of previous with longer chain; symbols: repeated 1-byte payload records; risk: loop/CPU amplification and state machine churn; study: compare against `bfbe...` for coverage delta.

### `c0727a1f1d99aef71e352c828061cf27c936ab50`
Purpose: mixed normal+fragmented handshake; symbols: `test` SNI, extensions, then fragmented tail; risk: transition from valid to malformed records; study: useful for mid-handshake fault injection.

### `c0c2f7b3c357beb8738e65b9cae2286076877d90`
Purpose: scripted one-byte-step encoding of handshake bytes; symbols: explicit `t e s T`, ext IDs serialized bytewise; risk: parser handling of many minimal records; study: bytewise grammar mutation seed.

### `c0d16891b161411e726ce3bead5b8e3e85d9c5ef`
Purpose: oversized numeric/string payload abuse; symbols: long `0` runs plus certificate-like hex strings; risk: integer/size parsing, text-to-binary confusion; study: good for X.509 helper paths.

### `c10589641339687775fe3000207fcae8ff608337`
Purpose: certificate/OID text injection pattern; symbols: `1.3.14.3.2.29`, long pseudo-hash strings; risk: OID parse robustness and cert extension handling; study: compare with `ce8040...`.

### `c11e8c8c0a4b7fd0458c55b1fc4d7f86982c2fe3`
Purpose: TLS1.3-style rich ClientHello seed; symbols: `Ed25519`, `localhost`, key_share/signature ext; risk: TLS1.3 ext interdependency validation; study: high-value semantic seed.

### `c289ff59f6074ccb9b98d3a6529329b400351aba`
Purpose: mostly-valid handshake then alert/app-data mix; symbols: SNI `test`, Finished-like bytes, `BBBB...`; risk: post-handshake state confusion; study: good for alert-transition edges.

### `c2ce46a956401e08bbc5d61269556ebc1cc71dbe`
Purpose: repeated cipher/extension matrix fuzzing; symbols: recurrent `c02c/c030`-like patterns and ext loops; risk: repeated-list dedup and bound checks; study: list-parser stress seed.

### `c30440e5440a68a2712bd2e07ba7ef36ede1d9c2`
Purpose: cert-blob textual mutation seed; symbols: `YY/UU/X` runs and ASN.1-like markers; risk: certificate parser resilience and large-field handling; study: same family as `cdad0f...`.

### `c329bea76e8b1f819599982e3c856104c2c7c198`
Purpose: long opaque payload with embedded hex-like token; symbols: `1499b1...`, heavy `C/U/0`; risk: parser over-acceptance and string/binary boundary bugs; study: opaque-body mutation corpus.

### `c37bec119104fb7459615c3374c74764942d77d4`
Purpose: signature-algorithms mutation; symbols: unusual sigalg vector values; risk: unsupported/invalid sigalg path handling; study: compare with `f11d0a...` and `d18c33...`.

### `c3cf3ef820566bc9eca5a06d4944cbb525cd34b5`
Purpose: duplicated SNI/extension blocks; symbols: repeated `test` and ext `0x15` patterns; risk: duplicate extension conflict handling; study: good for extension dedup logic.

### `c42443d287c128107355a32d4608b634c4d4f76c`
Purpose: hybrid TLS + cert-chain-like payload; symbols: two-stage handshake plus ASN.1-ish bytes; risk: cross-layer parser handoff faults; study: high integration seed.

### `c493e33e5a06cfec3b42f5cf5c130cab170a62cf`
Purpose: heavily contradictory extension/cipher records; symbols: repeated hello blocks, mixed versions, odd ext values; risk: state rollback and contradiction handling; study: adversarial negotiation seed.

### `c4dd3c8cdd8d7c95603dd67f1cd873d5f9148b29`
Purpose: ultra-minimal input (`<`); symbols: single-byte non-TLS; risk: entry-point bounds/early-return safety; study: baseline for empty/tiny-path behavior.

### `c4e06b3c54bb3e76e52a612576f60d69469c01ce`
Purpose: tiny ClientHello skeleton; symbols: `0000` placeholders and short ext list; risk: short-read and minimal-structure parsing; study: reduction-friendly seed.

### `c4ec2c7ae889de79ee085b891bf75aceeff3fa8e`
Purpose: integer-boundary and name/OID mixed payload; symbols: `73709551615`, pseudo-DN tokens; risk: numeric overflow and cert text parsing; study: boundary arithmetic seed.

### `c4ed11bd63fe3fb72daa4c03577d890e3a948524`
Purpose: long certificate-ish body with repeated markers; symbols: `JJJ...`, hashes, OID text; risk: cert extension loops and memory pressure; study: same family as `d4cc1b...`.

### `c505a7742f38c084bb8940f4b8589ebb1197438a`
Purpose: OID `2.5.29.35` focused text payload; symbols: long `L` runs + OID token; risk: cert authorityKeyIdentifier parsing path; study: same as `cefd601...`.

### `c544dd52d5795a74e73fc60ce582d6b18a336185`
Purpose: tiny handshake/alert fragment; symbols: short `16 03 03` pieces; risk: fragment boundary correctness; study: useful for crash minimization.

### `c59ad24110746015d5dbc3a90b35c450a854d4ea`
Purpose: near-valid short ClientHello with minor corruption (`7est`); symbols: small ext vectors; risk: tolerant parsing and SNI validation; study: typo-mutation seed.

### `c5eade46886d4cf6d868bc9178c6eb327c4ad648`
Purpose: localhost/SNI + keyshare style seed with corruption; symbols: `localhost`, mixed ext lengths; risk: ext length trust bugs; study: compare with `dc73f9...`.

### `c5f5d2ead72d4b82a083b00f305a835cc3685385`
Purpose: tiny random control frame; symbols: very short binary header; risk: decoder entry assertions; study: micro-seed for fast fuzz cycles.

### `c5f6f1b677205bee04c463a5f64d030f66146041`
Purpose: TLS1.3-ish hello with duplicated ext tails; symbols: dual `+` ext blocks; risk: duplicate ext and parser reentrancy; study: ext parser stability seed.

### `c679b7c2e633212ff1c68a0db86c38b5938fbcc1`
Purpose: repetitive cipher-list matrix plus embedded handshake tail; symbols: many recurring cipher groups and later full hello; risk: list iteration and mixed-phase parsing; study: combo seed.

### `c718a66ab5ab140a52436c57442240b686a58ecc`
Purpose: boundary+string cert token mutation; symbols: `7370955116`, `NORM...` tokens; risk: near-overflow and malformed cert field parsing; study: numeric fuzz family.

### `c7a6f519ada7a051073b1da7fc6dcbb06e7e5436`
Purpose: atypical cipher/ext ordering seed; symbols: unusual offered suites and malformed ext lengths; risk: parser assumptions on ordering; study: negotiation robustness.

### `c80dea7eba6c505d191d1ff90a8dab253cd55bdc`
Purpose: large repeated list corpus with occasional corruption; symbols: repeated cipher blocks and malformed separators; risk: CPU blowup and bound checks; study: parser throughput stress.

### `c86964208562d3924ae5fa543258409cb99e090e`
Purpose: small handshake with altered SNI (`BBBt`); symbols: reduced ext set; risk: SNI parsing + short vectors; study: quick semantic smoke seed.

### `c89c62cc69ae5bd954eb4afea1afdfbc8018271a`
Purpose: nonstandard high-entropy header mutation; symbols: malformed TLS record/version bytes; risk: defensive decoding on unexpected headers; study: entry parser hardening seed.

### `c8bd35ff31d61e8957c437c9ed773cbb8bb19b2a`
Purpose: mostly-valid flow with long zero pads and `BBBB...` app data; symbols: standard hello + padded tail; risk: mixed valid/garbage transition; study: state cleanup behavior.

### `c92f485a63cb84c168a117b5ed77ac0cec96614e`
Purpose: ciphers/ext with anomalous bitmasks; symbols: unusual extension payload patterns and `oooooo`; risk: ext semantic validation gaps; study: unsupported-option handling.

### `c949ca05ad28214011486b2c0c1d926946d742a4`
Purpose: numeric-overflow themed ClientHello; symbols: `8446744073709551615`, duplicated ext vectors; risk: integer conversions and duplicated parser loops; study: overflow corpus anchor.

### `c9988708c952934f796733f8b8d504b86feae74d`
Purpose: mostly alert/change-cipher-spec sequence; symbols: repeated `15 03 03` short records; risk: non-handshake state transitions; study: alert-path coverage seed.

### `ca07c0808eff3b8b8c6171bf2162994ca85e9d34`
Purpose: certificate-text heavy mutation with `B` saturation; symbols: long `B` blocks and pseudo-hash fields; risk: large opaque blobs in cert parse; study: same family as `cae440...`.

### `ca0a186fc2cca32d26613caae358344a924babad`
Purpose: short hello + binary tail; symbols: `test`, abrupt random fragment; risk: mid-record truncation; study: record completeness checks.

### `ca0ebfff748d31d337b0da03972e104aaf1b27cc`
Purpose: DTLS-like record/header mutation; symbols: `16 03 34`, epoch/seq-like bytes; risk: DTLS path robustness; study: datagram parser branch seed.

### `ca3a0ce05de718763786274ee71e61ce87723d89`
Purpose: extremely large repetitive pseudo-record stream; symbols: `XTXXX`, `RUT/PUT`, repeated control chunks; risk: looping, allocator pressure, parser desync; study: “worst-case streaming noise” seed.

### `ca51fb50d2dc381417619ab6bb738ed86bffd03c`
Purpose: repetitive cipher matrix + trailing handshake fragment; symbols: repeated blocks and embedded hello; risk: multi-phase parser confusion; study: same family as `ca3a...` but structured prefix.

### `cae440e33810512e115c925f16daafd73d900da3`
Purpose: duplicate large certificate-text payload; symbols: `BBBB...` + hash-like tails; risk: cert text parser memory/time; study: compare with `ca07...`.

### `caff9642fba9434dcb14ecc6a40118922e283886`
Purpose: TLS1.3-ish with malformed ext semantics; symbols: dense ext bit patterns and `test`; risk: ext semantic validation under corruption; study: handshake semantic fuzzing.

### `cb1aafbd6215e45ce26b235c49900f9edf3025d6`
Purpose: short hello with unusual SNI bytes; symbols: tiny vectors + abrupt end; risk: UTF/ASCII handling in hostnames; study: hostname parser resilience.

### `cc27c75bf2af49a19c793a6fed7d8b15c329f50a`
Purpose: minimized hello with odd version marker `0x7f15`; symbols: short ext set; risk: version negotiation edge cases; study: version gate hardening.

### `cc922e24d58b12c3c43a86a56b6f06ce2f603b54`
Purpose: sparse placeholder-heavy hello; symbols: many zero runs, short ext list; risk: accepting empty vectors where non-empty required; study: schema validation gaps.

### `ccca80d949ba2ada62320007763f30c3264b9aec`
Purpose: mostly-valid handshake plus long encrypted/app-data blob; symbols: full hello then big tail; risk: handoff from handshake to record protection state; study: transition-phase bugs.

### `cd12967330652fc4855c4d18a1b45ec2c7dd8b2f`
Purpose: tiny nonconformant fragment; symbols: <10 bytes; risk: parser front-door bounds; study: minimal crash reproducer candidate.

### `cd1f1e226086e05e378a3488a49e5f381035a2c3`
Purpose: short hello with altered SNI `3230`; symbols: compact ext vectors; risk: extension length/value mismatch; study: reduced semantic mutation.

### `cd6ca8614c5ceba16416d85b9e10733c3c6199d6`
Purpose: long zero-padded field alignment test; symbols: huge `0` spans, dense null-separated bytes; risk: parser O(n) scans and integer accumulators; study: performance regression detector.

### `cdad0fba9a904659c08b6079aa042f439adcb782`
Purpose: near-duplicate of `c30440...`; symbols: OID text and `YY/UU/X` payload; risk/study: certificate-field mutation repeat for stability checks.

### `ce3e0b7bd52f1407e6c4143a52eb23562a4da72f`
Purpose: small malformed cipher list seed; symbols: odd suite vector and truncated exts; risk: suite list bounds; study: quick negotiation negative case.

### `ce52c3645292a08415f05a5706d3aeb650280487`
Purpose: large patterned text-body mutation (`o/s/g` runs); symbols: malformed OID/version strings; risk: overlong opaque extension/cert data; study: parser resiliency to textual floods.

### `ce8040d059048c03e4c3649151666c6e5e5e428a`
Purpose: cert keyword injection (`DSAPrivateKey`) in hello payload; symbols: OID-like text and key labels; risk: accidental key/cert parser entry from handshake bytes; study: cross-parser contamination.

### `cef9da3480218f4a353a1d4b10d5095b2273be49`
Purpose: minimal alert-like fragment; symbols: `15 03 3a`; risk: alert parser robustness; study: tiny-path coverage.

### `cefaee56105eb4c68d81a33702c3b0b310d34929`
Purpose: massive repeated cipher IDs list; symbols: thousands of `01xx` patterns; risk: list-size handling and CPU blowups; study: vector-length stress benchmark.

### `cefd6014d462e763258639ad3b92a58e22b017e2`
Purpose: duplicate family of `c505...`; symbols: long `L` runs + `2.5.29.35`; risk: cert extension parser overlong inputs; study: deterministic duplicate for regression.

### `cf79d058479afa765554efb93122b89e1a0458fc`
Purpose: patterned text mutation variant of `ce52...`; symbols: `oooo` flood with malformed suffix; risk: long opaque-field processing; study: compare parser time vs `ce52...`.

### `cff19b4380b7e623acbaf884183511f7b5b41034`
Purpose: TLS1.3-like malformed ext vector; symbols: dense repeating `0x02` patterns; risk: extension semantic loops; study: ext bitmap validation.

### `d06a4a84cb46b3b6e05f1aa682522beebcbeb5ca`
Purpose: very long bytewise-fragment corpus with appended random records; symbols: many `16 03 01 00 01` style steps then binary tail; risk: state machine exhaustion + mixed-phase parsing; study: high-coverage mega-seed.

### `d0d93aaa30baca07cf5be17217e14070a8e19592`
Purpose: malformed cipher/ext negotiation with odd masks; symbols: extension payload of repeated small integers; risk: unsupported-option handling and bitmask parse bugs; study: negotiation hardening.

### `d151914a439d6548c31e1737d6c67d934e8f7319`
Purpose: repeated alert/CBC-like short records; symbols: many `15 03 03 00 05` chunks; risk: alert flood/state-reset bugs; study: handshake abort stability.

### `d15bc143df4121c9f419420485308447b55ecaba`
Purpose: cipher-list flood plus alert tail; symbols: giant repeated `0x01xx` pairs; risk: vector parsing and subsequent alert handling; study: combined list+teardown stress.

### `d17b8f6929310ee43eff3f82d1946b3c3e2b2358`
Purpose: TLS1.3 cipher permutation storm; symbols: repeated `13 01/13 02` and many duplicated blocks; risk: combinatorial parser paths, dedup bugs; study: high-value negotiation chaos seed.

### `d18c33ea3110c9ac95c0295a907d0f9060cd931e`
Purpose: broad sigalg/group matrix mutation; symbols: dense algorithm tuples; risk: unsupported pair handling and ordering assumptions; study: signature/group validation coverage.

### `d1cc24682cc643bd02c412d175540e204c65b4cc`
Purpose: DTLS-like short header mutation (variant); symbols: `16 03 34` + compact fields; risk: datagram header bounds; study: compare with `ca0ebf...`.

### `d1f51d3c52d56c2e45cac622703d20a398dbc51d`
Purpose: short hello with alt ext encoding; symbols: tiny ext vector differences from `cc27...`; risk: extension parser branch behavior; study: minimal semantic variant.

### `d224c4e2c56ca633811b08f285911c6c458d328a`
Purpose: TLS1.3-like with repetitive `0x02` ext payload; symbols: patterned binary extension block; risk: ext decoding loops and bound checks; study: semantic duplicate of `cff19...` family.

### `d23ea7854a9f5a6017948d43f7aaef8f235e5103`
Purpose: malformed hello with altered name/field ordering; symbols: `test`, odd ext IDs and lengths; risk: parser assumptions on ext order; study: protocol grammar robustness.

### `d2460eb2e7b39e14025d11143834049fbbdcd837`
Purpose: text-pattern flood variant (`o/g/Z/W`); symbols: long repeated printable runs; risk: long opaque data handling; study: same stress family as `ce52...`.

### `d270cd315462277dd1c154b5939f45f6829acab1`
Purpose: very short ClientHello+single record; symbols: tiny hello then one handshake byte; risk: incomplete message handling; study: truncation edge.

### `d28bf75110950ce2252e50a3f5e1b5253d0339c9`
Purpose: patterned `z/o/g` flood with corrupted fields; symbols: malformed version/OID text; risk: large text payload and parser fallback; study: opaque-field stress.

### `d2edd4213e723122c3b3c1d16af4f90925cb8725`
Purpose: two concatenated malformed handshakes with keyshare blocks; symbols: repeated `test`, keyshare-like blobs; risk: session reset between malformed flights; study: multi-flight robustness.

### `d3116c32195d80944656115163c3cfa624e42df9`
Purpose: short hello variant (`d32H` SNI-ish); symbols: compact ext vectors; risk: string validation and small-field bounds; study: reduced mutation.

### `d39a3cb24a149b894222ded164a9056d0a3417ec`
Purpose: short hello with altered version nibble; symbols: compact ext/sigalg list; risk: version negotiation corner cases; study: minimal semantic fuzz.

### `d3f052054456e38441e43d88e7fbebb107e68f65`
Purpose: cert-like text flood with `e` runs; symbols: long hash-like tokens duplicated; risk: cert parser memory/time; study: same family as `f1ab6f...`.

### `d459534681da8be142aad144c3ff91a2016e936a`
Purpose: tiny random token seed; symbols: few bytes only; risk: parser entry hardening; study: micro-minimization seed.

### `d45f7aae17c38f4883297fcfd16fd774b8ee059c`
Purpose: short hello + immediate alert; symbols: abrupt `15 03 03` end; risk: mid-flight abort handling; study: state cleanup edge.

### `d46ca917bf517e41eb683d568f2efed82973e791`
Purpose: mostly-valid hello with ext corruption near keyshare; symbols: altered bytes in ext vector; risk: keyshare/ext length checks; study: targeted ext mutation.

### `d4b84ee2ee1cb567bb870c04c065e876987501b4`
Purpose: tiny malformed control frame; symbols: minimal bytes; risk: no-assumption parsing; study: crash triage seed.

### `d4b8e74efda8afb76fcb57ba0b3c7b63803dba42`
Purpose: short hello with malformed group list; symbols: altered supported_groups values; risk: group negotiation validation; study: group parser branch coverage.

### `d4cc1bf54470ebfd03e560de56b41f117cceeac0`
Purpose: cert-text heavy long payload (near `c4ed11...`); symbols: `JJJ...`, hash blocks, OID strings; risk: cert extension parsing under huge fields; study: long-field regression seed.

### `d53c6ce7bc14ee51379d20f51d093dbf248b11a9`
Purpose: extension/body text flood with OID `2.5.29.19`; symbols: `T/U/Y/X` runs; risk: basicConstraints/OID path + big blobs; study: cert-ext grammar stress.

### `d54456e6ccc19ba4ed8a263b9b754c1540a79ac5`
Purpose: sparse hello with long zero vector; symbols: placeholder-heavy ciphers/exts; risk: accepting empty/underspecified vectors; study: schema strictness.

### `d570a1e9e04ab871a850f5c609525eeaf6ed0f8b`
Purpose: very large repeated opaque blocks; symbols: `E/k/x/F` runs and long zeros; risk: memory/time exhaustion in payload handling; study: performance guardrails.

### `d5e08df844286a0ca0353e74433e156cd9e45885`
Purpose: split small records with marker words (`HEAD`/`NEON`); symbols: unusual ascii tags in TLS frames; risk: parser handling of nonstandard content in valid envelopes; study: structured-noise seed.

### `d5faebb3e7a177247671b0059166e31906984208`
Purpose: altered cipher preference and ext payload; symbols: odd suite ordering and repeated `0x02` blocks; risk: negotiation fallback correctness; study: ordering sensitivity.

### `d640a9bfb4e2dccb70742faf20d024f966704a1a`
Purpose: very large repeated extension blocks (duplicated sections); symbols: many repeated `:` length-prefixed chunks; risk: duplicate-ext loops and memory churn; study: parser idempotence.

### `d6db07d084e27216e1b96057bf82fffb205a8ac1`
Purpose: tiny binary frame with `BBB`; symbols: short control-like bytes; risk: front-door robustness; study: minimization seed.

### `d707467775ca53a9c22fd497b155bbd61432247c`
Purpose: compact mostly-zero hello; symbols: SNI `4000`; risk: small ext vectors and malformed lengths; study: reduced boundary case.

### `d74990c2e6cff8630a9ab2789eb631a71eace12e`
Purpose: numeric/cert-token boundary seed; symbols: `73709551615`, `NORM...`; risk: integer overflow and cert path parsing; study: arithmetic + text hybrid.

### `d74e6c70d2cc4dc7f0fc63f7722782402ba32b7f`
Purpose: long cert-like mixed-literal payload; symbols: hash/OID text with `l` runs; risk: parser confusion between binary and textual cert data; study: cert decoder hardening.

### `d7d5af15d7e87a5e552bbb544c4e8bc1ef3594d5`
Purpose: malformed ext mask and cipher list; symbols: unusual ext bytes (`0x33` in groups area); risk: semantic ext validation; study: protocol-consistency checks.

### `d80bd319055a8ef2bd277776581edac8f2d27e6c`
Purpose: max-int + large repeated literal payload; symbols: `18446744073709551615`, huge `N/u` runs; risk: overflow + memory pressure; study: large-field handling.

### `d8c5ef4843a54ac5008486e16b1b8eb3bf3e6d6c`
Purpose: bytewise-fragmented handshake with `test` inserted; symbols: many 1-byte records then short encrypted tail; risk: fragmentation and state sync; study: record reassembly coverage.

### `d902538528d44ba252c2e4de20f914e5c74e57ce`
Purpose: sparse placeholder hello with giant zero body; symbols: long `0` vectors and tiny ext definitions; risk: parser acceptance of degenerate structures; study: strictness test.

### `d9247f6e0d7e8452f21c17a080bfdc8f676b1e31`
Purpose: cert text flood variant (`I/b` runs); symbols: long opaque strings around OID-like fragments; risk: memory/time in cert parsing; study: compare with `d74e...`.

### `d92504a74020c3a3785d7a0b9347147e755f4c17`
Purpose: minimal non-handshake frame; symbols: 5-byte blob; risk: entry parser resilience; study: tiny corpus anchor.

### `d92a7736f748c8a0e27689689067fb19a8341c71`
Purpose: short hello with altered sigalg list; symbols: compact ext vectors; risk: sigalg parse on short vectors; study: minimal semantic mutation.

### `d9969f0e1509dcc7f44925d29cff3e4c4eb14524`
Purpose: duplicated/ext-repeated overflow-themed hello; symbols: repeated ext chunks and `1615` tags; risk: duplicate ext loops + large numbers; study: dedup logic.

### `d9d3479ddbab848b04d3d3917a8f5cede54c7d17`
Purpose: cert-token mutation with `DSAPrivateKey` family markers; symbols: pseudo-hash text and malformed cert IDs; risk: cross-parser contamination; study: same family as `db2d...`.

### `d9d976ff00aa21cac2568b059c0e41e9ee37178c`
Purpose: patterned text flood variant (`V/o/g/W`); symbols: long repetitive printable runs; risk: opaque-data memory/time paths; study: compare with `e1f4...`.

### `dab0b3079fa57058e568706334d72bb9afe9bbe7`
Purpose: short cipher-list repetition fragment; symbols: truncated `0x01xx` suite pairs; risk: partial-vector decode; study: minimized list-stress seed.

### `db2d86cc982e5d1e549b7ae81ac9926dc347c178`
Purpose: duplicated cert-token seed with repeated hello skeleton; symbols: repeated `992ac...`/`51j197`; risk: repeated structured corruption handling; study: deterministic duplicate for stability.

### `dbb2832a1465bf1af72166f00b28e2a6434d1781`
Purpose: tiny binary fragment with counters; symbols: short length-like fields; risk: allocator/index bounds; study: micro edge.

### `dbe0e1a655e23f6ae32df93140f17dfc1b1e08dc`
Purpose: cert/OID text flood with malformed words (`wwww`, `NORM`); symbols: long literals and huge zero spans; risk: parser endurance and overflow; study: large opaque payload seed.

### `dc73f9f063a546bcbe7a825e9eda48fbfc6c9d51`
Purpose: localhost-style ext seed with corrupted numeric fields; symbols: `localhost`, odd curve/keyshare values; risk: keyshare bounds and ext semantic checks; study: TLS1.3 ext robustness.

### `dc783446c9fd5eadc5edcdef318bc00dc4629b59`
Purpose: hostname/text-pattern mixed payload (`loca...` inside flood); symbols: malformed body with repeated `W/o/g`; risk: SNI parsing amid long opaque data; study: hostname extraction hardening.

### `dcbdaf7e1205844b478f8525c7af8667d7ea1e62`
Purpose: tiny malformed record; symbols: few bytes with `16 03`; risk: short-read protections; study: minimization.

### `dd7d8d8b1fcc692b6b033a1b0515c2684a987af4`
Purpose: long duplicate hash-tail payload; symbols: repeated `d448d876...` blocks; risk: repeated field handling and memory churn; study: cert-tail duplication.

### `dd916d983af92b78d8fdf3476b3adeb8f3b5007a`
Purpose: short hello with weak/random finished data; symbols: mostly zero verify bytes; risk: handshake verification path robustness under malformed cryptographic material; study: crypto-check fail safety.

### `de44ed9b6f34eec3a0c9ed96c1421d1049b386cc`
Purpose: max-int plus huge `u`-runs and hash tail; symbols: `184467...`, long repetitions; risk: overflow and allocator pressure; study: numeric+memory stress.

### `de5dd0b8adc1a524187b65ef9b8d65747262ef6c`
Purpose: DTLS-like short control record mutation; symbols: `16 03 34` path with small payload; risk: datagram branch bounds; study: DTLS negative seed.

### `decec2c5526d40c89be16d4cafb0c8faebed8503`
Purpose: DTLS/header corruption variant; symbols: compact headers with odd sequence fields; risk: header decode strictness; study: compare with `df9e...`.

### `df0c69339b2d0625f2114cc0665bf85726fd7737`
Purpose: dual hello blocks with malformed ext grammar; symbols: repeated TLS1.3-ish lists and punctuation-like corruption; risk: parser reentry and ext parser recovery; study: multi-hello chaos seed.

### `df838260b1770d33c7491f4a5d00346a8f974488`
Purpose: concatenated short handshakes with mixed version flags; symbols: two hello-like records and abrupt control bytes; risk: renegotiation/state-reset handling; study: multi-session edge.

### `df9dcd3a092bc39ea800a9c8b3ea53ea1e9c36a6`
Purpose: SNI typo and key-label injection (`DSAPrivateKoy`); symbols: malformed hostnames and cert keywords; risk: text parser confusion; study: input sanitization.

### `df9e3a515fecac1f607053065b02980ff5bcf3e6`
Purpose: tiny DTLS-like frame; symbols: small headers, almost-empty payload; risk: underflow/short path bugs; study: micro datagram seed.

### `dfbf7f539a9eaa492f159b936c5de83f604a4090`
Purpose: absurd numeric string injection in record stream; symbols: very long decimal value in binary context; risk: accidental numeric parsing/DoS; study: parser type-boundary hardening.

### `e05f301df040a4d44ccda6d29e059bc8d819676d`
Purpose: truncated fragment-chain seed; symbols: starts like `bfbe...` but cut early; risk: EOF handling after many partial records; study: truncation robustness.

### `e0a4d75755768ef05fea1cce28e16a375260fc56`
Purpose: short DTLS control mutation; symbols: compact `16 03 34` with odd flags; risk: datagram header parse; study: DTLS smoke seed.

### `e0e2f1f77e430684039c2a0cc5bfcd9e7c359e33`
Purpose: near-duplicate DTLS short-control case; symbols: small epoch/seq fields; risk: branch hardening for tiny packets; study: deterministic variant.

### `e148ba25849161828438c58439cb361b3d35462b`
Purpose: short hello + abrupt end; symbols: standard compact ext list then truncation; risk: truncated handshake cleanup; study: classic short-input seed.

### `e19becc409437d4dfc6a03cf50b5537a550f690c`
Purpose: malformed duplicate-hello with broken ext bodies; symbols: repeated records and mismatched lengths; risk: parser recovery after partial ext parse; study: recovery-path coverage.

### `e1f4bdad908c415fd7501cbbf6a40ae5a6ccc7d6`
Purpose: long printable-pattern flood variant; symbols: repeated `o/g/W/X` motifs; risk: large opaque payload handling; study: compare with `d9d976...`.

### `e24669c4ce3d19930011df030c01a2bcde77be98`
Purpose: rich TLS1.3-like hello with `localhost` and keyshare; symbols: full ext set, sigalgs/groups, keyshare; risk: semantic consistency checks under slight corruption; study: strong structured seed.

### `e24bdb4073fc49adb135653dbaf0a971b040cd4d`
Purpose: patterned flood with duplicated long body; symbols: two large `o/g` sections; risk: repeated parse loops and buffering; study: long-input performance.

### `e277c4d28db77f9a3d15cd76c31d983475118df8`
Purpose: cert-like text with repeated `t` and OID fragments; symbols: many `372fc0...` substrings; risk: textual cert parser stress; study: cert-like payload mutation.

### `e2831274aeec3ec99578ab4ef21add3ac9dc25e5`
Purpose: hello with `West` SNI and immediate second malformed start; symbols: valid-ish first flight + corrupted follow-up; risk: multi-flight state reset; study: sequencing bugs.

### `e2f0fc67be726337b70a3ab3aa1d675e641732f5`
Purpose: boundary-int + huge repetitive payload + embedded DTLS fragments; symbols: `184467...`, `8/k/O/N/u` runs; risk: parser crossover and memory pressure; study: mixed-protocol stress.

### `e388f46332cb2ea63aad8bc4476d9b0d2d4ce0be`
Purpose: repeated hello + cert-like subrecords + POS marker; symbols: multi-stage concatenation and duplicated vectors; risk: parser idempotence and resync failures; study: integration stress seed.

### `e3f6299562d661a4af47679cd37db7ef1377d160`
Purpose: minimal hello with odd token `SEED`; symbols: sparse ext and tiny body; risk: small-field parse correctness; study: low-noise corpus anchor.

### `e3fffa77099f462c699a678692034fa1459158ec`
Purpose: duplicate huge opaque payload seed (same family as `d570...`); symbols: long repeated blocks and counters; risk: memory/CPU stress; study: reproducibility of performance issues.

### `e42ca4d1e06734deebe54372fb7112be810cb640`
Purpose: compact near-valid hello; symbols: standard `test`/ext skeleton; risk: baseline negative handshake path; study: control seed for differential mutations.

### `e473d0794a013adb049547707aa8cf93247bc8b9`
Purpose: max-int variant with printable flood (`9/2/X`); symbols: malformed large number and huge runs; risk: overflow + input-length stress; study: arithmetic/perf combined.

### `e499209f9fc121056027189783f25751d76e83cd`
Purpose: short DTLS-like mixed control/data seed; symbols: repeated tiny records and altered `test` (`uest`); risk: datagram state transitions; study: small DTLS mutation.

### `e4d3559d1f520c68c66abff97da9e42dbb298cdb`
Purpose: two very short records with zeros; symbols: minimal `16 03 30 00 16`; risk: short-frame parsing and concatenation; study: tiny-frame chaining.

### `e523efad9b7ab8ff9d2299ab628b403d3b09fd22`
Purpose: highly corrupted TLS1.3 cipher/ext spray; symbols: heavy non-ASCII noise plus hello remnants; risk: parser resilience to semantically impossible combinations; study: chaos negotiation seed.

### `e58adba6163313efd56a3f9467a38cb733b8990a`
Purpose: short hello + large keyshare-like blob; symbols: `A4...` style payload; risk: EC point length validation and truncation; study: keyshare safety checks.

### `e593b8284ccc6e44188ca5d32970cfa9cc580070`
Purpose: max-int + large repeated `T/d/D` patterns; symbols: malformed numeric and big blocks; risk: allocator/time and ext parser with huge opaque fields; study: throughput stress.

### `e5a9867d30d7f7b54dcf2a180e15816c561e767e`
Purpose: numeric/cert token mutation variant of `c718...`; symbols: `NORM...` strings + malformed counters; risk: integer/text parsing interplay; study: arithmetic edge family.

### `e61499704078464a614e3b656df0d0003872742f`
Purpose: ultra-small invalid record; symbols: ~8 bytes; risk: front-door bounds; study: minimal regression seed.

### `e63070495bbc4694f29566b467926a68b31fa9f3`
Purpose: gigantic monotonous suite list (`0x01xx` repeats); symbols: thousands of repeated values; risk: list loop complexity and memory; study: dedicated vector-limit test.

### `e667a22ed480cce687f54da44fff49fe2b9041d2`
Purpose: medium repetitive suite-list fragment; symbols: many `01xx` repetitions; risk: same as `e630...` but shorter; study: minimized vector stress.

### `e67660e6088b71ee68b39da7b100012b43d833ef`
Purpose: duplicate of large repeated-extension corpus (`d640...` family); symbols: repeated `test`/ext blocks with long tails; risk: duplicate-ext loops; study: reproducibility pair.

### `e71eb94ad3ec1a8848d915ca9793978308643ca7`
Purpose: localhost-style ext seed with altered random blocks; symbols: `localhost`, changed keyshare bytes; risk: ext semantic validation; study: compare with `c5eade...`.

### `e72c04e9b3da59d29fb738847a7765729fdb620e`
Purpose: huge zero body with explicit max-int literal at end; symbols: long `0` runs and `184467...`; risk: long-scan and numeric parsing; study: performance floor test.

### `e75751553d6b1b234cea791d1bb68167fab57868`
Purpose: short hello with malformed sigalg list; symbols: compact ciphers/ext and odd codes; risk: parser error paths for sigalgs; study: small semantic variant.

### `e7ab89dfc588af743f7501253d3de171d8ff1ead`
Purpose: short hello + long random key material block; symbols: large random-looking tail after key exchange; risk: EC key decode bounds; study: crypto-structure fuzz.

### `e8cfbc482842f276879c0a3a8942dea334ab4ef3`
Purpose: tiny control-message mutation; symbols: short lengths and ids; risk: control-path bounds; study: micro corpus.

### `e971df0807e5f1d8363013e92eba804db0472e75`
Purpose: long patterned body (`-`, `1`, `u`) with hash token; symbols: `c494...` fragments; risk: opaque-field size handling; study: payload flood variant.

### `e987ca9e880234d9383e27c79ff47899d10f8209`
Purpose: printable flood variant with `Z/W/X` clusters; symbols: malformed payload + duplicated control tail; risk: parser time blowup and resync; study: long noisy mutation.

### `ea12feea3c329d01ffd18ae386a9ba2604f40150`
Purpose: alert-heavy short sequence; symbols: repeated `15 03 03 00 05`; risk: repeated alert handling loops; study: abort-path stability.

### `ea1cf92226075282e4144f0ceee3c606c93a1ce7`
Purpose: compact hello with minor field corruption (`tes4`); symbols: small ext vectors; risk: SNI/text validation; study: typo mutation.

### `ea2b72679920f1628dc72064c0a1e38edec925dc`
Purpose: long `s/o` pattern flood variant; symbols: repeated textual runs with malformed body; risk: large opaque data handling; study: compare with `ce52...`.

### `ea39f3f6c7561cfc84bfb194c0d3b828892c38c2`
Purpose: numeric OID/cert string mutation (`1.3.132.0.24...`); symbols: NORM tokens + long numeric segments; risk: parser integer/text interplay; study: cert text fuzz family.

### `ea3e4a66d8f0d2302a2dc13abb7524c3415d079d`
Purpose: certificate extension text mutation (`2.5.29.19` fragments); symbols: mixed hashes and OID-like substrings; risk: cert extension decode resilience; study: targeted OID mutation.

### `ea4e5231f1409dbc46b2e4c3f86fcc80b2c6f66a`
Purpose: malformed short hello with mixed inserted bytes mid-structure; symbols: broken framing around random/host fields; risk: parser recovery from in-structure corruption; study: grammar breakpoints.

### `ead9d2b7d0ca7006140b5facf67774365c6eacb1`
Purpose: concatenated malformed hello + short secondary hello; symbols: mixed valid-ish ext matrix and corrupted inserts; risk: multi-stage parse rollback; study: error-recovery depth.

### `eb5d48ef1ae86d09338bf32db0e060e450803273`
Purpose: TLS1.3-like short hello with duplicated small headers; symbols: repeated tiny hello prefix; risk: duplicate fragment acceptance; study: miniature duplication test.

### `eb69f090d74f086c0edd0ec45d558be842cf3f23`
Purpose: short hello with repeated `test` fragments and corruption; symbols: duplicated ext prefixes; risk: partial-duplicate extension handling; study: malformed duplication seed.

### `eb81aada52aaafcd884fe91d75567670386e728e`
Purpose: tiny binary header/control corpus item; symbols: sparse counters and lengths; risk: low-level decoder bounds; study: micro regression input.

### `ec0b8860674b079b64ec34f40439c3cfad2cd4ea`
Purpose: multi-duplicate full hello/cert-like concatenation with corruption; symbols: repeated whole sequences and POS marker; risk: parser reentrancy, dedup, state confusion; study: high-value integration stress.

### `ec3db3780080df112d7d5ccd17edb0be5a77099f`
Purpose: long `z/o` flood variant (duplicate family); symbols: patterned payload with corrupted separators; risk: opaque payload stress; study: compare with `d28bf...`.

### `ec9ec44625388e3eac3064cf70da1adfad07bd39`
Purpose: mostly-valid hello with subtle ext corruption near tail; symbols: standard suites + malformed ext byte; risk: extension tail bounds; study: targeted tail corruption case.

### `ed28b249f5b8b6e623a1706cc535727a3cc9cee4`
Purpose: tiny binary fragment with fixed marker; symbols: short control bytes only; risk: edge-case decoder path; study: micro seed.

### `ed7ae8082c2ace5cb5d00ca9c0b592e35651fa5d`
Purpose: cert-like hash flood with many long tokens; symbols: repeated long hex-like strings; risk: large string handling and parser endurance; study: cert text stress.

### `edb53f20d6360e3bebc28c7316f62261792b9422`
Purpose: huge mostly-zero opaque payload in structured wrapper; symbols: long zero runs and one nonzero marker; risk: large-size handling and scan efficiency; study: perf baseline seed.

### `ee4e09dc9dfa2463b71f38011fabda0d188dcf36`
Purpose: short hello with malformed extension type (`0x0e`) and long keyshare block; symbols: compact struct + big tail; risk: ext dispatch safety; study: targeted ext-id corruption.

### `ee5f306d9381e6819f071488365ade9d928bfceb`
Purpose: near-overflow numeric with cert-token text; symbols: `73709551614`, `1.3.132.0.33`, `NORM...`; risk: integer boundaries + OID text parsing; study: arithmetic edge family.

### `ee642e5c4f58bd56895ff22ce1a1b97e28685d31`
Purpose: very short hello+CCS mutation; symbols: tiny frames and abrupt end; risk: state transition guards; study: minimal state-machine edge.

### `ee7b6ffe824ab7bb2c8fca198f27c73956ecfd5c`
Purpose: sparse placeholder-heavy hello with long zeros; symbols: many zero vectors and minimal fields; risk: degenerate schema acceptance; study: strict validation test.

### `ef6da4527ce5052e6bdd3aa94030f19199b21a51`
Purpose: rich TLS1.3-like hello with corrupted ext literal (`VERS-TLS2.`); symbols: full ext stack + malformed version string; risk: semantic validation vs tolerant parsing; study: high-value semantic negative.

### `ef7460e1d7f49bdec855b39573f1e7633f1a39be`
Purpose: short hello + finished/app-data fragments; symbols: compact flow with trailing encrypted bytes; risk: post-handshake parser resilience; study: short lifecycle seed.

### `efb24fc5e86feefbc86b9987a4b08c4797d026d5`
Purpose: malformed field IDs and long patterned literals (`M/s/X`); symbols: changed version/cipher IDs; risk: unexpected enum handling; study: grammar mutation for enums.

### `eff92d44b8952f719d2682a55f8c336ec49214a8`
Purpose: alert-like repeated short records; symbols: multiple `15 03` minimal frames; risk: repeated fatal alert handling loops; study: teardown stability.

### `effb3fa81528b5c395b9f682f3a4bc7ad6d853f3`
Purpose: short hello with small field corruption (`tezt`); symbols: compact ciphers/ext; risk: len/value mismatch in tiny structs; study: minimized semantic variant.

### `f092a0e8c97999b10d12402c70b32e02b77d49de`
Purpose: max-int + huge repeated char classes (`a/t/C/u`); symbols: very long runs and truncated follow-up header; risk: allocator pressure + parser desync; study: worst-case long payload.

### `f0981c556032ed9db2c3bf134bf45bd00b157968`
Purpose: TLS1.3-ish hello with moderately corrupted ext fields; symbols: `localhost`, full ext stack, odd bytes in vectors; risk: semantic/ext bounds; study: structured negative case.

### `f0de52651405eafb801658187bca8e2b70857fec`
Purpose: TLS1.3-ish with duplicated randoms and malformed ext payload; symbols: repeated random field and slight ext corruption; risk: parser assumptions about uniqueness; study: duplicate-field handling.

### `f11d0a2c1b7916a1dbadc0d0135f99485b1132fd`
Purpose: sigalg matrix mutation with malformed ext bytes; symbols: dense ordered algorithm tuples; risk: algorithm list parsing and unsupported combinations; study: signature negotiation robustness.

### `f16073fcf2a7ea4c6bd81a66fd0eaacd324c1b10`
Purpose: very short malformed hello with weird extension body; symbols: tiny ext data and abrupt termination; risk: minimal-path assertions; study: quick coverage seed.

### `f1ab6f7d7b01c90fe3c891a702669684a1f82546`
Purpose: cert text flood variant (`5`/`e` runs); symbols: long pseudo-hash/opaque fields; risk: cert parser memory/CPU; study: large opaque payload family.

### `f1bb951045941da4c97d2b0783917ffd7c734915`
Purpose: tiny malformed fragment; symbols: <20 bytes with record header; risk: entry bounds; study: minimization.

### `f1e0bd6db39a6540db998c0a81ffaa2a6e0dd3ef`
Purpose: highly adversarial mixed TLS1.2/1.3 + long symbolic payload (`B/\/S`); symbols: duplicated negotiation matrices and alert fragments; risk: cross-version state confusion and ext chaos; study: very high-value chaos seed.

### `f253e31d1532ac69225f8bff4a0e871b4b1f47e9`
Purpose: DTLS-like tiny control frame with malformed lengths; symbols: compact header fields; risk: datagram bounds; study: DTLS short-seed.

### `f272e8461f17ff8763fab3a8dc20722459d6815a`
Purpose: duplicated full hello/cert-list payload with slight mutations; symbols: two long repeated handshake blocks; risk: replay/dup handling and parser reentrancy; study: deterministic duplication stress.

### `f396507cee7658eb29fb5bf1ae1927486a1827cf`
Purpose: tiny binary control seed; symbols: minimal bytes; risk: parser entry robustness; study: micro.

### `f397375053f42c90a0a9305eaf8d2d9c2bb880bb`
Purpose: tiny repeated length/value frame; symbols: repeating short counters; risk: loop/underflow in tiny control parser; study: micro loop seed.

### `f40b0d4d6c700ff2186b23307c5defca8d061490`
Purpose: short DTLS-like control record; symbols: `16 03 35` and tiny params; risk: version/path discrimination; study: DTLS/TLS branch check.

### `f42d7a0c67194f3c10764be3c8c2f631e7504f58`
Purpose: sparse placeholder hello with large random blob placeholder; symbols: many zeros and `0x02` runs; risk: degenerate schema and large opaque fields; study: strictness+size test.

### `f42f18eb114d11a1fb087f9b9294b959a6d31361`
Purpose: short hello followed by very large random certificate-like blob; symbols: compact handshake then huge binary tail; risk: handoff from hello parser to cert parsing with malformed sizes; study: memory safety high priority.

### `f44c97a0c6d0127c9b952a328cbbea9cc4b51a8f`
Purpose: duplicate of multi-concatenated hello stress family (`ec0b...`); symbols: repeated full sequences and POS marker; risk: reentrant parse loops; study: regression reproducibility.

### `f4a4858700c8f40b82e674cc7e5b3a94b0f474c1`
Purpose: gigantic high-entropy/noise seed with occasional TLS markers; symbols: huge randomized/padded regions; risk: long-running parser scans and corner-case allocator behavior; study: timeout/OOM sentinel seed.

### `f5007cfd1c3b846c4a820f13ddc60e3ebe7275e9`
Purpose: deeply concatenated malformed handshakes + bytewise fragment tail; symbols: repeated negotiation matrices and long tiny-record chain; risk: extreme state desync and parser recovery failures; study: top-priority complex seed.

### `f5a66670e59ade1d804da2dd8220424053f55acc`
Purpose: large opaque payload with boundary-like numeric inserts; symbols: `15785...`, `446744073709551615`; risk: integer and memory stress; study: perf+arith combo.

### `f5b4c59fd733b02301e2bcf892b8f50f2ed1be84`
Purpose: tiny mixed alert/control fragment; symbols: few bytes, malformed headers; risk: tiny-path robustness; study: micro regression.

### `f5b69a7ad167a1590f45ad9177c0ee51509ef46b`
Purpose: short mostly-valid hello + app-data and alert tail; symbols: `BBBB...` encrypted chunk; risk: transition to app-data with malformed state; study: lifecycle edge.

### `f5d1ef201bb28e59ec06a9c902010c90b862ae2b`
Purpose: max-int + giant `W/N/u/m` runs; symbols: huge printable flood; risk: memory/time and scanner overhead; study: large-input stress.

### `f5d7c2629c27282eea6f6510a29671b5b4fef9c9`
Purpose: tiny cipher-list/control fragment; symbols: short `0x01xx` tokens; risk: partial vector decode; study: minimized list stress.

### `f5d899fad4b9cea1c8d7c17a09906d9a438dbc34`
Purpose: duplicated patterned flood + duplicated header block; symbols: repeated `z` runs and repeated hello prefix; risk: parser reentry on repeated malformed frames; study: dedup/replay handling.

### `f69f13edd6b8e82f7b85e48f68f139f2e879d1db`
Purpose: short DTLS-like seed with abrupt binary tail; symbols: compact control frames; risk: datagram parser truncation; study: small DTLS negative.

### `f6a884d41a63f57126893bc6f247f99ac08d0351`
Purpose: cert-keyword/OID injection (`DSAPrivateKey`, `2.5.29.19`); symbols: pseudo-cert textual fields; risk: certificate parser confusion and robustness; study: key/cert label handling.

### `f6ab3059e6608d2fad636daf22465e68d1bfe9f3`
Purpose: short malformed hello with odd SNI bytes; symbols: tiny ext vectors and corrupted host token; risk: hostname parse safety; study: compact semantic mutation.

### `f6c23dc27de2265b5e8df20ebe4642e7fcdb62ac`
Purpose: hybrid full hello + appended bytewise fragment stream + DTLS snippet; symbols: mixed protocol markers and fragmented tail; risk: protocol branch confusion and state pollution; study: cross-branch robustness.

### `f70f5285e477f6b1bc9e9331d91c432018e6de92`
Purpose: overflow-themed malformed placeholder hello; symbols: `844674...`, duplicated ext fragments; risk: numeric and schema validation; study: arithmetic mutation.

### `f745267620e7f79eaccd8b47cebc2c3efbada834`
Purpose: huge repeated pseudo-record stream (truncated variant of `ca3a...`/`f745` family); symbols: `XTXXX`, `PUT/RUT`; risk: parser desync/timeouts; study: large streaming-noise benchmark.

### `f79d9aba630123e0bd48e9eb5f560357e794993a`
Purpose: max-int + long custom token payload with hashes; symbols: long `d...` and `u...` runs; risk: large opaque data with semantic-looking substrings; study: cert-text+overflow mix.

### `f7e4b6bae3169ff02b8b486691d2faf09ba62e97`
Purpose: DTLS-ish control + custom marker payload (`CONN9`, `TX`); symbols: mixed control words and short records; risk: uncommon control-flow branches; study: state machine oddities.

### `f7ef213841d7b052e5fc555769836f609d4392d2`
Purpose: corrupted hello with repeated cipher tuples and odd ext strings (`bar`); symbols: duplicated suite groups, malformed lengths; risk: ext parser confusion; study: grammar perturbation seed.

### `f8599372c86bf5fa8751f9cd7299bc4df14dfe3b`
Purpose: same family as `e283...` with small field variation (`Rest`); symbols: valid-ish hello then malformed follow-up; risk: state reset and sequencing; study: differential variant.

### `f8a620a5a3d4aff49c4d4516ab566a7eb3996776`
Purpose: giant repeated cipher-list fragment (`0x01xx` flood); symbols: long monotonic suite codes; risk: list length and complexity handling; study: vector stress (shorter than `e630...`).

### `f8af2b3d15ea016a0a7450915aa515399d6fa182`
Purpose: duplicate huge opaque payload family (`d570...`/`f5a666...`); symbols: `E/k/F` runs and long zeros; risk: performance/memory stress; study: reproducibility.

### `f8d2abf148b80edd1741d54e395034d8815ff04b`
Purpose: short hello with malformed group/sig bytes; symbols: compact vectors with odd values; risk: semantic ext validation; study: small negative case.

### `f9185b7af4e67fd6f955d376726dc9602ae14f9d`
Purpose: rich TLS1.3-like with malformed ext sizes and post-handshake records; symbols: `localhost`, multiple follow-up records; risk: multi-record sequencing and ext length mismatches; study: high-value semantic seed.

### `f948c8bc5a8fdb604b0019109c75abbbfbdd43e2`
Purpose: tiny alert/control mutation with `test` fragment; symbols: short `15 03 03` and small text; risk: alert parser bounds; study: minimized alert seed.

### `fa063e862fde789e2ad537a42bff0d3d0e31961f`
Purpose: tiny repeated handshake-fragment sequence; symbols: several `16 03 03 00 01` chunks; risk: repeated micro-record handling; study: fragment-loop test.

### `fa23efa74db104b84b8c25734821e2ca2a82044a`
Purpose: short hello variant with altered host token; symbols: compact ext vectors and corrupted `test`; risk: hostname parsing under corruption; study: small semantic variant.

### `fa25a7b12ef132ab2c5f1fa6e519ac83724c842e`
Purpose: max-int + huge `p/F` patterned payload; symbols: large repeated classes and hash-like tail; risk: memory/time and parser desync; study: long opaque stress.

### `faba627bc892ea07a165aadac8c440ea9df7f356`
Purpose: repeated alert short-record corpus (duplicate family of `d151...`); symbols: many `15 03 03 00 05`; risk: alert-loop behavior; study: abort path stability.

### `fae4c7d3dbb08b0b22ac12f46a0a42930ad34e26`
Purpose: tiny malformed hello with early ext corruption; symbols: short payload and abrupt `:` terminator; risk: short-read and malformed ext lengths; study: compact negative.

### `fb2d7d892e9bcae2a612abd510f3a0ae8b716576`
Purpose: split tiny records with marker words (`NEONCOC...`, `HEAD`); symbols: ascii markers in TLS envelopes; risk: parser handling of structured-noise payloads; study: same family as `d5e08...`.

### `fb5dd9110bca8bdf986d56db4027e1dc186cac79`
Purpose: short hello with minor field corruption (`tesx`); symbols: compact ext list; risk: length/value mismatch in small records; study: minimized semantic mutation.

### `fc0751811916228c5ffff85eaf6c31e5f033b671`
Purpose: max-int + very long `8/u` runs and hash tail; symbols: huge repeated payload; risk: memory/time, overflow interplay; study: large-input performance seed.

### `fc7c0b45173c2a10d5e04eba54629a0d3e6ce2ca`
Purpose: patterned flood with duplicated motif sections; symbols: repeated `o/g` blocks and control trailer; risk: parser loops and buffering; study: compare with `fc8...`.

### `fc8baf883ff11561bee96f6aec69ed74f0eee2e0`
Purpose: repeated malformed header prefixes with huge `9` run; symbols: many duplicated start fragments and absurd numeric block; risk: incremental parse confusion and integer handling; study: header-replay stress.

### `fca8587fe299fae9f8aaa645887b6a92427415a8`
Purpose: placeholder hello with heavy `v/C/2` runs; symbols: long printable repetitions; risk: large opaque data and malformed field transitions; study: payload-flood variant.

### `fcbde523337a0e68573d2963b59ec6500219d68e`
Purpose: long `l/m/B` patterned cert-like payload; symbols: malformed extension fields and long repeats; risk: memory/time and parser strictness; study: opaque-body stress.

### `fcee2012a29610d93d02909b23129edde05abb31`
Purpose: OID `2.5.29.35` text payload variant (`L` runs); symbols: large literals and sparse structure; risk: cert extension path handling; study: same family as `c505...`.

### `fcf55237a608cb39b22047e0f45751fa16404eeb`
Purpose: moderately malformed cipher/ext hello with altered version/suite bytes; symbols: odd `0x2a`/mask patterns and `????` tail; risk: parser assumptions on suite/ext legality; study: negotiation validator.

### `fd01d16bd9a17439c8f9cfa8799ada587cf837a4`
Purpose: cert-text flood with punctuation run insertion; symbols: `JJJ...`, long `\x1f` runs, hash/OID-like fields; risk: long-field handling and parser drift; study: adversarial payload mix.

### `fd36ea6fb95dbc95d5ede6396c0b2634cbc0ce32`
Purpose: duplicate hash-tail cert payload with repeated blocks; symbols: repeated `d448...Z58...`; risk: repeated-field loops and memory use; study: deterministic duplicate.

### `fda02916c09f32415baa9551493ccd9e8586756f`
Purpose: highly malformed binary control stream with repeated `V` fields; symbols: many fixed-length placeholders and one embedded hello start; risk: low-level binary parser robustness; study: non-grammar stress input.

### `fe2681d2f547cfbd520511e4facd387af76df6fb`
Purpose: overflow + OID/cert token mixed seed; symbols: `1.2.840.10045`, `446744073709551615`, hash tails; risk: numeric and cert parser overlap; study: arithmetic+OID hybrid.

### `fe284f96cca855a65f8f4ea0d22d82ee807ab0c4`
Purpose: tiny malformed frame; symbols: few bytes only; risk: entry-point bounds; study: micro seed.

### `fe33096ae56665411964977d40af964468327978`
Purpose: tiny alert/control sequence; symbols: short `14/15/16` style records; risk: control-path parsing; study: minimal alert-chain case.

### `ff06855a81f6157ddf5d7a486f1afbe64c22c1bf`
Purpose: patterned flood with duplicated header prefix blocks; symbols: repeated `o/g/V/W` motifs and duplicated short headers; risk: replayed malformed headers and parser resync; study: long noisy replay seed.

### `ff489238d67d1de1b57b5ec9fc4f1c35c38b3b03`
Purpose: malformed TLS1.2-ish hello with broken cipher/ext composition; symbols: corrupted suites and short trailing control bytes; risk: negotiation parser robustness under invalid mixes; study: compact chaos seed.

### `ff666915f4b3ef176dc6e192464150cf5a09f5e0`
Purpose: huge cipher-list flood appended after normal hello prelude; symbols: long monotonic `0x01xx` sequences + inserted fragment-chain bytes; risk: vector-limit and mixed-structure parse safety; study: list stress + truncation combo.

### `ffcf3ed49f07fad1216b9632c20612fdca08d09f`
Purpose: extreme TLS1.3 cipher permutation chaos with repeated negotiation blocks and marker injections (`HEAD`); symbols: many duplicated suite groups and malformed transitions; risk: state explosion and parser desync; study: top-priority complex seed.

### `ffd67155f707e11c86047504beefca0889153c2a`
Purpose: large opaque payload with `Q/4/j` classes in a hello wrapper; symbols: long repeats + trailing structure; risk: memory/time pressure and parser drift; study: long-body robustness seed.

---

If you want, I can do a second pass that deduplicates this group into mutation families with explicit “parent seed -> child delta” mapping for easier corpus minimization.

