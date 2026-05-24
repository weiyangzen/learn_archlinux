# Research: sources/desktop/qtbase/tests/testserver/squid/testdata/squid-authenticating-ntlm.conf

Source group: `group-017457-b0bfef2e1a2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/testserver/squid/testdata/squid-authenticating-ntlm.conf`

**Purpose**
- Squid test configuration for Qt testserver scenarios that require **NTLM proxy authentication** on a dedicated port (`3130`).

**Important symbols / configuration**
- Logging/process isolation:
  - `pid_filename`, `access_log`, `cache_log`, `cache_store_log` use `*-authenticating-ntlm` filenames.
- Listener and ACL scoping:
  - `http_port 3130`
  - `acl port3130 myport 3130`
- Baseline cache/refresh rules:
  - `hierarchy_stoplist`, `no_cache deny QUERY`, and `refresh_pattern` rules for ftp/gopher/default.
- Access controls:
  - Manager ACLs (`manager`, `localhost`) permit local manager access only.
  - `http_access allow localhost` acts as a broad local allow.
- NTLM auth setup:
  - `auth_param ntlm program /usr/lib/squid/ntlm_smb_lm_auth ... --helper-protocol=squid-2.5-ntlmssp`
  - `auth_param ntlm children 2`
  - `acl ntlm_users proxy_auth REQUIRED`
  - Port-gated auth rules: `http_access allow port3130 ntlm_users`, `http_reply_access allow port3130 ntlm_users`.

**Dependencies**
- Squid with NTLM helper binary at `/usr/lib/squid/ntlm_smb_lm_auth`.
- Filesystem paths for logs, PID, cache dir (`/var/cache/squid`).
- Runtime environment where localhost access is used for tests.

**Integration role**
- Provides a fixture for automated proxy-auth test coverage in Qt’s testserver, specifically NTLM handshake/authorization behavior via a controlled Squid instance.

**Risks / caveats**
- Hardcoded distro-specific helper path can break portability.
- `http_access allow localhost` may mask stricter auth expectations if test traffic is always local.
- NTLM helper protocol/version (`squid-2.5-ntlmssp`) is legacy-specific and potentially fragile across Squid versions.

**Study notes**
- Compare with `squid.conf` basic-auth section to understand how Qt tests differentiate auth schemes by port.
- Verify whether tests assert both request and response gating (`http_access` + `http_reply_access`) or only connect-phase behavior.

---

## `sources/desktop/qtbase/tests/testserver/squid/testdata/squid.conf`

**Purpose**
- General Squid test configuration exposing two behaviors:
  - `3128`: open/no-auth proxy path.
  - `3129`: **Basic auth** protected path (NCSA password file).

**Important symbols / configuration**
- Two listeners and per-port ACLs:
  - `http_port 3128`, `http_port 3129`
  - `acl port3128 myport 3128`, `acl port3129 myport 3129`
- Shared baseline cache/refresh and safe-port ACL definitions.
- Local manager handling:
  - `http_access allow manager localhost`, `http_access deny manager`.
- No-auth path:
  - `http_access allow port3128`
  - `http_reply_access allow port3128`
- Basic auth path:
  - `auth_param basic program /usr/lib/squid/basic_ncsa_auth /home/qt-test-server/passwords`
  - `auth_param basic children 5`, `realm`, `credentialsttl`, `casesensitive off`
  - `acl ncsa_users proxy_auth REQUIRED`
  - `http_access allow port3129 ncsa_users`
  - `http_reply_access allow port3129 ncsa_users`

**Dependencies**
- Squid basic auth helper at `/usr/lib/squid/basic_ncsa_auth`.
- Password file at `/home/qt-test-server/passwords`.
- Writable cache dir `/var/cache/squid`.

**Integration role**
- Core proxy fixture for Qt networking/proxy tests to validate behavior differences between unauthenticated and authenticated proxies using simple port switching.

**Risks / caveats**
- Hardcoded helper/password paths reduce portability.
- `http_access allow localhost` plus explicit port rules can make effective policy broader than intended in local-only test runs.
- Basic auth settings (`credentialsttl 2 hours`) may affect repeated-auth test determinism if not isolated per run.

**Study notes**
- This file is useful as the baseline config; NTLM variant appears to be a specialization of the same structure.
- For debugging auth tests, check whether failures stem from helper path/password file availability before protocol logic.

