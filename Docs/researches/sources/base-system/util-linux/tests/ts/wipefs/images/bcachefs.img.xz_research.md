# Research: sources/base-system/util-linux/tests/ts/wipefs/images/bcachefs.img.xz

Source group: `group-009511-45561c9c7077`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/wipefs/images/bcachefs.img.xz`

### Purpose
Compressed test fixture (`.img.xz`) used by the `wipefs` signature test loop to validate detection of `bcachefs` superblock signatures at multiple canonical offsets.

### Important symbols / configuration
- File format: XZ-compressed disk image, CRC64 (`xz -l`), compressed size `5312 B`, uncompressed size `20 MiB`.
- Deterministic artifact hash: `sha256 c453d362d37f4c535714d12ae6999e7a78f1603ae6c688b76a6b85b73bd003d9`.
- Test harness consumption path:
  - `tests/ts/wipefs/signatures` iterates `images/*.img.xz`, decompresses to `${TS_OUTDIR}/images/${name}.img`, then runs `wipefs --parsable --no-act` (lines 29-37).
- Expected output binding for this fixture:
  - `tests/expected/wipefs/signatures-bcachefs` expects 3 hits at:
    - `0x1018`
    - `0x200018`
    - `0x1300018`

### Dependencies
- Runtime test dependency on `xz` (`ts_check_prog "xz"`).
- Runtime dependency on `wipefs` binary under test (`TS_CMD_WIPEFS`).
- Semantic dependency on `libblkid` bcachefs probing:
  - `bcachefs_idinfo` in `libblkid/src/superblocks/bcache.c` defines bcachefs magics at base offset, `2 MiB`, and `-1 MiB` from end.
  - Expected offsets align with superblock magic offset math (`+0x18` inside superblock): `4 KiB+24`, `2 MiB+24`, `(size-1 MiB)+24`.

### Integration role
- This fixture is a regression anchor for filesystem signature enumeration, specifically ensuring `wipefs --parsable --no-act` reports all bcachefs signature locations for one image.
- It indirectly validates `libblkid` offset scanning behavior as surfaced through `wipefs`.

### Risks
- Binary fixture opacity: content changes are hard to review; accidental regeneration can silently alter expected probe behavior.
- Tooling variance: failures if `xz` is missing or if external/system `wipefs` differs from built test target.
- Coupling risk: when bcachefs probing logic evolves (offset rules, parsing/version handling), this fixture/expected pair can become stale and fail without obvious root cause.

### Study notes
- `file` on decompressed stream identifies: `bcachefs, UUID=e1cf0710-c3cb-498b-9453-d5f3e7dbf9cc, version 1028`.
- Fixture is intentionally tiny compressed vs large raw (sparse/highly compressible image), good for CI portability.
- If updating this artifact, update `tests/expected/wipefs/signatures-bcachefs` in lockstep and verify all three offsets are still emitted.

