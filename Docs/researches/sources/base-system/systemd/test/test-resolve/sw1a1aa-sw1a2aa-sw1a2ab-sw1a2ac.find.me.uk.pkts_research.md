# Research: sources/base-system/systemd/test/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts

Source group: `group-009164-202a7dccc981`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/test-resolve/.gitattributes`
- **Purpose:** Marks `*.pkts` fixtures as binary and likely generated, preventing text diff/merge behavior.
- **Important symbols/config:** `/*.pkts  binary generated`.
- **Dependencies:** Git attributes handling during checkout/diff/merge.
- **Integration role:** Keeps DNS packet fixtures treated as opaque test artifacts in `test-resolve`.
- **Risks:** Binary blobs are hard to review; “generated” provenance must be reproducible elsewhere.

## `sources/base-system/systemd/test/test-resolve/_443._tcp.fedoraproject.org.pkts`
- **Purpose:** DNS packet fixture for SRV-style service name `_443._tcp.fedoraproject.org`.
- **Important symbols/config:** Labels `_443`, `_tcp`, `aarch64pkgs.fedoraproject.org`; includes records with additional binary DNS data.
- **Dependencies:** Resolver test harness that replays `.pkts` data; DNS RR parsing for service records.
- **Integration role:** Exercises service discovery parsing and response handling.
- **Risks:** Encoded binary layout is brittle; fixture may become semantically stale vs live DNS.

## `sources/base-system/systemd/test/test-resolve/_openpgpkey.fedoraproject.org.pkts`
- **Purpose:** Fixture for OPENPGPKEY DNS lookups under Fedora domain.
- **Important symbols/config:** `_openpgpkey.fedoraproject.org`, long binary payloads (public key material), NS/SOA-like records for authority context.
- **Dependencies:** DNS OPENPGPKEY support and DNSSEC-related parsing in resolver path.
- **Integration role:** Validates handling of large/specialized RR data and related authority/additional sections.
- **Risks:** Complex binary payloads are difficult to inspect; possible parser edge-case sensitivity.

## `sources/base-system/systemd/test/test-resolve/com~20200417.pkts`
- **Purpose:** Snapshot fixture for `com` zone around 2020-04-17.
- **Important symbols/config:** Repeated signed-looking RR blocks; includes DNSSEC-like binary records.
- **Dependencies:** DNS root/TLD resolution logic, DNSSEC RR decoding.
- **Integration role:** Provides deterministic TLD response corpus for regression tests.
- **Risks:** Time-stamped zone data ages; cryptographic metadata can become historically outdated.

## `sources/base-system/systemd/test/test-resolve/fake-caa.pkts`
- **Purpose:** Synthetic CAA test fixture for `google.com`.
- **Important symbols/config:** Contains multiple CAA-like entries with `issuesymantec.com` and varied flag bytes.
- **Dependencies:** CAA RR parser and validation code paths.
- **Integration role:** Negative/edge-case coverage for CAA interpretation.
- **Risks:** Uses legacy CA domain (`symantec`) intentionally; could be misread as real policy.

## `sources/base-system/systemd/test/test-resolve/fedoraproject.org.pkts`
- **Purpose:** Broad fixture for `fedoraproject.org` DNS answers.
- **Important symbols/config:** Mix of A/AAAA/MX/NS/SOA/TXT-like records, `_openpgpkey` reference, multiple address answers.
- **Dependencies:** Multi-RR parsing, authority/additional processing, possible DNSSEC handling.
- **Integration role:** End-to-end realistic domain response set for resolver behavior tests.
- **Risks:** Large mixed fixture can hide subtle assumptions; stale operational records over time.

## `sources/base-system/systemd/test/test-resolve/gandi.net.pkts`
- **Purpose:** Fixture for `gandi.net` with mail/SPF/verification records.
- **Important symbols/config:** SOA, MX (`mail4`, `mail8`), TXT/SPF strings, NS set (`dns0..dns4`), A record.
- **Dependencies:** TXT concatenation/parsing, MX/NS handling.
- **Integration role:** Tests text-heavy RR handling and typical registrar-hosted zone structure.
- **Risks:** Long TXT/SPF content may expose parser boundary bugs if assumptions change.

## `sources/base-system/systemd/test/test-resolve/google.com~20160131.pkts`
- **Purpose:** Historical `google.com` DNS snapshot (2016-01-31).
- **Important symbols/config:** A/AAAA, SOA, MX hierarchy (`aspmx`), TXT SPF, NS set, CAA-like entry.
- **Dependencies:** Resolver compatibility with older zone states.
- **Integration role:** Regression baseline against historical real-world data.
- **Risks:** Old records differ from modern production; good for regression, bad as “current truth”.

## `sources/base-system/systemd/test/test-resolve/google.com~20200417.pkts`
- **Purpose:** Newer `google.com` snapshot (2020-04-17) for comparison.
- **Important symbols/config:** A/AAAA, NS set, SOA with updated serial/TTL context.
- **Dependencies:** Same resolver RR parsing paths as 2016 fixture.
- **Integration role:** Cross-time behavior validation and fixture diversity.
- **Risks:** Snapshot drift still applies; tests may lock in assumptions about one date’s layout.

## `sources/base-system/systemd/test/test-resolve/kyhwana.org.pkts`
- **Purpose:** Rich domain fixture with DNSSEC/mail/text records.
- **Important symbols/config:** DNSKEY/DS/RRSIG-like binary blocks, MX/TXT/SPF, keybase verification TXT, CAA-like data, A/AAAA.
- **Dependencies:** DNSSEC parsing, TXT handling, mixed-record response assembly.
- **Integration role:** Stress-style realistic zone for complex parser coverage.
- **Risks:** High complexity increases maintenance cost; opaque binary sections are review-unfriendly.

## `sources/base-system/systemd/test/test-resolve/michigan.gov~20200417.pkts`
- **Purpose:** Small snapshot for `michigan.gov`.
- **Important symbols/config:** SOA pointing into Akamai (`a1-35.akam.net`), A record.
- **Dependencies:** Basic SOA/A parsing and delegated infrastructure naming.
- **Integration role:** Lightweight gov-domain example with CDN-backed authority.
- **Risks:** Minimal coverage; could miss interactions present in richer zones.

## `sources/base-system/systemd/test/test-resolve/org~20200417.pkts`
- **Purpose:** `org` TLD snapshot with DNSSEC material.
- **Important symbols/config:** Multiple signed/binary RR blocks, likely DNSKEY/RRSIG/DS/NSEC-related content.
- **Dependencies:** TLD-level DNSSEC chain parsing.
- **Integration role:** Validates resolver behavior on signed TLD responses.
- **Risks:** Binary-only visibility makes targeted debugging harder.

## `sources/base-system/systemd/test/test-resolve/root.pkts`
- **Purpose:** Root zone fixture (`.`) for top-of-chain resolution tests.
- **Important symbols/config:** Root DNSKEY/RRSIG-like blocks, NSEC/NSEC3-like data, SOA (`a.root-servers.net` / `nstld.verisign-grs.com`), NS `a`..`m.root-servers.net`.
- **Dependencies:** Root trust-chain logic, authoritative referral handling.
- **Integration role:** Core fixture for bootstrapping recursive resolution test paths.
- **Risks:** Critical fixture; any corruption invalidates many tests. Time sensitivity for DNSSEC snapshots.

## `sources/base-system/systemd/test/test-resolve/selfsigned.cert`
- **Purpose:** PEM self-signed X.509 cert used by resolver-related TLS test scenarios.
- **Important symbols/config:** Subject/CN `www.example.com`; long validity window; self-issued.
- **Dependencies:** Test TLS stack/certificate loading.
- **Integration role:** Deterministic certificate input for handshake/validation tests.
- **Risks:** Not trusted by default (intended); accidental reuse outside tests would be insecure.

## `sources/base-system/systemd/test/test-resolve/selfsigned.key`
- **Purpose:** Private key matching `selfsigned.cert`.
- **Important symbols/config:** Unencrypted PEM private key block.
- **Dependencies:** TLS test servers/clients requiring keypair.
- **Integration role:** Enables local reproducible TLS flows in test suite.
- **Risks:** Sensitive material in repo (acceptable for test-only, unsafe for production). Must never be reused operationally.

## `sources/base-system/systemd/test/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts`
- **Purpose:** Multi-name fixture for `find.me.uk` geolocation/postcode-like hostnames.
- **Important symbols/config:** Several labels (`SW1A1AA`, etc.), AAAA/A/MX responses, differing TTLs.
- **Dependencies:** Case-insensitive name handling, multi-query fixture replay.
- **Integration role:** Covers diverse RR types and host label edge cases in one corpus.
- **Risks:** Mixed entries can obscure per-case intent without companion documentation.

## `sources/base-system/systemd/test/test-resolve/teamits.com.pkts`
- **Purpose:** Mail-focused domain fixture with SPF and MX infrastructure.
- **Important symbols/config:** TXT SPF and `spf2.0/mfrom`; MX to `fusemail.net`; NS in `teamits.net`; A/AAAA/SOA.
- **Dependencies:** TXT/SPF parsing, MX preference interpretation.
- **Integration role:** Exercises enterprise-style mail DNS records.
- **Risks:** Long policy strings and dual SPF formats may trigger parser assumptions.

## `sources/base-system/systemd/test/test-resolve/vdwaa.nl~20200417.pkts`
- **Purpose:** 2020 snapshot for `vdwaa.nl` including security/mail records.
- **Important symbols/config:** DNSSEC-like records, TXT verification, NS/SOA, A, MX to Google, CAA-like `issueletsencrypt.org`.
- **Dependencies:** Mixed RR parsing (DNSSEC + mail + CA policy).
- **Integration role:** Real-world small-domain fixture with modern SaaS mail setup.
- **Risks:** Time-bound SaaS-related records may age; binary DNSSEC blocks are opaque.

## `sources/base-system/systemd/test/test-resolve/zbyszek@fedoraproject.org.pkts`
- **Purpose:** OPENPGPKEY fixture for mailbox local-part hash under Fedora domain.
- **Important symbols/config:** Hashed label prefix, `_openpgpkey.fedoraproject.org`, large OpenPGP binary block and signatures/user ID packet text.
- **Dependencies:** RFC-compatible OPENPGPKEY name derivation and RR payload handling.
- **Integration role:** Validates end-to-end mail-address-to-DNS-key resolution scenarios.
- **Risks:** Very large binary payloads can stress parser limits; fixture readability is low.

### Study Notes (cross-file)
- `.pkts` files are binary DNS fixtures intentionally versioned as opaque artifacts; treat them as **test vectors**, not editable text.
- Time-suffixed fixtures (`~20160131`, `~20200417`) indicate historical snapshots for deterministic regression, not live DNS truth.
- This directory combines DNS resolution, DNSSEC, CAA/OPENPGPKEY, and TLS keypair test inputs, suggesting broad resolver integration coverage.

