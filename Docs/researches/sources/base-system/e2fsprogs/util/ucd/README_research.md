# Research: sources/base-system/e2fsprogs/util/ucd/README

Source group: `group-001993-04011445574c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/util/ucd/README`

**Purpose**
- Documents how this directory vendors a *minimal* subset of Unicode Character Database (UCD) artifacts for Unicode `11.0.0`.
- Explains these files are used only to regenerate `lib/ext2fs/utf8data.h` during Unicode-version refreshes, not for normal runtime distribution.

**Important symbols / configuration**
- Fixed Unicode version anchor: `11.0.0`.
- Canonical upstream locations:
  - Version-pinned: `http://www.unicode.org/Public/11.0.0/ucd/`
  - Rolling latest: `http://www.unicode.org/Public/UCD/latest/`
- Included file set (renamed with version suffix), e.g. `CaseFolding-11.0.0.txt`, `UnicodeData-11.0.0.txt`.
- Integrity hints via listed `md5sums` for expected local files.

**Dependencies**
- External dependency on Unicode.org UCD source files.
- Implied dependency on e2fsprogs generation tooling that consumes these text files to rebuild `utf8data.h`.
- Mentions Linux kernel source tree as another source of the same data set.

**Integration role**
- Acts as provenance and reproducibility metadata for Unicode data embedded into ext2/ext4 UTF-8 handling tables.
- Serves as operator/developer instructions for future Unicode upgrades (where to fetch, what files, what checksums).

**Risks**
- `http://` links (not `https://`) are legacy and weaker for transport integrity if used directly.
- `DerivedCombiningClass.txt` checksum is `d41d8cd...` (empty-file MD5), which may be intentional placeholder behavior but is easy to misinterpret and could break naive automation.
- Version lock at `11.0.0` can drift from newer Unicode standards, potentially causing normalization/casefold behavior lag if not regularly updated.
- MD5 is collision-weak for security; acceptable for accidental-corruption checks but not strong authenticity validation.

**Study notes**
- For upgrade research, trace where `utf8data.h` is generated and which scripts parse each listed UCD file.
- Confirm whether the empty `DerivedCombiningClass.txt` is expected by build scripts or a relic.
- Compare e2fsprogs Unicode version policy with kernel-side Unicode table update cadence to assess compatibility expectations.

