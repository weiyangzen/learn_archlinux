# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/eax/eax_test_vectors.go

Source group: `group-032935-98ec26e43283`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/eax/eax.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/eax/eax.go)

- **Purpose:** Implements EAX authenticated encryption mode as a `cipher.AEAD` (`Seal`/`Open`) using CTR encryption + OMAC-derived tag composition.
- **Important symbols/configuration:**  
  - `type eax` holds `block`, `tagSize`, `nonceSize`.  
  - Defaults: `defaultTagSize=16`, `defaultNonceSize=16`.  
  - Constructors: `NewEAX`, `NewEAXWithNonceAndTagSize`.  
  - Core flow: `Seal` computes `omacT(0,nonce)`, `omacT(1,adata)`, CTR-encrypts plaintext, computes `omacT(2,ciphertext)`, XORs three MAC values for final tag.  
  - `Open` recomputes tag, verifies with `subtle.ConstantTimeCompare`, then CTR-decrypts.
- **Dependencies:** `crypto/cipher`, `crypto/subtle`, `errors`, and internal `byteutil` helpers (`SliceForAppend`, `GfnDouble`, `RightXor`).
- **Integration role:** Vendored crypto primitive consumed wherever Moby’s vendored ProtonMail crypto stack needs EAX compatibility (non-GCM AEAD mode).
- **Risks / caveats:**  
  - Constructor does **not** enforce AES block size at init; `byteutil.GfnDouble` panics unless block size is 16, so non-128-bit block ciphers fail at runtime.  
  - `tagSize` is only upper-bounded (`<= blocksize`); zero/negative values are not rejected, enabling unsafe/no-auth configurations.  
  - Nonce length check is `len(nonce) > nonceSize` (allows shorter nonces), so callers must enforce fixed nonce policy externally.  
  - Doc comment says “panics” for bad params, but implementation returns errors; comment/behavior mismatch can mislead integrators.
- **Study notes:**  
  - `omacT` is domain separation via trailing byte marker in a full block (`t ∈ {0,1,2}`), then OMAC over prefixed data.  
  - `pad` implements CMAC-style final block handling (full-block XOR with `B`; otherwise `0x80` padding then XOR with `P`).  
  - `Open` allocates using ciphertext length then returns `ret[:sep]`; functional but slightly non-obvious sizing choice.

---

### [sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/eax/eax_test_vectors.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/eax/eax_test_vectors.go)

- **Purpose:** Static known-answer vectors from the EAX paper (Rogaway et al.) for deterministic correctness testing.
- **Important symbols/configuration:** `testVectors` slice with hex strings: `msg`, `key`, `nonce`, `header` (AAD), `ciphertext` (ciphertext+tag).
- **Dependencies:** None at runtime; consumed by tests in this package.
- **Integration role:** Provides canonical interoperability baseline against published EAX examples.
- **Risks:**  
  - Hex strings are opaque; accidental transcription changes are hard to spot without strict tests.  
  - No in-file metadata on tag length per vector (implicitly standard from paper set).
- **Study notes:** Includes edge cases like empty message and varying message sizes, useful for quickly validating end-to-end tag construction logic.

---

### [sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/eax/random_vectors.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/eax/random_vectors.go)

- **Purpose:** Auto-generated randomized vector corpus to stress EAX implementation across many input lengths and key sizes.
- **Important symbols/configuration:** `randomVectors` entries with hex `key`, `nonce`, `header`, `plaintext`, `ciphertext`; header note says keys include 128/192/256-bit and tag size 128-bit.
- **Dependencies:** None directly; test fixture data only.
- **Integration role:** Broad regression coverage beyond canonical vectors, especially for variable AAD/plaintext length handling.
- **Risks:**  
  - Large literal dataset increases maintenance noise in vendor diffs.  
  - Generation process is external; provenance/reproducibility depends on unavailable generator script/context.
- **Study notes:** Best used for round-trip/property-style verification in tests (decrypt matches plaintext; tamper causes auth failure), not for manual reasoning.

