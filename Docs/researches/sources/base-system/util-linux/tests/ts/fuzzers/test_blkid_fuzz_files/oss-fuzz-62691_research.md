# Research: sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz_files/oss-fuzz-62691

Source group: `group-009430-c581d9cc13ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz_files/oss-fuzz-55318`

### Purpose
Corpus sample for `util-linux` `blkid` fuzz/regression testing (inferred from path and filename).  
This seed appears to target a **bcachefs** probe path with extra cross-filesystem noise.

### Important symbols / configuration
- Size: `134,034` bytes.
- Early magic: `SKUL` at offset `4` (matches bcachefs superblock signature shape).
- `file(1)` identifies it as bcachefs with:
  - UUID `46bd306f-80ad-4cd0-af4f-147e7d85f393`
  - label `"Label"`
  - version/min version `13`
  - device `18`, `20` devices
- Additional embedded strings/signatures:
  - `Label` at offsets `4168`, `14884`
  - `rom1fs` at `18689`
  - `NTFS    ` at `70803`
  - `BEA01` at `132534`

### Dependencies
Consumed by the `test_blkid_fuzz_files` harness data set; effective behavior depends on `libblkid` probe implementations and probe-order logic.

### Integration role
Likely regression seed for OSS-Fuzz issue `55318`: validates that blkid handles a mostly-sparse image with a valid-looking bcachefs header plus conflicting trailing signatures without crashes or unsafe reads.

### Risks
- Mixed signatures can cause false-positive/priority regressions if probe ordering changes.
- Large sparse/zero-heavy payload may hide edge cases behind fast-path assumptions.
- If tests assert exact type resolution, future probe-priority changes may destabilize expected outputs.

### Study notes
- Header bytes are mostly zero except `SKUL` + marker bytes near start.
- Recommended quick triage commands used here: `file`, `strings -a`, `grep -aob`, `xxd -l 160`.

---

## FILE: `sources/base-system/util-linux/tests/ts/fuzzers/test_blkid_fuzz_files/oss-fuzz-62691`

### Purpose
Corpus sample for `blkid` fuzzing that stresses **multi-signature collision handling** and parser robustness across many filesystem detectors.

### Important symbols / configuration
- Size: `16,863` bytes.
- `file(1)` reports generic `data` (not cleanly classifiable).
- Starts like an NTFS boot sector (`eb cf 90 4e 54 46 53 20 20 20 20`).
- Key embedded markers (offsets from `grep -aob`):
  - `NTFS    `: `3`, `687`, `3273`, `6394`, `10255`
  - `CD00`: `639`
  - `XFSB_`: `1255`, `1433`, `6448`, `6626`
  - `FVE-F!`: `1606`, `6799`
  - `FVE-FS`: `4287`, `10779`
  - `EFI PART`: `2775`, `5329`, `9752`
  - `MSDOSW`: `1656`, `3815`, `6849`, `10307`
  - `MSWIN4.1`: `3443`, `7591`
  - `FAT31`: `3886`, `10378`
  - `EXFAT`: `8593`, `13591`, `14351`, `15322`, `16357`
  - `FAT12`: `14080`, `15051`, `16086`
  - `LUKS`: `9249`
  - `NXSB`: `8815`, `13079`
  - `rom0fs`: `13141`

### Dependencies
Relies on the full `libblkid` probing stack and decision order among filesystem signatures.

### Integration role
Likely an OSS-Fuzz regression seed (`62691`) for malformed/composite inputs that exercise:
- competing signature detection,
- boundary checks across many probe handlers,
- resilience to repeated/contradictory metadata blocks.

### Risks
- Non-deterministic classification risk if probe priority or confidence rules change.
- High parser-surface coverage can expose latent OOB/overflow bugs during future refactors.
- Repeated signature blocks may increase CPU work or trigger pathological probe paths.

### Study notes
- Structure looks mutation-heavy: repeated clusters and mirrored signature regions.
- Useful for testing “first-match vs best-match” behavior and safety under conflicting superblock-like data.

