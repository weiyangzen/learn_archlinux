# Research: sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected/remote-fs.target.requires/hoge-withx20space.mount

Source group: `group-009111-ff90a0360aef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected/remote-fs.target.requires/hoge-withx20space.mount`

**Purpose**
- Expected generated mount unit used by `systemd-fstab-generator` tests.
- Verifies cmdline-derived remote mount translation into a `.mount` unit, including path escaping/unescaping behavior (`withx20space` filename vs `Where=/hoge/with space`).

**Important symbols / configuration**
- `[Unit]`
- `Documentation=man:fstab(5) man:systemd-fstab-generator(8)` links behavior to canonical docs.
- `SourcePath=/proc/cmdline` asserts origin is kernel command line, not `/etc/fstab`.
- `Before=remote-fs.target` ensures ordering before remote filesystem target.
- `[Mount]`
- `What=//foo￾bar` remote source (CIFS UNC-like value as rendered in fixture).
- `Where=/hoge/with space` confirms decoded space in mount point.
- `Type=cifs` marks network filesystem class.
- `Options=rw,seclabel` validates option propagation.

**Dependencies**
- Functional dependency on generator parsing of `/proc/cmdline`.
- Semantic dependency on systemd mount unit naming/escaping rules.
- Target coupling: `remote-fs.target` orchestration for network mounts.

**Integration role**
- Lives under `...remote-fs.target.requires/...`, representing the expected symlink/unit placement for remote mounts.
- Acts as regression coverage for command-line mount entries entering boot dependency graph correctly.

**Risks / edge cases highlighted**
- Encoding/escaping ambiguity in `What` (`￾` character) could mask parser/encoding bugs across locales or test tooling.
- Space handling in mount paths is fragile; mismatch between filename escaping and `Where` decoding is a common regression point.
- CIFS-specific defaults/options may drift if generator logic changes.

**Study notes**
- Compare with sibling expected units in the same test case to map the exact cmdline-to-unit transformation matrix.
- Cross-check against `systemd-fstab-generator(8)` rules for cmdline entries and mount name escaping to confirm why this exact unit filename/content is expected.

