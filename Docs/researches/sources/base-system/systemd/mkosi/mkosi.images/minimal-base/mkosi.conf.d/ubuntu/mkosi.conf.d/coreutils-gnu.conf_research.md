# Research: sources/base-system/systemd/mkosi/mkosi.images/minimal-base/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf

Source group: `group-008525-b2c1c7350f19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/mkosi/mkosi.images/minimal-base/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils-gnu.conf`

**Purpose**
- Overrides Ubuntu package selection for most releases to force GNU coreutils and avoid the `uutils` implementation.

**Important symbols / configuration**
- `[TriggerMatch]`
  - `Distribution=ubuntu`
  - `Release=!jammy`
  - `Release=!noble`
- `[Content] Packages=`
  - `coreutils-from-gnu` (explicitly include GNU variant)
  - `coreutils-from-uutils-` and `rust-coreutils-` (negative package entries to remove/avoid these)

**Dependencies**
- mkosi’s trigger and package list semantics (including `!` release exclusions and `-` package removal form).
- Ubuntu package naming in the configured apt sources.

**Integration role**
- Acts as the default Ubuntu path for non-`jammy`/`noble` builds in this `minimal-base` image tree.
- Complements `coreutils.conf`, which handles `jammy` and `noble`.

**Risks**
- Package-name drift across Ubuntu releases could break install resolution.
- Assumes removal syntax is supported/unchanged by mkosi package processing.
- Comment indicates known breakage in `uutils`; if distro defaults change again, this policy may become stale.

**Study notes**
- Verify how mkosi merges multiple `Packages=` entries and handles `*-` removals.
- Check release-specific package availability for `coreutils-from-gnu` in target Ubuntu suites.

---

### FILE: `sources/base-system/systemd/mkosi/mkosi.images/minimal-base/mkosi.conf.d/ubuntu/mkosi.conf.d/coreutils.conf`

**Purpose**
- Defines the `jammy` and `noble` Ubuntu path to install standard `coreutils`.

**Important symbols / configuration**
- `[TriggerMatch]`
  - `Distribution=ubuntu`
  - `Release=jammy`
  - `Release=noble`
- `[Content] Packages=`
  - `coreutils`

**Dependencies**
- mkosi trigger matching on Ubuntu release names.
- Availability of `coreutils` package in Ubuntu jammy/noble repos.

**Integration role**
- Provides explicit per-release exception handling for `jammy`/`noble`.
- Together with `coreutils-gnu.conf`, creates a release-split policy:
  - `jammy`/`noble`: `coreutils`
  - other Ubuntu releases: GNU-specific override file.

**Risks**
- If additional Ubuntu releases need this legacy behavior, they will not match unless added.
- Potential overlap/precedence confusion if future configs also match `jammy`/`noble`.

**Study notes**
- Confirm mkosi config precedence when multiple fragments could match.
- Track whether `jammy`/`noble` eventually need harmonization with the GNU override approach.

