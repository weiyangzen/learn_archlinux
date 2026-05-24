# Research: sources/multimedia/v4l-utils/contrib/lircd2toml.py

Source group: `group-026244-32caa65507ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/v4l-utils/contrib/lircd2toml.py`

- **Purpose:** CLI converter from `lircd.conf` remote definitions to `ir-keytable`/rc-core TOML keymap format (`[[protocols]]`), including protocol normalization for common IR formats.
- **Important symbols/config:**
- `LircdParser`: line-oriented parser for `begin remote` blocks; parses scalar fields, numeric vectors, `codes`, and `raw_codes`.
- `Converter.convert()`: protocol dispatch based on LIRC `flags` (`rc5`, `rc6`, `rcmm`, `space_enc`, `raw_codes`).
- `convert_space_enc/rc5/rc6/rcmm/raw_codes`: build normalized protocol dicts and scancode maps.
- `decode_nec_scancode`, `rev8`, `ffs`, `eq_margin`: protocol-specific bit/timing helpers.
- `writeTOMLFile`: serializer for params, scancodes, and raw pulse trains.
- CLI args: `input`, `-o/--output`, `--encoding` (default `utf-8-sig`), `--preserve-codes` (disables `KEY_` renaming).
- **Dependencies:** Python stdlib only (`sys`, `os` unused, `math`, `argparse`); no third-party modules.
- **Integration role:** Utility in `contrib/` for migrating old LIRC configs into rc-core keymaps that can be shipped/consumed by v4l tooling workflows.
- **Risks/limitations:**
- Heuristic protocol detection (NEC/RC5/etc.) may misclassify edge remotes.
- Parser assumes structure; malformed short lines can cause indexing issues in some paths.
- Uses warnings for unsupported params/flags (`footer`, `slead`, etc.), so output may need manual tuning.
- `raw_codes_sanitise()` silently drops trailing entry for even-length sequences.
- Potential bug in output-open error path: references `filename` (undefined) instead of output/input variable.
- In NEC “inverted” branch, `~p` is passed without explicit bit-width masking, which is risky in Python’s unbounded signed ints.
- **Study notes:** This script encodes a practical compatibility layer from LIRC semantics to rc-core semantics; the core learning value is in the protocol translation rules and scancode bit reshaping (especially RC5/RC6/NEC paths).

---

### FILE: `sources/multimedia/v4l-utils/contrib/meson.build`

- **Purpose:** Meson subdir orchestration for optional `contrib` utilities.
- **Important symbols/config:**
- Linux-gated blocks: `test`, `xc3028-firmware`, and conditional `rds-saa6588` (requires `have_i2c_dev`).
- Always-enabled `subdir('decode_tm6000')`.
- Conditional `gconv` subdir when `have_gconv`, with dependency gating `if_found : [dep_jis, dep_jisx0213]`.
- **Dependencies:** Build-time Meson variables from parent scope (`host_machine`, `have_i2c_dev`, `have_gconv`, `dep_jis`, `dep_jisx0213`).
- **Integration role:** Thin build switchboard tying contrib tools to platform and dependency availability.
- **Risks/limitations:** Behavior depends heavily on correctly defined top-level options/deps; missing or misdetected deps can silently exclude components.
- **Study notes:** Useful for understanding feature gating patterns in this repo’s Meson layout.

---

### FILE: `sources/multimedia/v4l-utils/contrib/v4l_rec.pl`

- **Purpose:** Legacy Perl helper to tune an analog TV station and record using V4L2 + ALSA, ultimately launching `mencoder`.
- **Important symbols/config:**
- Positional args: `station`, optional `standard` (default `PAL-M`), optional `device` (default `/dev/video1`).
- Hardcoded capture settings: audio card/control, output file, video/audio bitrates.
- Hardcoded channel list: `/usr/share/xawtv/ntsc-cable.list`; parses `freq=...` for selected station.
- Runs `v4l2-ctl`, `amixer`, then `exec` of built `mencoder` command string.
- **Dependencies:** External binaries (`v4l2-ctl`, `amixer`, `mencoder`), ALSA setup, xawtv channel list format, analog tuner hardware.
- **Integration role:** Standalone contrib convenience script, not a core library path.
- **Risks/limitations:**
- Very environment-specific and outdated toolchain assumptions.
- Multiple hardcoded values reduce portability.
- Uses shell-interpolated `system`/`exec` strings with unsanitized user args (`station`, `std`, `dev`) -> command injection risk.
- Regex/station parsing can misbehave for special regex chars in station names.
- **Study notes:** Primarily historical/operational glue; good reference for old analog capture workflows, but not robust for modern production use.

