# Research: sources/base-system/btrfs-progs/Documentation/dev/Developer-s-FAQ.rst

## Purpose
Comprehensive contributor/developer process guide: patch tags, submission flow, patchset hygiene, mailing-list expectations, branch conventions, licensing/SPDX stance, and development-cycle timing.

## Important symbols/config
- Patch tags: `Signed-off-by`, `Reviewed-by`, `Acked-by`, `Tested-by`, `CC`, `Fixes`, ordering recommendations.
- Prefix conventions: `btrfs:` (kernel) and `btrfs-progs:` (userspace).
- Preferred workflow: email patches first; PR/pull usage is conditional.
- Branch naming guidance (`base`, `for-next`, feature topic branches).
- Explicit SPDX/copyright positioning and rationale.
- Kernel phase mapping: merge window, rc stages, for-next/linux-next behavior.

## Dependencies
- Depends on kernel process docs (`submitting-patches`, coding-style, license rules) and git/email tooling (`git-format-patch`, `git-send-email`).
- Integrates with external btrfs kernel workflow and mailing list culture.

## Integration role
Serves as social+process contract for contribution quality and maintainability. It bridges technical patch content with expected review etiquette and release-cycle timing.

## Risks
- References to external workflow URLs/branch habits can age.
- Mixed normative vs advisory text may be interpreted inconsistently by newcomers.

## Study notes
- High-value sections for new contributors: tag semantics, repeated submissions/changelog handling, and “How not to start” guidance.
