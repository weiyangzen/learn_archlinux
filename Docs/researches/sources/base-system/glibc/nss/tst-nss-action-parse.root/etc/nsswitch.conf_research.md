# Research: sources/base-system/glibc/nss/tst-nss-action-parse.root/etc/nsswitch.conf

Source group: `group-002495-36c38e7825e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nss/tst-nss-action-parse.root/etc/group`

- **Purpose**: Minimal group database fixture for a glibc NSS test root.
- **Important symbols/configuration**:
  - `root:x:0:`  
  - Format is standard `/etc/group`: `name:passwd:GID:members`.
  - Defines only the `root` group with GID `0` and no listed members.
- **Dependencies**:
  - Consumed by NSS `files` backend when resolving group entries.
  - Interacts with `nsswitch.conf` policy in the same test root.
- **Integration role**:
  - Provides deterministic local group data so parser/action behavior is tested without external group sources.
- **Risks / edge cases**:
  - Extremely sparse fixture; does not cover multiple groups, member lists, or malformed entries.
  - If tests assume supplementary groups, this fixture will not satisfy them.
- **Study notes**:
  - Good baseline for action-parse tests where only existence of local `group` source matters.
  - Pair with `nsswitch.conf` to understand expected fallback/return behavior.

### FILE: `sources/base-system/glibc/nss/tst-nss-action-parse.root/etc/nsswitch.conf`

- **Purpose**: NSS dispatch policy fixture for `group` lookups in the test root.
- **Important symbols/configuration**:
  - `group: files [unavail=return]`
  - Source order: only `files`.
  - Action clause: if source status is `unavail`, stop and return immediately.
- **Dependencies**:
  - NSS core parser/action logic in glibc.
  - `files` backend and local `/etc/group` fixture.
- **Integration role**:
  - Exercises parsing of bracketed action (`[unavail=return]`) and runtime behavior for `group` database lookups.
  - Ensures test behavior is isolated from network/directory services.
- **Risks / edge cases**:
  - Single-database (`group`) and single-source config; does not validate multi-source chaining.
  - `unavail=return` path only triggers when `files` backend is unavailable, which may be hard to induce in stable test environments.
- **Study notes**:
  - Focus on distinction between NSS statuses (`success`, `notfound`, `unavail`, `tryagain`) and per-status actions.
  - This fixture is likely targeting parser correctness and action mapping more than broad lookup semantics.

