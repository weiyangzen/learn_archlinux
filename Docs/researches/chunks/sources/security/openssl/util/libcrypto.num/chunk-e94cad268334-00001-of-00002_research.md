### `sources/security/openssl/util/libcrypto.num` (chunk 1/2)

**Purpose**
- This is a symbol/ordinal manifest for `libcrypto`: each line maps an exported API symbol to a numeric ID, baseline version (`4_0_0` here), and export metadata (`EXIST::FUNCTION`, feature/platform tags, deprecation tags).
- It is ABI governance data, not implementation logic.

**Important symbols/configuration patterns**
- Format observed: `<symbol> <ordinal> <version> <conditions/tags>`.
- Strong tagging system:
  - Deprecation lifecycle: `DEPRECATEDIN_3_0`, `DEPRECATEDIN_4_0`, `DEPRECATEDIN_4_1`, etc.
  - Feature gates: `EC`, `EC2M`, `CMS`, `CMP`, `CRMF`, `HTTP`, `SOCK`, `DGRAM`, `STDIO`, etc.
  - Platform conditionals: `VMS`, `_WIN32`, `UNIX`.
- This chunk includes very broad API families:
  - Legacy low-level crypto (AES/DES/RC*/MD*/SHA* direct APIs, many deprecated).
  - Modern provider-oriented EVP stack (`EVP_MD/CIPHER/KDF/MAC/RAND/KEYMGMT/ENCODER/DECODER`, `OSSL_PROVIDER_*`, `OSSL_PARAM_*`).
  - Object/ASN.1/BIO/PEM/CMS/TS/CMP/CRMF subsystems.

**Dependencies**
- Depends on compile-time feature toggles and platform selectors reflected in tags.
- Tied to provider architecture and algorithm modules (default/legacy/FIPS-provider availability affects runtime behavior, even if symbols are exported).

**Integration role**
- Used by OpenSSL build/release tooling to define stable exported symbol sets and ordinals across releases/platforms.
- Acts as compatibility contract for downstream consumers linking against `libcrypto`.

**Risks**
- Reordering/removing/changing entries can break ABI compatibility.
- Deprecated symbols remain exported for compatibility, increasing maintenance and security review scope.
- Feature/platform-tag mismatches can cause inconsistent exports across build targets.

**Study notes**
- Treat this file as an ABI map; analyze with corresponding headers/`util/*.num` tooling for full context.
- For migration analysis, focus on low-level deprecated APIs vs EVP/provider replacements.
- Chunk is partial (ends at `CRYPTO_THREAD_cleanup_local`), so full export set continues in chunk 2.
