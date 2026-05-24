# Research: sources/base-system/coreutils/tests/chgrp/default-no-deref.sh

Source group: `group-001173-25ad6d6f0c33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/chgrp/basic.sh`
- **Purpose:** Broad behavioral regression test for `chgrp` covering direct changes, recursive changes, symlink handling, `--reference`, no-op updates, and ctime semantics.
- **Important symbols/config:** `g1/g2` from `groups`; `d_files='d d/f3'`; uses `-R`, `-h`, `--reference`, empty group arg `''`, and `chown --from` to validate transitions.
- **Dependencies:** `tests/init.sh` helpers (`path_prepend_`, `require_membership_in_two_groups_`, `require_local_dir_`, `fail`, `Exit`), `stat`, `ls`, `chown`, `sleep`, shell `case`.
- **Integration role:** Acts as the main end-to-end contract test for `chgrp` semantics across files, dirs, symlinks, and platform quirks.
- **Risks:** Platform-dependent behavior around symlink metadata support and ctime update on no-op change (explicit OpenBSD/Darwin exceptions); local FS requirement indicates known NFS fragility.
- **Study notes:** Good map of expected default dereference behavior: plain `chgrp symlink` affects referent, `-h` targets link itself; also verifies operation on unreadable/unsearchable file modes.

### `sources/base-system/coreutils/tests/chgrp/default-no-deref.sh`
- **Purpose:** Verifies default recursive mode (`chgrp -R`) does not traverse symlink targets.
- **Important symbols/config:** `g2` target group; topology `d/s -> ../f`; captures initial `f` group in `g_init`.
- **Dependencies:** `require_membership_in_two_groups_`, `require_local_dir_`, `stat --printf=%g`.
- **Integration role:** Guards a critical safety invariant preventing unintended ownership/group changes outside walked tree.
- **Risks:** Narrow scenario (single symlink shape) but precise for default dereference rule.
- **Study notes:** Complements `recurse.sh` and `posix-H.sh` by asserting baseline before `-H/-L` overrides.

### `sources/base-system/coreutils/tests/chgrp/deref.sh`
- **Purpose:** Tests explicit symlink-group mutation (`-h`) vs referent mutation (`--dereference`/default).
- **Important symbols/config:** Probes support with `chgrp -h ... 2>/dev/null` and skips if unsupported; uses numeric parsing via `ls -ln` field 5.
- **Dependencies:** `skip_`, two-group membership precondition, symlink-capable filesystem.
- **Integration role:** Validates split semantics between link inode and referent inode, including idempotent repeated `-h`.
- **Risks:** `ls -ln` field parsing can be format-sensitive across unusual `ls` variants; test already tuned for GNU coreutils environment.
- **Study notes:** Useful for understanding fallback policy: unsupported link ownership operations are treated as skip, not failure.

### `sources/base-system/coreutils/tests/chgrp/from.sh`
- **Purpose:** Validates `chgrp --from=...` filtering logic, diagnostics, numeric parsing, and symlink behavior with `--no-dereference`.
- **Important symbols/config:** Requires root; checks verbose retained-message text; tests octal-like `010` group input; validates link-only modification.
- **Dependencies:** `require_root_`, `compare`, `id -nu`, `ls -n`, `ln -s`.
- **Integration role:** Covers newer selective-change feature (`--from`) and user-facing diagnostic correctness.
- **Risks:** Root-only path reduces CI coverage on non-privileged runners; expected diagnostic name resolution may vary with NSS/user DB but guarded with fallback.
- **Study notes:** Confirms `--from` applies to link metadata when paired with `--no-dereference`, not referent.

### `sources/base-system/coreutils/tests/chgrp/no-x.sh`
- **Purpose:** Ensures correct failure and normalized diagnostic when recursively processing a readable but non-searchable directory.
- **Important symbols/config:** `skip_if_root_`; builds `d/no-x/y` then `chmod u=rw d/no-x`; post-processes stderr variants using `sed`; expects `$EACCES`.
- **Dependencies:** `getlimits_` (for `EACCES` text), `compare`, local dir requirement.
- **Integration role:** Stabilizes error-contract across fts/backend differences by normalizing multiple acceptable raw diagnostics.
- **Risks:** Message normalization is brittle if upstream wording changes again; still robust to known variants.
- **Study notes:** Pattern is shared across other `*/no-x` tests; good reference for portability-oriented stderr normalization.

### `sources/base-system/coreutils/tests/chgrp/posix-H.sh`
- **Purpose:** Verifies POSIX `-H` semantics: follow symlink command-line arguments, but not symlinks encountered during traversal.
- **Important symbols/config:** Structure with `1s -> 1`, `2/2s -> ../3`; changed set vs not-changed set; skips symlink entries when validating due to platform limits.
- **Dependencies:** two-group membership, local FS, `ls -dgn`.
- **Integration role:** Standards conformance test for recursive traversal policy under `-H`.
- **Risks:** Validation via `ls` parsing; symlink metadata unsupported on some systems so checks intentionally avoid asserting link group.
- **Study notes:** Demonstrates transitive effect: passing `1s` on CLI causes traversal into `1`, while nested `2/2s` is not followed.

### `sources/base-system/coreutils/tests/chgrp/recurse.sh`
- **Purpose:** Ad-hoc matrix test of `-R` with default, `-L`, and `-H` over directory symlinks.
- **Important symbols/config:** Topology `d/s -> ../e`, later `link -> d`; verifies `e/ee` and `d/dd` group states after each mode.
- **Dependencies:** two-group membership, local FS, `ls -ln` parsing.
- **Integration role:** Practical regression coverage for traversal-mode differences and command-line symlink handling.
- **Risks:** Slightly less structured than formal POSIX test, but valuable for real-world traversal combinations.
- **Study notes:** Confirms behavior ladder: default `-R` no follow, `-L` follow all, `-H` follow command-line symlink only.

