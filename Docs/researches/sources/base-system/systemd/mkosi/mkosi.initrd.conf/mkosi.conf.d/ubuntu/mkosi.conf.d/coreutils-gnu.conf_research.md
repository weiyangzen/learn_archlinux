# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf

Source group: `group-008530-6b38972c3946`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf`

**Purpose**
- Ubuntu-specific mkosi fragment to force GNU coreutils on selected Ubuntu releases, explicitly avoiding uutils/rust variants (per file comment).

**Important symbols / configuration**
- `[TriggerMatch]`
  - `Distribution=ubuntu`
  - `Release=!jammy`
  - `Release=!noble`
- `[Content] Packages=`
  - Adds: `coreutils-from-gnu`
  - Removes/negates: `coreutils-from-uutils-`, `rust-coreutils-` (package-list subtraction syntax)

**Dependencies**
- mkosi’s config-fragment merge and `TriggerMatch` evaluation.
- Availability/naming of Ubuntu packages: `coreutils-from-gnu`, `coreutils-from-uutils`, `rust-coreutils`.

**Integration role**
- Acts as the default Ubuntu path for releases other than jammy/noble in this initrd build config.
- Complements `coreutils.conf`, which handles jammy/noble separately.

**Risks**
- Release gating drift: new Ubuntu releases will fall into this file automatically; that is intentional but could break if package names change.
- Negative package entries depend on mkosi package-resolution semantics; misinterpretation could leave unwanted providers installed.
- Comment indicates known uutils issues; if upstream packaging behavior changes, this override may become stale.

**Study notes**
- Confirm mkosi’s exact package subtraction behavior for trailing `-` entries in `Packages=`.
- Verify on target Ubuntu release that `coreutils-from-gnu` exists and resolves cleanly in initrd image builds.

---

## `sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils.conf`

**Purpose**
- Ubuntu mkosi fragment for jammy/noble that uses standard `coreutils` package directly.

**Important symbols / configuration**
- `[TriggerMatch]`
  - `Distribution=ubuntu`
  - `Release=jammy`
  - `Release=noble`
- `[Content] Packages=`
  - `coreutils`

**Dependencies**
- mkosi trigger matching and fragment selection.
- Ubuntu package `coreutils` on jammy/noble.

**Integration role**
- Provides an explicit exception path for jammy/noble, while other Ubuntu releases are handled by `coreutils-gnu.conf`.
- Likely a compatibility split tied to package availability or behavior differences across Ubuntu releases.

**Risks**
- If jammy/noble packaging changes, this file may diverge from newer-release behavior and reintroduce provider mismatches.
- Overlap/conflict risk is low but depends on mkosi’s multi-fragment merge order; both files rely on mutually exclusive `Release` rules.

**Study notes**
- Validate that jammy/noble should intentionally avoid `coreutils-from-gnu` and rely on `coreutils`.
- Check whether future LTS additions need to be listed here or left to the non-jammy/non-noble rule.

