# Research: sources/base-system/glibc/posix/bug-ga2.root/etc/nsswitch.conf

Source group: `group-002553-f99df90ec85d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/posix/bug-ga2.root/etc/hosts`

**Purpose**
- Minimal static host mapping file for this test root; defines hostname resolution without DNS.

**Important symbols/configuration**
- `192.0.2.1 www.gnu.org`
- Uses `192.0.2.0/24` TEST-NET-1 address space (non-routable for public Internet), suitable for deterministic tests.

**Dependencies**
- Consumed by glibc NSS `files` backend (`libnss_files`) when host lookup is configured to use files.
- Behavior depends on `nsswitch.conf` `hosts:` policy.

**Integration role**
- Provides deterministic `getaddrinfo`/`gethostbyname` result for `www.gnu.org` inside `bug-ga2.root`.

**Risks**
- Only one host entry: any lookup outside this name likely fails.
- If NSS order changes away from `files`, this fixture may be bypassed.

**Study notes**
- Useful for reproducing resolver behavior without network variance.
- Good fixture for testing host lookup precedence and parsing edge cases.

---

### `sources/base-system/glibc/posix/bug-ga2.root/etc/nsswitch.conf`

**Purpose**
- Defines Name Service Switch sources for this isolated environment.

**Important symbols/configuration**
- `services: files`
- `hosts:    files`
- Both service-name and hostname resolution are pinned to local files only.

**Dependencies**
- Requires readable `/etc/services` and `/etc/hosts` within the same test root.
- Uses NSS modules for `files` lookups.

**Integration role**
- Forces deterministic lookups and avoids DNS/NIS/LDAP side effects during glibc POSIX bug reproduction.

**Risks**
- Missing file entries become hard failures (no fallback source).
- If test code assumes network-backed resolution, results will differ.

**Study notes**
- This config is central to test isolation; inspect first when lookup behavior is unexpected.
- Tight NSS scope helps confirm whether failures are parser/library issues vs external service issues.

---

### `sources/base-system/glibc/posix/bug-ga2.root/etc/services`

**Purpose**
- Minimal service database for name-to-port mapping in the test root.

**Important symbols/configuration**
- `http 80/tcp`

**Dependencies**
- Used by `getservbyname`/`getaddrinfo` service resolution when `services: files` is active.

**Integration role**
- Ensures `http` resolves locally and deterministically to TCP port 80.

**Risks**
- Extremely sparse: non-HTTP service lookups likely fail.
- Protocol-specific mapping only for `tcp`; `udp` requests for `http` may not resolve from this file.

**Study notes**
- This is a controlled fixture, not a complete services DB.
- Good for isolating resolver paths involving service-name translation.

