# Research: sources/base-system/glibc/nss/tst-nss-files-hosts-v4mapped.root/etc/nsswitch.conf

Source group: `group-002502-1762a0b8afcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nss/tst-nss-files-hosts-v4mapped.root/etc/hosts`

**Purpose**
- Provides a minimal static host database entry for a test root used by glibc NSS host lookup tests.

**Important symbols / configuration**
- `192.168.0.1 v4mapped`
- Hostname alias under test appears to be `v4mapped`, mapped to an IPv4 literal.

**Dependencies**
- Consumed by NSS `files` backend (`libnss_files`) when resolving hostnames.
- Effective only when `nsswitch.conf` routes `hosts` lookups to `files`.

**Integration role**
- Supplies deterministic input for `tst-nss-files-hosts-v4mapped` so host resolution behavior can be validated without DNS/network dependency.

**Risks / edge cases**
- Single-entry file means no coverage of multi-name aliases, comments, duplicates, or IPv6 literals.
- Behavior depends on parser expectations; malformed spacing/newlines could affect test outcomes.

**Study notes**
- This entry is intentionally simple and likely targets code paths around IPv4 handling (and possibly v4-mapped result behavior in resolver test logic).

---

### FILE: `sources/base-system/glibc/nss/tst-nss-files-hosts-v4mapped.root/etc/nsswitch.conf`

**Purpose**
- Defines NSS policy for host lookups inside the test root.

**Important symbols / configuration**
- `hosts: files`
- Restricts hostname resolution to local files backend only.

**Dependencies**
- NSS dispatcher in glibc (`getaddrinfo`/`gethostbyname*` family) reads this policy.
- Requires the companion `/etc/hosts` fixture to provide lookup data.

**Integration role**
- Ensures the test path is isolated from DNS, mDNS, LDAP, or other NSS services, making results deterministic and reproducible.

**Risks / edge cases**
- No fallback sources configured; missing host entries should fail immediately (expected for strict test control).
- Any accidental environment leakage (wrong root/chroot setup) would invalidate assumptions about source ordering.

**Study notes**
- This is a canonical minimal `nsswitch.conf` for unit-style NSS behavior tests focused on `files` semantics only.

