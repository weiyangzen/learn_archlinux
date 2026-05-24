# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/02_chgpasswd_multiple_groups/data/gshadow

Source group: `group-005661-c0756b88d830`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/02_chgpasswd_multiple_groups/data/gshadow`

### Purpose
Test fixture for a `chgpasswd` grouptools scenario (`02_chgpasswd_multiple_groups`) that validates updating passwords for more than one group in `/etc/gshadow`-style data.

### Important symbols / configuration
- Format matches `gshadow` entries: `group:password:administrators:members`.
- Most groups use locked password marker `*` (no usable group password).
- Two key test targets contain templated password fields:
  - `disk:@PASS_DES test2@::`
  - `nogroup:@PASS_DES test@::`
- `@PASS_DES ...@` appears to be a test-harness token for deterministic DES-based hash material.
- `crontab:x::` and `Debian-exim:x::` include `x`, likely representing a non-locked placeholder state distinct from `*`.

### Dependencies
- Depends on the test harness/parser that:
  - Treats this file as canonical `gshadow` input.
  - Expands/interprets `@PASS_DES ...@` tokens.
- Depends on `chgpasswd` behavior for group password updates and hash handling.

### Integration role
- Serves as initial or expected-state data in a multi-group password update test.
- Provides broad baseline system groups plus two explicit password-bearing groups to verify batch update semantics across multiple targets.

### Risks / edge cases
- Token expansion is critical; if `@PASS_DES ...@` is not resolved consistently, test outcomes may be misleading.
- Mixing `*` and `x` states can expose parser/tool differences; useful but can also create brittle assertions if semantics are assumed incorrectly.
- Realistic distro-specific group set may make tests sensitive if fixture normalization changes.

### Study notes
- When tracing this test, focus first on how the harness processes `@PASS_DES`.
- Compare pre/post `gshadow` for `disk` and `nogroup` specifically; other entries are mostly control/background.
- Verify whether assertions check exact hashes or only successful password-state transitions.

