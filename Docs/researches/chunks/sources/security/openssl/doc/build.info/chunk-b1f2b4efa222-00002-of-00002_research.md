## `sources/security/openssl/doc/build.info` (CHUNK `...00002-of-00002`)

### Purpose
This chunk is the doc-build manifest section that maps `man7/*.pod` sources to generated outputs:
- HTML pages under `html/man7/*.html`
- Unix manpages under `man/man7/*.7`

It also declares the aggregate doc sets (`HTMLDOCS[man7]`, `MANDOCS[man7]`) and images used by man7 docs (`IMAGEDOCS[man7]`).

### Important symbols / configuration
- `DEPEND[target]=source`: declares source dependency for each generated doc artifact.
- `GENERATE[target]=source`: defines generation rule for that artifact.
- Repeated pattern for each man7 topic (EVP ciphers/KDF/MAC/MD/PKEY/RAND/signature, providers, guides, QUIC, TLS, etc.).
- `DEPEND[man7/openssl_user_macros.pod]{pod}=man7/openssl_user_macros.pod.in` + `GENERATE[...]`:
  - indicates a templated/intermediate POD source (`.pod.in` -> `.pod`) before rendering.
- `IMAGEDOCS[man7]` lists diagram assets (`cipher.png`, `digest.png`, `kdf.png`, `mac.png`, `pkey.png`, `rand.png`).
- `HTMLDOCS[man7]` and `MANDOCS[man7]` enumerate publishable outputs explicitly.

### Dependencies
Direct dependencies shown in this chunk:
- Large set of `man7/*.pod` files.
- One `man7/*.pod.in` template source (`openssl_user_macros.pod.in`).
- Man7 image assets in `man7/img/*`.
- Build system logic that interprets `DEPEND/GENERATE/HTMLDOCS/MANDOCS/IMAGEDOCS` keys (defined outside this chunk).

### Integration role
This section is the central registry linking documentation sources to installable/generated artifacts for section-7 docs. It ensures doc generation and packaging include:
- algorithm/provider reference docs,
- OpenSSL guides (migration, TLS/QUIC),
- API lifecycle and architecture docs,
- both HTML and manpage output forms.

### Risks
- High manual-maintenance surface: very long mirrored lists can drift.
- Inconsistency risk between per-file `DEPEND/GENERATE` entries and aggregate `HTMLDOCS` / `MANDOCS` lists.
- Missing/renamed `man7/*.pod` files would break generation targets.
- Template pipeline risk for `openssl_user_macros.pod.in` if preprocessing step changes.

### Study notes
- This chunk appears to be mostly declarative and repetitive; likely machine-assisted maintenance would reduce drift risk.
- Presence of PQC-related pages (`ML-KEM`, `ML-DSA`, `SLH-DSA`) suggests this manifest tracks modern OpenSSL provider-era docs.
- For deeper understanding, compare with chunk 1 for surrounding build variables/macros and how these lists are consumed.
