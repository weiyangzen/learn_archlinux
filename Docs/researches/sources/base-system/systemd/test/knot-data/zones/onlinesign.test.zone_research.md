# Research: sources/base-system/systemd/test/knot-data/zones/onlinesign.test.zone

Source group: `group-009036-612130525a77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/knot-data/zones/onlinesign.test.zone`
- **Purpose:** Test zone data for `onlinesign.test.` with basic host records, wildcard behavior, and explicit absence of apex `A/AAAA`.
- **Important symbols/configuration:** `$ORIGIN onlinesign.test.`, `$TTL 86400`, SOA serial `42`, `NS ns1.unsigned.test.`, apex TXT, `*.wild` TXT, `sub/secondsub` IPv4, `dual` dual-stack, `ipv6` IPv6-only.
- **Dependencies:** Relies on `ns1.unsigned.test.` existing in other zone data; assumes resolver/test harness can reach that nameserver.
- **Integration role:** Provides “online-signing” scenario inputs (inferred from filename) plus record-shape coverage (wildcard, no apex address, mixed v4/v6).
- **Risks:** Relative/implicit owner handling can be misread; lack of apex address is intentional but can look like missing data.
- **Study notes:** Good file to verify wildcard expansion and address-family selection logic without confounding MX/CNAME/SRV behavior.

## FILE: `sources/base-system/systemd/test/knot-data/zones/root.zone`
- **Purpose:** Minimal root (`.`) zone for local test DNS hierarchy bootstrap.
- **Important symbols/configuration:** `$TTL 300`, SOA serial `20220416`, root `NS ns1.unsigned.test`, glue `A/AAAA` for that NS, delegation `test NS ns1.unsigned.test`.
- **Dependencies:** Requires `unsigned.test`/`test` hierarchy files to be loaded consistently; glue IPs must match nameserver in test infra.
- **Integration role:** Acts as authoritative root entry point so queries can descend into `test.` and its child zones.
- **Risks:** Very small root model; missing broader root behavior by design. Short TTL differs from most other files (`86400`), which can affect cache expectations.
- **Study notes:** Key to understanding end-to-end delegation path in this fixture set.

## FILE: `sources/base-system/systemd/test/knot-data/zones/signed.test.zone`
- **Purpose:** Rich test zone for signed/DNSSEC-oriented scenarios and resolver edge cases.
- **Important symbols/configuration:** Wildcard TXT, MX + mail host, duplicate `A`/`AAAA` sets (`dupe*`), long CNAME chain (`cname-chain` -> `follow14.final`), SRV/TXT service records, intentionally problematic SRV target (`_invalidsvc._udp`), cross-zone SRV target (`myservice.untrusted.test.`), and `OPENPGPKEY`.
- **Dependencies:** Depends on `ns1.unsigned.test.` and referenced names in this/other zones (`untrusted.test.`). CNAME/SRV resolution depends on sibling record presence.
- **Integration role:** Stress fixture for parser and resolver behavior: duplicate RR handling, CNAME redirect depth limits, service discovery records, and uncommon RR type support.
- **Risks:** High complexity increases maintenance burden; subtle owner/target mistakes can silently change test meaning. CNAME chain length is close to stated max and may be brittle if limits change.
- **Study notes:** Central file for behavioral regression checks; read alongside resolver redirect-limit constants and SRV validation logic.

## FILE: `sources/base-system/systemd/test/knot-data/zones/test.zone`
- **Purpose:** Parent `test.` zone defining delegations and modern service binding record types.
- **Important symbols/configuration:** Delegations `onlinesign/signed/unsigned NS ns1.unsigned`, glue for `ns1.unsigned` (`A/AAAA`), `SVCB` and `HTTPS` records with `alpn` and IP hints, plus `delegation.exercise A`.
- **Dependencies:** Delegated child zones must be available; relative NS names resolve under `test.`.
- **Integration role:** Connects child test zones and adds SVCB/HTTPS coverage for resolver feature tests.
- **Risks:** Relative names (`ns1.unsigned`) are easy to misinterpret as absolute; SVCB/HTTPS parsing varies across implementations.
- **Study notes:** Useful for tracing delegation plus newer RR-type support in one place.

## FILE: `sources/base-system/systemd/test/knot-data/zones/unsigned.test.zone`
- **Purpose:** Unsigned baseline zone for non-DNSSEC trust/validation contrast.
- **Important symbols/configuration:** `$ORIGIN unsigned.test.`, SOA serial `42`, `NS ns1` (relative), apex `A/AAAA`, MX to `mail.unsigned.test.`, `mail` `A`, and `stale1` with TTL `1`.
- **Dependencies:** Nameserver/address consistency with other zone files (`ns1.unsigned.test` at `10.0.0.1` / `fd00:...::1`).
- **Integration role:** Provides stable unsigned answers and very-short-TTL data (`stale1`) for cache staleness/expiry behavior.
- **Risks:** TTL `1` can cause timing-sensitive tests; implicit owner (`A/AAAA` lines without label) can be misunderstood.
- **Study notes:** Compare with `signed.test.zone`/`untrusted.test.zone` to isolate trust-state behavior from pure DNS record behavior.

## FILE: `sources/base-system/systemd/test/knot-data/zones/untrusted.test.zone`
- **Purpose:** Zone representing data outside trust expectations (name indicates “untrusted”).
- **Important symbols/configuration:** Wildcard TXT, MX/mail, apex `A/AAAA`, `myservice` dual-stack, `_mysvc._tcp SRV` target `myservice` (relative).
- **Dependencies:** Uses `ns1.unsigned.test.` as NS; referenced by cross-zone SRV in `signed.test.zone`.
- **Integration role:** Counterpart dataset for tests that differentiate trusted vs untrusted service/address data.
- **Risks:** Cross-zone references may produce ambiguous failures if either zone changes; wildcard may mask missing explicit names in tests.
- **Study notes:** Inspect together with signed-zone `_untrustedsvc._udp` record to understand trust-boundary service resolution cases.

