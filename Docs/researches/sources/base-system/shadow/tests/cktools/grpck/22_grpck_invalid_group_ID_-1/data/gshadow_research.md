# Research: sources/base-system/shadow/tests/cktools/grpck/22_grpck_invalid_group_ID_-1/data/gshadow

Source group: `group-004899-0e1df778eaac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/22_grpck_invalid_group_ID_-1/data/group`

**Purpose**
- Test fixture emulating an `/etc/group` file for `grpck` case `22_grpck_invalid_group_ID_-1`.

**Important symbols / configuration**
- Standard 4-field group format: `name:passwd:gid:members`.
- All passwd fields are `x` (shadowed group passwords).
- GID set is mostly canonical/system-like (`0..102`) plus `nogroup` at `65534`.
- No explicit `-1` GID appears in this file chunk.

**Dependencies**
- Parsed by `grpck` (from shadow `cktools`) with expectations tied to Linux group-file semantics.
- Must correspond to companion `gshadow` fixture entries by group name.

**Integration role**
- Serves as the primary group database input for this test case directory.
- Likely paired with test harness logic that checks invalid GID handling (the `-1` condition may be introduced elsewhere, since it is not visible here).

**Risks / edge cases**
- Potential confusion: test name references invalid GID `-1`, but fixture content shown is valid-looking.
- If harness assumes strict consistency, any missing/extra group between this file and `gshadow` can change failure mode away from intended GID validation.

**Study notes**
- Verify where the `-1` condition is injected (another fixture file, command arg, or mutation step).
- Confirm expected `grpck` diagnostics prioritize GID validity vs cross-file consistency checks.

---

## FILE: `sources/base-system/shadow/tests/cktools/grpck/22_grpck_invalid_group_ID_-1/data/gshadow`

**Purpose**
- Companion `/etc/gshadow` fixture for the same `grpck` test case.

**Important symbols / configuration**
- Standard 4-field gshadow format: `name:passwd:admins:members`.
- Most passwd fields are `*` (disabled/locked group passwords).
- `crontab` and `Debian-exim` use `x` instead of `*`, a notable variation.
- Admin/member lists are empty throughout (`::`).

**Dependencies**
- Consumed jointly with `data/group` by `grpck`.
- Name alignment with `group` entries is critical for cross-file validation behavior.

**Integration role**
- Provides shadow-group metadata so `grpck` can validate both structural correctness and inter-file consistency.
- Supports test isolation by supplying a full group namespace rather than minimal sample rows.

**Risks / edge cases**
- Mixed `*` and `x` password markers may trigger parser/validation paths beyond GID checks, depending on tool strictness.
- As with `group`, no direct `-1` marker exists here; intended invalid-ID trigger is not evident in this partial context.

**Study notes**
- Compare expected output for case 22 to ensure failures are due to invalid group ID, not gshadow password-marker interpretation.
- Keep this fixture synchronized with `group` when modifying entries to avoid accidental mismatch-driven failures.

