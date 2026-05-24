# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-multi-softdep/etc/modprobe.d/dumb-softdep2.conf

Source group: `group-003579-e18e746325b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-multi-softdep/etc/modprobe.d/dumb-softdep.conf`

- **Purpose**
  - Defines multiple `softdep` lines to test how `modprobe` handles repeated soft dependency declarations for the same module across pre/post phases.

- **Important symbols / configuration**
  - `softdep mod-softdep-a pre: mod-foo-a`
  - `softdep mod-softdep-a pre: mod-foo-b`
  - `softdep mod-softdep-a post: mod-foo-c`
  - `softdep mod-softdep-b pre: mod-foo-a`
  - Uses `pre:` and `post:` qualifiers, which should affect load ordering around the target module.

- **Dependencies expressed**
  - For `mod-softdep-a`: two pre-deps (`mod-foo-a`, `mod-foo-b`) and one post-dep (`mod-foo-c`).
  - For `mod-softdep-b`: one pre-dep (`mod-foo-a`).

- **Integration role in testsuite**
  - Part of `test-multi-softdep` rootfs fixture; likely combined with other `.conf` files to verify merge/aggregation behavior when softdeps for the same module are split across files.

- **Risks / edge cases**
  - Ordering and dedup semantics may vary if parser behavior changes.
  - Multi-line softdep definitions for one module can expose bugs in accumulation or overwrite logic.

- **Study notes**
  - Compare resulting dependency graph with `dumb-softdep2.conf` to confirm cross-file union behavior for `mod-softdep-b`.
  - Validate whether pre/post groups stay phase-correct after merge.

---

### `sources/base-system/kmod/testsuite/rootfs-pristine/test-multi-softdep/etc/modprobe.d/dumb-softdep2.conf`

- **Purpose**
  - Adds an additional softdep rule for `mod-softdep-b` in a separate file, focused on `post:` dependencies.

- **Important symbols / configuration**
  - `softdep mod-softdep-b post: mod-foo-b mod-foo-c`
  - Single line with multiple post modules on the same directive.

- **Dependencies expressed**
  - For `mod-softdep-b`: post-deps `mod-foo-b` and `mod-foo-c`.
  - Complements pre-dep from `dumb-softdep.conf` (`mod-foo-a`).

- **Integration role in testsuite**
  - Works with `dumb-softdep.conf` to test multi-file composition for one module (`mod-softdep-b`) across both pre and post phases.

- **Risks / edge cases**
  - Potential parser/merge bugs if later files override instead of append.
  - Multi-token `post:` list could reveal tokenization/order issues.

- **Study notes**
  - Key expected merged view for `mod-softdep-b`: `pre: mod-foo-a`, `post: mod-foo-b mod-foo-c`.
  - Good fixture for checking deterministic output ordering when dependencies originate from different config files.

