# Research: sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/data/subgid

Source group: `group-007117-c8a743bd7905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/data/subgid`

**Purpose**
- Test fixture for subordinate group ID mappings (`/etc/subgid`-style) in the `usermod` subids test case `35_usermod_remove_only_user_ranges`.

**Important symbols/configuration**
- `root:100000:10000`
- `foo:200000:10000`
- Format is `name:start:count` (owner + allocated subid range).

**Dependencies**
- Consumed by Shadow test harness and `usermod`/subid parsing logic.
- Semantically paired with sibling `subuid` fixture in the same test case.

**Integration role**
- Provides baseline subgid state before test actions.
- Helps verify that range removal targets only the intended user (`foo`) and does not affect unrelated entries (`root`).

**Risks**
- Hardcoded ranges can mask overlap/validation edge cases not covered here.
- Behavior may be sensitive to parser assumptions about ordering; this file has `root` before `foo`.

**Study notes**
- Compare resulting post-test fixture/output to confirm only target user ranges are removed.
- Check whether test expects stable ordering or just correct membership/content.

---

### FILE: `sources/base-system/shadow/tests/subids/35_usermod_remove_only_user_ranges/data/subuid`

**Purpose**
- Test fixture for subordinate user ID mappings (`/etc/subuid`-style) for the same `usermod` remove-only-user-ranges scenario.

**Important symbols/configuration**
- `foo:200000:10000`
- `root:100000:10000`
- Same `name:start:count` encoding as `subgid`.

**Dependencies**
- Read by Shadow subuid/subid handling paths during test execution.
- Must stay coherent with `subgid` fixture to validate both UID/GID subordinate range behavior.

**Integration role**
- Baseline subuid input used to validate selective range removal logic.
- Entry order differs from `subgid` (`foo` first here), likely useful for checking logic independent of lexical/file order.

**Risks**
- If code implicitly depends on sorted input, this ordering difference could expose (or hide) bugs.
- Limited fixture size means multi-range-per-user and malformed-line handling are not exercised here.

**Study notes**
- Verify whether test assertions normalize ordering or compare exact file text.
- Review companion test scripts/expected outputs to confirm intended order-sensitivity behavior.

