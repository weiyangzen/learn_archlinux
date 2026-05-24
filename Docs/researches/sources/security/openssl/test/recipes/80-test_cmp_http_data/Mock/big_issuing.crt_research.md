# Research: sources/security/openssl/test/recipes/80-test_cmp_http_data/Mock/big_issuing.crt

Source group: `group-027187-7fd4caf29771`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/80-test_cmp_http_data/Mock/12345.txt`
- **Purpose:** Minimal scalar fixture containing only `12345`; likely used as a tiny mock payload/value in CMP HTTP test plumbing.
- **Important symbols/config:** Single literal token `12345` (no headers, no PEM framing, no structure).
- **Dependencies:** Whatever test code reads this file as raw text/bytes.
- **Integration role:** Acts as a control/simple-input counterpart to the large certificate fixtures in the same `Mock/` directory.
- **Risks:** Easy to misinterpret as numeric semantics when it is just raw text; newline handling could matter in strict comparisons.
- **Study notes:** Confirm whether consuming code trims trailing newline or expects exact byte match.

### `sources/security/openssl/test/recipes/80-test_cmp_http_data/Mock/big_issuing.crt`
- **Purpose:** Oversized issuing-certificate bundle fixture for stress/edge testing in CMP-over-HTTP flows.
- **Important symbols/config:**
  - Starts with AU test PKI chain elements (`subinterCA`, `interCA`) in PEM.
  - Followed by many repeated PEM certificates (same Google leaf cert block duplicated repeatedly), creating large input size.
  - Mixed subjects indicate this is a size/robustness fixture, not a clean real chain.
- **Dependencies:** OpenSSL PEM/X.509 parsing, certificate-stack loading, and CMP HTTP test recipe data readers.
- **Integration role:** Exercises handling of very large CA/issuing-cert responses and repeated cert entries in mock server/client test paths.
- **Risks:**  
  - Large repeated data can hide logic bugs (dedup/order assumptions) while still parsing “successfully.”  
  - Test brittleness/perf overhead from huge fixture size.  
  - Mixed unrelated certs can confuse chain-validation expectations if reused outside intended test.
- **Study notes:** Verify expected cert count/order in assertions; check whether test validates content semantics or only parser/transport resilience.

### `sources/security/openssl/test/recipes/80-test_cmp_http_data/Mock/big_root.crt`
- **Purpose:** Oversized root-certificate bundle fixture paralleling `big_issuing.crt`, aimed at stress-testing root/trust-anchor input handling.
- **Important symbols/config:**
  - Begins with AU `rootCA` self-signed PEM cert.
  - Then appends many duplicated Google PEM cert blocks, inflating file size heavily.
- **Dependencies:** Same PEM/X.509 loading paths as above, plus any trust-store/root handling in CMP tests.
- **Integration role:** Used to test behavior when “root cert” sources are abnormally large and contain repeated/unrelated cert material.
- **Risks:**  
  - May mask semantic validation gaps (accepting unrelated certs in root bundle contexts).  
  - Increased parse time/memory and potential CI slowdown.  
  - Duplicate-heavy data can produce nondeterminism if consumer logic is order-sensitive.
- **Study notes:** Compare behavior against `big_issuing.crt` to see whether code paths differ for issuing vs root collections; confirm deduplication and trust-anchor filtering expectations.

