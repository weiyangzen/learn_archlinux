# Research: sources/base-system/file/magic/scripts/create_filemagic_flac

Source group: `group-002064-2af6b6feeb57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/file/magic/scripts/create_filemagic_flac`

### Purpose
Generates `file(1)` magic rule lines for FLAC sample-rate detection, intended to be pasted into `magic/Magdir/audio` (explicitly around the “common sample rates” area referenced in comments). It computes standard and derived sample rates, formats them as magic entries, and emits sorted output between cut markers.

### Important symbols / configuration
- `target=magic/Magdir/audio`: declared destination context (informational only; script does not write it).
- `a_ground_fs=(16384000 22579200 24576000)`: crystal clock families used as source frequencies.
- `def_fs_n=512`, `min_fs_n=4`: divisors controlling base and minimum sample-rate derivation.
- `max_fs_n=$((8 * min_fs_n))` then halving loop (`n=n/2`): generates rate multipliers/dividers in powers of two.
- Magic formatting constants:
  - Mask: `belong&0xfffff0` (`16777200`).
  - Compared value: `$((samplerate * 16))`.
  - Offset/test prefix: `>>17`.
- Output framing:
  - `## start cutting >>>`
  - sorted rule lines (`sort -k5 -n`)
  - `## <<< stop cutting`

### Dependencies
- Runtime: `bash`.
- External tools: `bc`, `sed`, `sort`, `printf`.
- Assumes `LANG=C` for stable numeric/text formatting.

### Integration role
Acts as a code-generation helper for the `file` magic database workflow. Maintainers run it to refresh or expand FLAC sample-rate magic entries instead of manually enumerating rates.

### Risks / caveats
- `target` is unused; no automatic file update, so integration is manual and error-prone.
- Uniqueness check `[[ ! "${stripped_rates[@]}" =~ ${stripped_rate} ]]` is regex/substring based and can mis-match edge cases.
- `sort -k5 -n` depends on field structure from tabs/spaces in generated lines; fragile if format changes.
- Requires `bc`; missing dependency causes failure.
- Comment typo/ambiguity (“should be necessary”) suggests intended logic may not be fully validated.

### Study notes
- The script encodes FLAC sample-rate value mapping as `sample_rate * 16` under mask `0xfffff0`, matching the referenced magic pattern style.
- Derived rates come from oscillator families and power-of-two scaling, reflecting common digital audio clocking conventions.
- Best next hardening steps (if editing later): exact-match dedup (associative array), explicit dependency checks, and optional direct patch mode for `magic/Magdir/audio`.

