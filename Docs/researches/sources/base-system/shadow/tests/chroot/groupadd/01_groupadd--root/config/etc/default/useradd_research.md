# Research: sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/config/etc/default/useradd

Source group: `group-004691-8044501ce369`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/config/etc/default/useradd`

**Purpose**  
Test fixture for `/etc/default/useradd` in a chrooted `groupadd --root` test scenario. It forces non-standard defaults so tests can verify that account/group tooling reads and applies config from the target root rather than host defaults.

**Important symbols / configuration**  
- `SHELL=/bin/foobar`: intentionally unusual shell to make config usage observable.  
- `GROUP=10`: default primary group ID when relevant flags are used (`-n` behavior noted in comments).  
- `HOME=/tmp`: default home base for new users.  
- `INACTIVE=12`: grace period (days) after password expiry before disable.  
- `EXPIRE=2007-12-02`: fixed default account expiration date.  
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options, documenting optional behavior not enabled in this fixture.

**Dependencies**  
- Consumed by `useradd(8)`/shadow account-management logic that parses `/etc/default/useradd`.  
- Indirectly relevant to tests involving `groupadd --root` because user/group defaults are expected to come from the chroot config tree.

**Integration role**  
Provides deterministic, intentionally distinctive defaults under `tests/chroot/.../config/etc/default/` so test assertions can detect whether tools correctly honor root-redirection (`--root`) and default-file parsing.

**Risks / edge cases**  
- Stale date (`EXPIRE=2007-12-02`) can trigger immediate-expiry behavior; good for sensitivity, but brittle if tests assume active accounts.  
- Fake shell path may fail validation in stricter environments if account creation validates executable shells.  
- `GROUP=10` is distro-dependent in meaning; comments mention Debian mapping, so portability assumptions must stay explicit.

**Study notes**  
- The comments embed behavior contracts (especially `-n` semantics) that are useful for mapping CLI flags to default resolution paths.  
- For related test analysis, compare this fixture with expected passwd/group outputs to determine exactly which defaults are exercised by each case.

