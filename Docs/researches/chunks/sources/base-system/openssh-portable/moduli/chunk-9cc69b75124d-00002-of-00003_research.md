### `sources/base-system/openssh-portable/moduli` (chunk `00002-of-00003`)

**Purpose**
- This chunk is part of OpenSSH’s Diffie-Hellman moduli table used for DH group exchange (`diffie-hellman-group-exchange-*`).
- It is data-only (no executable logic): precomputed large prime candidates/groups.

**Important symbols / structure observed**
- Records follow the standard 7-field `moduli` layout:
  `timestamp type tests trials size generator modulus`
- Examples in this chunk show:
  - `type` mostly `2`
  - `tests` values like `6`
  - `trials` often `100`
  - `size` values include `6143` and `7679` (large groups)
  - `generator` values include `2` and `5`
  - very large hex `modulus` values
- Timestamps are concentrated around **2025-06-16 to 2025-06-18**.

**Dependencies**
- Consumed by OpenSSH runtime components that read `moduli` (sshd/ssh DH-GEX path).
- Cryptographic validity depends on OpenSSH’s big-number/crypto libraries; this file itself provides input parameters only.

**Integration role**
- Serves as a curated source of acceptable DH groups for negotiated key exchange.
- Acts as a security/performance tradeoff surface: larger sizes improve margin but increase CPU cost during handshake.

**Risks / concerns**
- Chunk begins mid-hex blob, so it is a partial view; line-boundary correctness cannot be fully verified here.
- Very large groups (`6143`, `7679`) can increase handshake latency/CPU.
- If weak/obsolete groups remain in full file, they can degrade negotiated security.
- Repetitive-looking long prefixes across entries may be normal in this data, but should be sanity-checked against full-file integrity/parsing.

**Study notes**
- Follow-up should validate full-file parsing and per-line field semantics across all chunks.
- Correlate this table with OpenSSH defaults/policies for DH-GEX enablement and minimum group size in config.
- For modern hardening, compare operational usage of DH-GEX vs ECDH/curve25519 in the surrounding OpenSSH config/docs.
