# Research: sources/security/openssl/demos/build.info

Source group: `group-026944-c85f7bc8767e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/demos/Makefile`

- **Purpose**: Legacy/simple orchestrator to recurse into demo subdirectories and run `all`, `clean`, and `test`.
- **Important symbols/config**:
  - `MODULES = bio cipher cms digest encode encrypt guide http3 kdf keyexch mac pkey signature smime sslecho`
  - Each target loops with `set -e` and calls `${MAKE} -C $$i <target>`.
- **Dependencies**:
  - Requires GNU `make` behavior and per-module `Makefile` support for `all/clean/test`.
  - Assumes listed module directories exist and are buildable directly.
- **Integration role**:
  - Acts as manual demo build entrypoint.
  - README indicates this path is secondary to OpenSSL’s Perl-based build when configured with `enable-demos`.
- **Risks / drift points**:
  - Static module list can diverge from feature-gated build logic (`build.info`).
  - No conditional handling for disabled features (e.g., QUIC/CMS/SMIME constraints).
  - Failure in any one module aborts whole run (`set -e`).
- **Study notes**:
  - Treat as convenience/developer artifact, not authoritative source of what demos are built in configured builds.

## `sources/security/openssl/demos/README.txt`

- **Purpose**: Human-oriented inventory of demo applications and brief descriptions of what each demonstrates.
- **Important symbols/config**:
  - Explicit note: per-demo makefiles exist but are “not frequently used”; preferred path is `configure ... enable-demos`.
  - Enumerates topic folders (`bio`, `cipher`, `cms`, `digest`, `guide`, `http3`, etc.) and representative files.
- **Dependencies**:
  - Conceptual dependency on OpenSSL APIs by area (EVP, QUIC/HTTP3, KDF, signature, PKCS12, S/MIME, etc.).
  - Some demos implicitly depend on optional OpenSSL features (not encoded here, but reflected in `build.info`).
- **Integration role**:
  - Documentation layer mapping demo directories/files to API learning goals.
  - Useful index for selecting demos by cryptographic primitive/protocol domain.
- **Risks / drift points**:
  - Documentation can lag actual build graph; includes dirs not in top-level Makefile (`certs`, `pkcs12`) and may omit conditional nuances.
  - Mentions guide QUIC samples while build logic also references separate `quic` subdir.
- **Study notes**:
  - Use as discovery guide, then confirm buildability/availability via `build.info` and active configure options.

## `sources/security/openssl/demos/build.info`

- **Purpose**: Authoritative OpenSSL build-system metadata for which demo subdirectories are included under feature flags.
- **Important symbols/config**:
  - Base `SUBDIRS`: `bio cipher digest keyexch mac kdf pkey signature encrypt encode sslecho`.
  - Conditional additions:
    - `http3` only if both `!disabled{"h3demo"}` and `!disabled{"quic"}`.
    - `quic` if `!disabled{"quic"}`.
    - `cms` if `!disabled{"cms"}` and `!disabled{"deprecated"}`.
    - `guide` if `!disabled{"dgram"}`.
    - `smime` if `!disabled{"des"}` and `!disabled{"deprecated"}`.
- **Dependencies**:
  - Tight coupling to OpenSSL Configure-time feature-disable matrix.
  - Uses OpenSSL build template condition syntax (`IF[{- ... -}]`).
- **Integration role**:
  - Primary source for demo inclusion in official Perl-based build pipeline.
  - Encodes policy decisions (e.g., deprecated-gated demos excluded by default in strict builds).
- **Risks / drift points**:
  - Divergence versus legacy `demos/Makefile` and README can confuse contributors.
  - Feature interactions are non-obvious without understanding OpenSSL disable flags.
- **Study notes**:
  - For accurate “what builds,” prioritize `build.info` over README and top-level demo Makefile.
  - Pay special attention to `deprecated`, `quic`, `h3demo`, `dgram`, `des`, `cms` flags when reproducing demo build sets.

