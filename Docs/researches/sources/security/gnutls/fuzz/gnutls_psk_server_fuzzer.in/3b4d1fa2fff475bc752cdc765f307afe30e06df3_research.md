# Research: sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3b4d1fa2fff475bc752cdc765f307afe30e06df3

Source group: `group-026577-6b345839686d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/294b776cda362d0ce7034bbc91056570848b7fbc`
- **Purpose:** Extreme-size corpus seed for PSK server parser stress (very long, mostly high-byte/padded payload).
- **Important symbols/config:** Starts with TLS record-like bytes (`16 03 03`), then massive repeated/pseudo-random blocks and many embedded length-looking fields.
- **Dependencies / integration role:** Exercises deep record/handshake length handling in `gnutls_psk_server_fuzzer` and lower TLS decode paths.
- **Risks / study notes:** High value for OOM, integer overflow, and quadratic parsing checks; difficult to minimize manually due sheer size.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2952166738ea3eb1732dc60268a3cac1ad6dcb57`
- **Purpose:** Structured ClientHello-like seed with obvious numeric-string mutations.
- **Important symbols/config:** Contains `1844674)073709551615`, hostname-ish `000000/000...`, long repeated `p/u/7` runs, and trailing short record.
- **Dependencies / integration role:** Targets parsing of decimal-like fields embedded in binary handshake data.
- **Risks / study notes:** Good for mixed text/binary parser confusion and signed/unsigned conversion edge cases.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/29aaa16c6144199390f42cef60f33abb0a525781`
- **Purpose:** Corrupted ClientHello variant with malformed version/cipher/extension fields.
- **Important symbols/config:** Includes huge `184467440737095...`-style number, duplicated fragments, mid-stream TLS record boundary insertion (`16 03 01`).
- **Dependencies / integration role:** Exercises state transitions when a second record appears during malformed extension parsing.
- **Risks / study notes:** Useful for desync bugs between record and handshake layers.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/29cab86971fbc7ab15fad5a5fd6964d600ef422e`
- **Purpose:** Compact malformed ClientHello with realistic extension block shape.
- **Important symbols/config:** SNI-like text `lmcilhoso`, extension ids and lengths present but inconsistent.
- **Dependencies / integration role:** Hits extension dispatch with partial/garbled payloads.
- **Risks / study notes:** Good candidate for bounds-check audits in extension parsers.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/29d7233220be876ee3b30094d0e1b5b24385937f`
- **Purpose:** Near-valid TLS 1.2 handshake + follow-up records.
- **Important symbols/config:** Contains `localhost`, `test`, multiple TLS record types including app/alert-like tails.
- **Dependencies / integration role:** Valuable baseline seed that reaches deeper handshake paths before mutation failure.
- **Risks / study notes:** Good anchor for minimization and differential fuzzing.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2a35544e29a1f2f71351678b1b2dd1c1c8653298`
- **Purpose:** Text-heavy synthetic ClientHello/PSK blob.
- **Important symbols/config:** Repeated `Q/4/j/0` runs and long zero blocks around key-like hex strings.
- **Dependencies / integration role:** Tests parser behavior when binary fields are replaced with printable blocks.
- **Risks / study notes:** Useful for memcpy/strlen misuse detection in binary contexts.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2ab0553f18da00c14f996746b66ae35255d2627a`
- **Purpose:** Mutated handshake with altered SNI (`lQERFORMANC`) and cryptic tail.
- **Important symbols/config:** Record framing mostly intact, selected bytes in extension/cipher data flipped.
- **Dependencies / integration role:** Targets extension validation and name parsing.
- **Risks / study notes:** Checks for acceptance of malformed hostnames and bad extension order.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2afd23cd91700803efc377badfa55dfb6a4b7c37`
- **Purpose:** Repeated tiny TLS fragments; record-layer stress input.
- **Important symbols/config:** Many `16 03 01 00 01`-like patterns and repeated short malformed records.
- **Dependencies / integration role:** Exercises record loop handling and reassembly assumptions.
- **Risks / study notes:** High value for infinite-loop and partial-read bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2b49affd017c45506532650315f7366777652daa`
- **Purpose:** Structured numeric/hex-heavy handshake mutation.
- **Important symbols/config:** Embedded hex-ish identifiers plus long `G` runs and malformed identity blocks.
- **Dependencies / integration role:** Likely targets PSK identity and supplemental field parsing.
- **Risks / study notes:** Useful for length-vs-content mismatch checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2b9a157c7065144ce5221d0a5725545900052196`
- **Purpose:** ClientHello-like seed with corrupted hostname (`lSUHTEBDHE`).
- **Important symbols/config:** Normal extension skeleton but mutated signature/cipher bytes and long garbage tail.
- **Dependencies / integration role:** Exercises extension list and post-ClientHello processing.
- **Risks / study notes:** Good for crash reproduction where parse succeeds then fails late.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2c0572d8e1708ae25ae2c2c0ff2938f064119b23`
- **Purpose:** Similar to above but SNI `lPERFORMANC`.
- **Important symbols/config:** Mostly canonical layout with targeted string and field-byte corruption.
- **Dependencies / integration role:** Covers hostname parsing + cipher/signature list validation.
- **Risks / study notes:** Good for logic bugs in extension content checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2c24553a0ab7094f95d0af2a70cd86ae6e08842b`
- **Purpose:** Duplicated/overlapping extension block mutation.
- **Important symbols/config:** Repeats extension segments (`RFSRERFORM` / `PFSRERFORM`) with conflicting lengths.
- **Dependencies / integration role:** Targets parser behavior on duplicate/overlapping extensions.
- **Risks / study notes:** High risk area for double-parse or stale pointer use.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2c5afa9d0e6677d1688222b44b3e22557f260007`
- **Purpose:** Very large TLS 1.3-ish cipher-list stress case.
- **Important symbols/config:** Dense repetitions of cipher IDs (`c02f`, `c02b`, `cca9`-like patterns), repeated subrecords, long duplicated blocks.
- **Dependencies / integration role:** Exercises cipher suite enumeration and extension scanning under high duplication.
- **Risks / study notes:** Good for parser complexity and deduplication-path bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2cbbd4cda870e8340932304add5371a3ac54d4d8`
- **Purpose:** High-quality realistic TLS 1.3 ClientHello + follow-up traffic.
- **Important symbols/config:** Includes many modern ciphers/groups/signature algs, `localhost`, `test`, key-share-like blob.
- **Dependencies / integration role:** Likely reaches deepest valid server-handshake code in this corpus subset.
- **Risks / study notes:** Prime seed for mutation-based deep coverage expansion.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2d203f7ed8a9c30ce5d51f863ec0049fa4204dfb`
- **Purpose:** Mostly-valid handshake with small hostname typo (`lscalhost`) and short follow-ups.
- **Important symbols/config:** Includes `test`, multiple record types.
- **Dependencies / integration role:** Transition coverage across ClientHello -> server response expectations.
- **Risks / study notes:** Useful for subtle validation-path failures.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2d41b52788302d4b89291441ee71de8542bad271`
- **Purpose:** Variant of `2b49...` with shifted repeated blocks.
- **Important symbols/config:** Same numeric/hex scaffolding, `G` runs, altered offset/duplication pattern.
- **Dependencies / integration role:** Differential mutation around same parser paths.
- **Risks / study notes:** Helps detect non-deterministic crashes tied to alignment/offset.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2d58735d40fb4894aaec238bfc1554649966e450`
- **Purpose:** Compact malformed ClientHello with extension-byte corruption.
- **Important symbols/config:** Hostname `localho1t`, odd extension type ordering and suspicious bitfields.
- **Dependencies / integration role:** Exercises tolerant/strict parsing boundaries.
- **Risks / study notes:** Good for off-by-one in extension parsing.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2e2982eae6cb892e2340386c354b000431f283fd`
- **Purpose:** Minimal/truncated extension-only fragment.
- **Important symbols/config:** Tiny blob with group/signature-like bytes only.
- **Dependencies / integration role:** Tests early reject paths before full ClientHello exists.
- **Risks / study notes:** Useful for fast-path validation and parser entry preconditions.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2e4651dfda80200643ad8ea05791bd769ba321e2`
- **Purpose:** Short malformed ClientHello with sparse extension set.
- **Important symbols/config:** Contains tiny hostname-like token (`w*rt`) and invalid group/format bytes.
- **Dependencies / integration role:** Covers small-input parse logic.
- **Risks / study notes:** Good for zero-length and tiny-length edge cases.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2e4d8f4a9ab0633b217927774cbbd244711e22e9`
- **Purpose:** Text-heavy large seed with mixed hex and repeated `B`.
- **Important symbols/config:** Long zero runs, injected `c800e7...` token, malformed tail.
- **Dependencies / integration role:** Stresses parser when identity material is printable/structured text.
- **Risks / study notes:** Can expose accidental text assumptions in binary decoding.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2e771a571171480ceafe2642e94c34d3c5c5fa94`
- **Purpose:** Mutated near-valid handshake; long corrupted post-handshake data.
- **Important symbols/config:** Hostname `VVcalhoVt`; extension list mostly preserved.
- **Dependencies / integration role:** Exercises path where ClientHello parses, later record fails.
- **Risks / study notes:** Good for state cleanup bugs after partial success.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2ec23407e3d1dceef8f706d22a42864a5a5c89f3`
- **Purpose:** Deliberate duplicate/misaligned extension sections.
- **Important symbols/config:** Repeated extension headers and malformed lengths with `kkkalhost`.
- **Dependencies / integration role:** Hits duplicate-extension and continuation parsing.
- **Risks / study notes:** Potential for parser re-entry and buffer overlap errors.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2ee1f8da0fd9dd799032bc7b23670627e1740231`
- **Purpose:** Compact handshake with unusual extension id `0x004b`.
- **Important symbols/config:** `uest` token, reordered extension block, truncated ending.
- **Dependencies / integration role:** Adds uncommon-extension coverage.
- **Risks / study notes:** Good for unknown/unsupported extension handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2ef035698fe6de277d738e572514b6b1a44b5f8f`
- **Purpose:** Mixed valid and injected ASCII token `ECDH` inside extension region.
- **Important symbols/config:** Mid-handshake text insertion plus multiple record transitions.
- **Dependencies / integration role:** Exercises parser robustness against semantic-field contamination.
- **Risks / study notes:** Can expose logic that trusts extension-type/content coupling too early.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2ef9863142ef49270b7197f715838c767947a69c`
- **Purpose:** Header-corruption variant with nulled random bytes.
- **Important symbols/config:** Hostname `jocajjost`, altered cipher list flags, malformed signature bytes.
- **Dependencies / integration role:** Tests tolerance of broken random/session-id fields.
- **Risks / study notes:** Useful for uninitialized-state paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2efda1c86492dc49da076f7292e87294ccdc5bb1`
- **Purpose:** Short seed with partial duplicated random bytes inside extensions.
- **Important symbols/config:** Includes embedded fragments from handshake random in extension payload.
- **Dependencies / integration role:** Stress-tests parser separation of fixed and variable fields.
- **Risks / study notes:** Good for parser confusion and offset miscalculation.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2f0d9e27afe04c0e473777dc497f1d3b87f5dc6f`
- **Purpose:** Near-valid handshake with altered cipher/extension bytes and abrupt tail.
- **Important symbols/config:** Hostname `localhost`; odd extension compression near end.
- **Dependencies / integration role:** Exercises normal entry path with malformed conclusion.
- **Risks / study notes:** Useful for post-parse integrity checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2f47bece903479fac36f2f60b5e88a6f69766a52`
- **Purpose:** Realistic handshake followed by encrypted-like payload.
- **Important symbols/config:** `localhojt`, `test`, and large binary block in subsequent record.
- **Dependencies / integration role:** Covers transition into key-exchange/application record processing.
- **Risks / study notes:** Valuable for record-state machine and MAC/decrypt error paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2f5d85e3589178f65a1853f11cc36a552fa762e0`
- **Purpose:** Tiny malformed handshake/control fragment.
- **Important symbols/config:** Contains minimal length fields and abrupt stop.
- **Dependencies / integration role:** Exercises immediate reject logic.
- **Risks / study notes:** Good for null deref / short-read guards.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/2f656c4c665b40985837c1dab5a44be781704451`
- **Purpose:** Near-valid hello with small field corruption.
- **Important symbols/config:** Hostname `local8ost`; altered supported-group/signature bytes.
- **Dependencies / integration role:** Targeted mutation on extension values while structure remains valid.
- **Risks / study notes:** Useful for semantic validators rather than framing checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3081f550b11083b565e3312e70516b31dbe51444`
- **Purpose:** Numeric-overflow-themed synthetic handshake.
- **Important symbols/config:** Repeats `4073709551615`, dense `0x1d` values, malformed extension lists.
- **Dependencies / integration role:** Stresses integer parsing and list-length accounting.
- **Risks / study notes:** Strong candidate for signed/unsigned bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3089558829ca5e7a7f08e1254b82dfff7f29cf9d`
- **Purpose:** Header and extension-id corruption with short trailing record.
- **Important symbols/config:** Hostname `localhozt`; abnormal extension type bytes.
- **Dependencies / integration role:** Tests extension switch defaults.
- **Risks / study notes:** Useful for invalid enum handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/30c35967ff13456c04adf717f4e576134fa0fb90`
- **Purpose:** Large text-run mutation around PSK/cert-like fields.
- **Important symbols/config:** Includes `18446744073709551615`, long `u/h` runs, trailing hex token.
- **Dependencies / integration role:** Stress of content parsers after successful framing.
- **Risks / study notes:** Good for allocation sizing and parser drift.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/312b1e2cadd51d0871cb6600b90c078d80e9d90c`
- **Purpose:** Heavily symbolic text mutation with marker characters (`-`, `i`, `p`, `q`).
- **Important symbols/config:** Mixed with hex-ish blobs and extra embedded record bytes.
- **Dependencies / integration role:** Exercises robustness against mostly-nonbinary payloads.
- **Risks / study notes:** Detects accidental string assumptions in binary paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3150ea51c245fd8eb19ab5561be9f621455855b8`
- **Purpose:** Malformed ClientHello + large all-`C` payload block.
- **Important symbols/config:** Host token `CCCCCC!C`, abnormal extension IDs, fake follow-up data.
- **Dependencies / integration role:** Tests post-hello record handling with attacker-controlled bulk bytes.
- **Risks / study notes:** Good for parser state carryover bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3208548e04b0d8676a1766ab82a484f6743b4095`
- **Purpose:** Structured seed with explicit curve-like token `1.3.132.0.33` and `NONE`.
- **Important symbols/config:** Repeated `R`, large zero padding, mixed key-like strings.
- **Dependencies / integration role:** Targets named-group / algorithm text contamination paths.
- **Risks / study notes:** Useful for mismatch between numeric group IDs and textual artifacts.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/32198d665704a4a4f4b64544377e2c8bd21d2476`
- **Purpose:** Huge mostly-garbage long input with sparse TLS-like markers.
- **Important symbols/config:** Starts `16 03 00 09...`, then massive repeated filler and occasional delimiter bytes.
- **Dependencies / integration role:** Maximal stress for streaming parser and resource limits.
- **Risks / study notes:** High OOM/time complexity relevance; keep for robustness.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3261102d5a2626605b01105710f3c7329c84b211`
- **Purpose:** Repeated concatenation of malformed ClientHello fragments.
- **Important symbols/config:** Multiple partial `16 03` starts, duplicated random bytes, nested corruption.
- **Dependencies / integration role:** Exercises parser resynchronization across repeated broken records.
- **Risks / study notes:** Good for loop/rollback bugs and stale-state reuse.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/326dbd74c630e50581a221d285df295a1ed0db84`
- **Purpose:** Short synthetic client hello with version-switch corruption.
- **Important symbols/config:** Two record starts (`16 03 00...` then `16 03 01...`), numeric text and `hhhh`.
- **Dependencies / integration role:** Covers abrupt protocol-version changes mid-stream.
- **Risks / study notes:** Useful for downgrade/compatibility-path hardening.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/328554c47c23e43da89f5462b5895f2fcb5ddf24`
- **Purpose:** Hostname/cipher-name text injection (`lECDHE-PC`).
- **Important symbols/config:** Mostly valid structure with truncated trailing records.
- **Dependencies / integration role:** Tests name parsing and cipher-suite validation coupling.
- **Risks / study notes:** Good for branch coverage around unsupported suite naming.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/32b4dfc588432e53cf1bf59945c31c6e859cf6ed`
- **Purpose:** Repeated tiny TLS 1.2 application-data-like records.
- **Important symbols/config:** Pattern `16 03 03 00 0a ...`.
- **Dependencies / integration role:** Record-layer loop and short-packet handling.
- **Risks / study notes:** Good for EOF and repeated-small-record behavior.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/32d3928b59aea8358559f9639524d8e053072633`
- **Purpose:** Near-valid hello followed by many repeated short records.
- **Important symbols/config:** `localhost`, modified extension block, repeated `16 03 03 00 1a` tails.
- **Dependencies / integration role:** Stresses transition from hello parse to repeated post-handshake record parsing.
- **Risks / study notes:** Useful for memory growth and repeated-state cleanup checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3346cbf29df1b982ee76f0bf36150d03feae6868`
- **Purpose:** Handshake with abnormal cipher bytes and huge `L`-filled payload.
- **Important symbols/config:** `localhost`, injected large literal block inside record.
- **Dependencies / integration role:** Tests payload length accounting with large homogeneous data.
- **Risks / study notes:** Good for compression/decompression and copy loops.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3394274cb75f7b429764bb710528ee5d465b6855`
- **Purpose:** Header mutation replacing version bytes with `AEAD` text.
- **Important symbols/config:** Corrupted initial record, duplicated small trailing records.
- **Dependencies / integration role:** Early parser rejection and fallback paths.
- **Risks / study notes:** Useful for strict header validation coverage.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/33bef85c2ddd17db1eaedc6ae8acfb44ed76f7fb`
- **Purpose:** Composite seed containing two concatenated handshake scenarios.
- **Important symbols/config:** First has very long zero payload; second starts fresh with `oocalhost`.
- **Dependencies / integration role:** Exercises multi-session-in-one-input handling.
- **Risks / study notes:** Good for state reset between consecutive handshakes.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/33c4ff2c2046e6e93b9fab133a409c6c4a6c3823`
- **Purpose:** Minimal 4-byte-ish malformed fragment.
- **Important symbols/config:** No complete TLS framing.
- **Dependencies / integration role:** Fast-fail path only.
- **Risks / study notes:** Useful sanity seed for immediate parser guards.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/33d39b7a55b4ef71fed9ccd7d1c614e513280c40`
- **Purpose:** Repeated tiny record sequence with one corrupted record type (`2e 03 01` style).
- **Important symbols/config:** Alternates between well-known tiny malformed chunks.
- **Dependencies / integration role:** Record resync logic.
- **Risks / study notes:** Good for malformed-type dispatch handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/33e41b157f8af6d113c177bfcef0200bacccdfa4`
- **Purpose:** Text-mutated synthetic hello with algorithm/version typos.
- **Important symbols/config:** `013..95.3.3.290004`, long `z/o/g` runs.
- **Dependencies / integration role:** Parser robustness against malformed textual identifiers in binary fields.
- **Risks / study notes:** Detects fragile pattern-matching assumptions.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/341dbd0d40b483f52000934814ac943019893d60`
- **Purpose:** Massive repetition of one extension/record fragment.
- **Important symbols/config:** Hundreds of repeated `01 06`-like chunks plus occasional `test` markers.
- **Dependencies / integration role:** Stresses repeated-extension parse loops.
- **Risks / study notes:** High for algorithmic complexity and unbounded loop counters.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/35ba7e1b9716338a25acd102252cf7d6fa6625da`
- **Purpose:** Mutated handshake with partial binary replacement by `I`.
- **Important symbols/config:** Corrupted random/cipher bytes, malformed host-like field.
- **Dependencies / integration role:** Tests parsing when binary regions become repeated literals.
- **Risks / study notes:** Good for parser assumptions about entropy/random field format.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3632210a5d5e55267660bf62bcd3b48986e41eae`
- **Purpose:** Version-byte mutation (`16 03 41`) and duplicated short hello skeleton.
- **Important symbols/config:** Repeated tiny handshake with `uest`.
- **Dependencies / integration role:** Protocol-version reject path coverage.
- **Risks / study notes:** Useful for fallback behavior with unknown versions.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3712c428bbf6781611f0ce06d92c06325d4303cb`
- **Purpose:** Similar to `3150...` with extended `C` payload.
- **Important symbols/config:** Host/cipher corruption and bulk literal tail.
- **Dependencies / integration role:** Post-hello bulk record parsing stress.
- **Risks / study notes:** Good for copy/validation length mismatches.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/374b12774e9d7721bd47d638ba46dbd1d9234e8e`
- **Purpose:** Very short control/record fragment.
- **Important symbols/config:** Contains one short `16 03 03 00 08` section.
- **Dependencies / integration role:** Entry-level record parse checks.
- **Risks / study notes:** Edge case for truncated framed input.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/376f2d048d3bae588427483579215d1b5230a3b5`
- **Purpose:** Text-heavy variant of `33e41b...` with `X/W/G/o` runs.
- **Important symbols/config:** Corrupted numbers and repeated symbolic blocks.
- **Dependencies / integration role:** Similar semantic corruption path coverage.
- **Risks / study notes:** Useful for fuzzing parser behavior under repetitive high-ASCII patterns.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3798767970e59f471d50269223fac04947c45100`
- **Purpose:** Near-valid hello with `MAC-NUNL` injection.
- **Important symbols/config:** Standard extension list + tiny follow-up record.
- **Dependencies / integration role:** Tests handling of weird SNI/identity strings.
- **Risks / study notes:** May trigger name-based policy branches.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/379c91a05f26c74e37c71196d02fbe61ed2c49e3`
- **Purpose:** Large structured seed with textual algorithm markers (`NOFE`, `NONE`).
- **Important symbols/config:** Long `A` runs, named-group string, hex-like key tokens.
- **Dependencies / integration role:** Exercises deep parsing of identity/group material.
- **Risks / study notes:** Good for mismatched-field semantic checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/37a9fce812c24486e2fc333a2f1c9cfd5474b5c0`
- **Purpose:** Handshake with heavily corrupted random/length bytes.
- **Important symbols/config:** Host `yycylsoht`, malformed extension layout and duplicated extension header.
- **Dependencies / integration role:** Tests parser recovery from early random-field damage.
- **Risks / study notes:** Good for error path reliability.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/37b119eba51d03f0298b239bdb362e8acc83858d`
- **Purpose:** Near-valid hello with one bad extension byte and short tail.
- **Important symbols/config:** `localh9st`, altered extension list delimiter (`'`).
- **Dependencies / integration role:** Semantic extension validation.
- **Risks / study notes:** Useful for malformed extension flag handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/39118bb2dbc5f2374cb5bf886afa729c482a3f40`
- **Purpose:** Text-injection around key material names (`PrivateKey`, `DSAPrivateKey`).
- **Important symbols/config:** Synthetic hello with certificate/key strings in payload.
- **Dependencies / integration role:** Targets code paths that parse or log identity-related content.
- **Risks / study notes:** Good for confusion between key-label text and binary structures.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/39202e72ae8cece1e8242ca5527be6d2b9979bf6`
- **Purpose:** Corrupted hello with unusual flags and malformed lengths.
- **Important symbols/config:** Host `localhto…`, extension-type `0x007f` inserted, many high-byte runs.
- **Dependencies / integration role:** Unknown-extension and malformed-length branches.
- **Risks / study notes:** Good for parser robustness under invalid extension ids.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/39802b2fcdbfa057030c0aad8f414e13dee7dc39`
- **Purpose:** Tiny malformed extension chunk.
- **Important symbols/config:** Contains length/type bytes plus random trailer.
- **Dependencies / integration role:** Early parse rejection path.
- **Risks / study notes:** Short-input crash guard coverage.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/398040a129e04cc10b411e06b1881bd055b7ee36`
- **Purpose:** Similar to `37a9...` corrupted hello variant.
- **Important symbols/config:** Host `yocalsoht`, malformed random and extension duplication.
- **Dependencies / integration role:** Validates deterministic handling of close variants.
- **Risks / study notes:** Good for regression triage of related crashes.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3a78dba5a41bb0c17d5aef3c652e5c45c5764e63`
- **Purpose:** Composite seed mixing synthetic hello and realistic short handshake.
- **Important symbols/config:** Long `S` run, then separate `16 03 01` block with `test`.
- **Dependencies / integration role:** Multi-pattern coverage: text-heavy + semi-valid binary.
- **Risks / study notes:** Useful corpus bridge for mutation engines.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3b4d1fa2fff475bc752cdc765f307afe30e06df3`
- **Purpose:** Extreme repetition of tiny TLS 1.2 record fragments.
- **Important symbols/config:** Endless `16 03 03 00 0a ...` sequences with occasional altered bytes.
- **Dependencies / integration role:** Record-loop and throughput stress.
- **Risks / study notes:** Strong for detecting pathological loop behavior and CPU blowups.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3b8065748b48e949bd09ddbd1dbc0488634b667e`
- **Purpose:** Near-valid handshake with corrupted extension payload and binary tail.
- **Important symbols/config:** Host-like `lBUITEB19`, odd signature bytes, large encrypted-like tail.
- **Dependencies / integration role:** Covers late-stage parse/decrypt error handling.
- **Risks / study notes:** Useful for memory safety in error unwind.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3b8e1610a628704028f0867db5adea87123caadc`
- **Purpose:** Handshake with malformed lengths including oversized hostname field.
- **Important symbols/config:** Host `qocqlhoqt`, extension list mostly canonical, abrupt embedded start.
- **Dependencies / integration role:** Length validation in SNI and record continuation.
- **Risks / study notes:** Good for over-read/under-read boundary checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3bbf12fbfb5f8b1efad7d30ff4ce6662ad2852d6`
- **Purpose:** Numeric overflow themed synthetic seed.
- **Important symbols/config:** `18446744073761595015`, many `9/6/Z/j/k/y` runs.
- **Dependencies / integration role:** Integer and length parsing stress.
- **Risks / study notes:** Good candidate for arithmetic sanitizer builds.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3c4059957a1d7cdb266a886222d2c114905552ec`
- **Purpose:** Handshake with altered cipher list and longer follow-up.
- **Important symbols/config:** Host `lwcalhwww:`, includes `test`, malformed continuation record.
- **Dependencies / integration role:** Tracks parsing beyond initial hello into additional records.
- **Risks / study notes:** Useful for chained-record state correctness.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3c80fbb718ed9de76bca7939741edf30331a9112`
- **Purpose:** Minimal malformed control fragment.
- **Important symbols/config:** Very short data with impossible lengths.
- **Dependencies / integration role:** Immediate reject code.
- **Risks / study notes:** Tiny-input robustness.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3cb4dd7ed6287688590a004957dd7c59e3348b5f`
- **Purpose:** Crafted cipher-suite/signature list mutation with many valid-looking IDs.
- **Important symbols/config:** Includes `DHE-DSS`, many TLS 1.2 cipher IDs, extension lists with conflicting contents.
- **Dependencies / integration role:** Deep coverage for cipher and signature preference parsing.
- **Risks / study notes:** Good for table-index and enum-range errors.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3d6334a292286f36cd1f27555a885cfc615a6d9f`
- **Purpose:** Large concatenated multi-handshake stress case.
- **Important symbols/config:** Multiple near-valid hellos, embedded `test`, `RSA-PSK`, repeated finished-like records.
- **Dependencies / integration role:** State-machine stress across consecutive sessions in one input.
- **Risks / study notes:** High value for reset/reinit bugs and memory lifecycle issues.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3d6bf88644328402f8e2c7bcc9bb0c0cda93c30b`
- **Purpose:** Near-valid hello with malformed host and truncated encrypted payload.
- **Important symbols/config:** `localdosdV`, standard extension block then short binary tail.
- **Dependencies / integration role:** Late-path parse error handling.
- **Risks / study notes:** Useful for branch where record framing valid but payload integrity fails.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3dee9631b76c1401f4c6faae07c7cf3b13e63be9`
- **Purpose:** Aggressively corrupted short handshake.
- **Important symbols/config:** Contains `RSA-PS` fragment, broken lengths, unusual control bytes.
- **Dependencies / integration role:** Early parser and extension dispatch failures.
- **Risks / study notes:** Good for malformed-field reject consistency.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3df1c1557e5e63cc3b771063b6890b7fb6c549be`
- **Purpose:** Very large repeated TLS 1.3-ish cipher/extension pattern (variant of `2c5afa...`).
- **Important symbols/config:** Dense repeated cipher blocks and duplicated large payload clusters.
- **Dependencies / integration role:** High-volume coverage of cipher/extension parsing loops.
- **Risks / study notes:** Detects complexity spikes and repeated-parse bugs.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3e4de6aae612c649447b81ef1c88f0f28a50fa8a`
- **Purpose:** Text injection around `DSAPrivateKey`/`PrivatAKey` markers.
- **Important symbols/config:** Mixed numeric/hex blocks with repeated `H`.
- **Dependencies / integration role:** Similar to `39118...`, stressing identity/key-text contamination.
- **Risks / study notes:** Good for parser code that logs or inspects textual artifacts.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3e60f4a86851c8cceaa279c5a61de845b5748483`
- **Purpose:** Integer-edge synthetic handshake with large decimal string.
- **Important symbols/config:** `8446744073709551615`, many repeated `0x1d` and malformed list lengths.
- **Dependencies / integration role:** Integer/length arithmetic stress.
- **Risks / study notes:** Useful with UBSan/ASan to catch arithmetic-induced OOB.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3e82ee5fc1c56d189071fed5960f0a2a7d07e837`
- **Purpose:** Near-valid handshake with reduced/altered extension algorithm list.
- **Important symbols/config:** Standard `localhost`, shortened signature/group bytes.
- **Dependencies / integration role:** Semantic checks for required algorithms.
- **Risks / study notes:** Good for enforcing minimum extension constraints.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3f3cdb1378114700553414610fa45a78683949fc`
- **Purpose:** Tiny repeated malformed fragment with duplicated header.
- **Important symbols/config:** Repeats same short extension bytes and `pppp` tail.
- **Dependencies / integration role:** Fast-path parser repetition behavior.
- **Risks / study notes:** Useful for dedup/replay handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3f8b3d0d0861ce76c57355d4e11eec2004e53c79`
- **Purpose:** Synthetic hello with curve token and mutated hex fields.
- **Important symbols/config:** `1.3.14.3.2.29`, long `m` runs, malformed hash/key-like text.
- **Dependencies / integration role:** Field-level semantic mutation while framing mostly intact.
- **Risks / study notes:** Good for parser acceptance of malformed identifiers.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/3fcfee8b9e3861b6e2f1b4645d5e518e982db46f`
- **Purpose:** Minimal malformed fragment.
- **Important symbols/config:** Small control bytes only.
- **Dependencies / integration role:** Immediate failure path.
- **Risks / study notes:** Maintains coverage for shortest invalid input.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/40b555260ba125369628cfacf1b1d7b6b251ec08`
- **Purpose:** Near-valid hello followed by massive repeated tiny records.
- **Important symbols/config:** `lECDHE-PC`, many repeated `16 03 03 00 0a`-style chunks and altered bytes.
- **Dependencies / integration role:** Heavy stress on record iteration after initial parse.
- **Risks / study notes:** Good for performance and state leak checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/418514dc11026bef4470a833cf744a927ab482c9`
- **Purpose:** Handshake with cipher-list alterations and short malformed tail.
- **Important symbols/config:** `localhost`, unusual cipher bytes near start, extension bytes partly broken.
- **Dependencies / integration role:** Cipher validation + extension parsing coverage.
- **Risks / study notes:** Useful for negative tests around uncommon cipher combinations.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/419b5b71d80b3050cbb9ea06ad9a771d5235b436`
- **Purpose:** Similar near-valid hello with suite-name text insertion.
- **Important symbols/config:** `LUGACSHA224`, odd suite IDs and abrupt binary trailer.
- **Dependencies / integration role:** Tests suite-name/text contamination path.
- **Risks / study notes:** Can expose mismatch between negotiated ciphers and parsed identifiers.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/422cd09ccfb03559ac1fcee53d9b2df6cd9af4ea`
- **Purpose:** Large composite/multi-hello fragment with repeated blocks and inserted literals.
- **Important symbols/config:** Multiple ClientHello skeletons (`test`/`t`), `BBBB...` block, mixed valid/invalid extensions.
- **Dependencies / integration role:** Broad state-machine and resync coverage.
- **Risks / study notes:** High triage complexity but good for deep mutation paths.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/42833e0e21d0e1b63d0341efe835aabfc450aef7`
- **Purpose:** Nearly valid hello with extension-id byte flips.
- **Important symbols/config:** `localhost`, changed extension type bytes (`0e/0f` region), short tail.
- **Dependencies / integration role:** Extension-dispatch negative coverage.
- **Risks / study notes:** Useful for unknown-extension robustness.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/4290eec6cfe33828a42dff2e48ed3f62e4497409`
- **Purpose:** Corrupted hello with malformed protocol/cipher bytes and odd hostname.
- **Important symbols/config:** `locilhoso`, altered version fields (`03 02` style), weird extension flags.
- **Dependencies / integration role:** Version compatibility and extension parsing stress.
- **Risks / study notes:** Good for downgrade-path and validation edge cases.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/42ec10b5891c9f4630e6db9863e93e9d23346419`
- **Purpose:** Cipher-suite focused malformed hello.
- **Important symbols/config:** Dense cipher IDs (`c02b/c02f/cca9...`) and long supported-point-like extension.
- **Dependencies / integration role:** Exercises cipher parsing tables and extension length checks.
- **Risks / study notes:** Useful for table bounds and duplicate-cipher handling.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/430cb0aaaf2e057673eea7f356b294553056d733`
- **Purpose:** Near-valid hello + huge repetition of tiny follow-up records.
- **Important symbols/config:** Host `pocalsoht`, suite token `SRP`, long chain of `16 03 03 00 0a` fragments.
- **Dependencies / integration role:** Post-handshake record-loop stress with altered auth suite context.
- **Risks / study notes:** Good for CPU-path hardening and session-state cleanup.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/43108ab4acbc36ab14e591cac7127b668816e7ca`
- **Purpose:** Very large repetition of malformed short record templates.
- **Important symbols/config:** Many repeated `16 03 01 ...` chunks with slight corruption and occasional tail anomalies.
- **Dependencies / integration role:** Record parser resilience under massive repetitive noise.
- **Risks / study notes:** Strong for performance regressions and parser lockups.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/4311e64936c02dfb57495432fee047f1d190430e`
- **Purpose:** Repeated fixed-size record payload stress corpus.
- **Important symbols/config:** Thousands of repeated `06 xx 03 00 00`-like motifs; one inserted `PSK`.
- **Dependencies / integration role:** Hammers repeated record decode and small-payload handling.
- **Risks / study notes:** High for algorithmic complexity, low semantic diversity.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/434b19e039eb5e60e9b46773e51cf3eae3bc4e4f`
- **Purpose:** Variant of `379876...` with `MAC-NUML` text mutation.
- **Important symbols/config:** Similar extension skeleton and short trailing records.
- **Dependencies / integration role:** Regression coverage for hostname/token parsing differences.
- **Risks / study notes:** Useful as near-duplicate for deterministic behavior checks.

### FILE: `sources/security/gnutls/fuzz/gnutls_psk_server_fuzzer.in/434fca73aa7a78192ff6df82ffcce3664bb50427`
- **Purpose:** Mostly zeroed/structured binary blob with repeating `0x56` fields.
- **Important symbols/config:** Not clearly TLS-framed; appears as malformed internal-structure stress input.
- **Dependencies / integration role:** Exercises generic input handling and reject paths in harness/lib entry.
- **Risks / study notes:** Good for parser assumptions that every input starts with TLS record header.

