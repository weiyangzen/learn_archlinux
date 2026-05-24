# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/pkcs8/pkcs8.go

Source group: `group-033787-ff7c95d91c14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/ca/pkcs8/pkcs8.go`

### Purpose
Implements PKCS#8 key handling utilities for SwarmKit CA flows:
- Parse PEM private keys (encrypted or plaintext) into `crypto.Signer`.
- Encrypt/decrypt PKCS#8 PEM blocks with PBES2 + PBKDF2 + AES-256-CBC.
- Convert between legacy `EC PRIVATE KEY` PEM and PKCS#8 `PRIVATE KEY` PEM.

This is a hard-forked variant of `youmark/pkcs8` with API shape aligned to `crypto/x509` and CFSSL helper usage.

### Important symbols and configuration
- OIDs:
  - `oidPBES2`, `oidPKCS5PBKDF2`, `oidAES256CBC` gate supported encryption formats.
  - `oidPublicKeyECDSA` used in EC PKCS#8 conversion.
- Parse/decrypt entrypoints:
  - `ParsePrivateKeyPEMWithPassword`: PEM decode, encrypted detection, optional decrypt, then DER parse via CFSSL helper.
  - `IsEncryptedPEMBlock`: ASN.1 unmarshal heuristic into `encryptedPrivateKeyInfo`.
  - `DecryptPEMBlock`: supports only PBES2/PBKDF2/AES-256-CBC.
- Encrypt path:
  - `encryptPrivateKey` + `EncryptPEMBlock`.
  - Fixed parameters: PBKDF2-SHA1, 8-byte salt, 2048 iterations, 16-byte IV, AES-256-CBC.
- EC conversion:
  - `ConvertECPrivateKeyPEM` wraps SEC1 EC key into PKCS#8 `privateKeyInfo`.
  - `ConvertToECPrivateKeyPEM` reverses PKCS#8 back to SEC1 EC key format.

### Dependencies
- Go crypto stdlib: `aes`, `cipher`, `rand`, `sha1`, `asn1`, `pem`.
- `golang.org/x/crypto/pbkdf2` for KDF.
- `github.com/cloudflare/cfssl/helpers/derhelpers` for DER private-key validation/parsing.

### Integration role
Acts as a compatibility bridge in vendored SwarmKit CA code:
- Normalizes private key parsing across encrypted/plain PKCS#8 and EC key encodings.
- Produces/consumes PEM blocks in formats expected by surrounding CA/certificate tooling.
- Uses `derhelpers.ParsePrivateKeyDER` as a central validator and signer parser.

### Risks and edge cases
- Crypto strength is legacy-leaning:
  - PBKDF2 uses SHA-1 and only 2048 iterations.
- Limited algorithm support:
  - Decrypt/encrypt accepts only AES-256-CBC under PBES2+PBKDF2.
- `DecryptPEMBlock` mutates `privKey.EncryptedData` in place during CBC decrypt.
- `IsEncryptedPEMBlock` is permissive (successful ASN.1 unmarshal implies “encrypted”), so malformed/plain structures could be misclassified.
- `ConvertToECPrivateKeyPEM` assumes `PrivateKeyAlgorithm[1]` exists; malformed PKCS#8 algorithm arrays may panic from index access.

### Study notes
- Key structs mirror ASN.1 layout directly (`privateKeyInfo`, `encryptedPrivateKeyInfo`, `pbes2Params`), so correctness depends on exact field ordering/tagging.
- Password correctness check relies on parsing decrypted bytes as private key, then PKCS#5 padding is stripped.
- Conversion helpers preserve EC private key body while moving curve OID between inner SEC1 key and outer PKCS#8 algorithm metadata.

