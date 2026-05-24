# Research: sources/multimedia/v4l-utils/lib/libv4l2rds/libv4l2rds.c

Source group: `group-026287-eec046df03cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/lib/libv4l2rds/libv4l2rds.c`

**Purpose**
- Implements the full `libv4l2rds` decode pipeline: raw RDS block stream (`A/B/C/D`) -> validated group assembly -> per-group semantic decode into `struct v4l2_rds`.
- Exposes lifecycle/API helpers (`v4l2_rds_create/destroy/reset/add`) plus string mapping helpers (PTY, country, language, coverage) and last-group access.

**Important symbols and configuration**
- `struct rds_private_state`: private decoder state; embeds public `struct v4l2_rds` as first field for casting.
- State machine: `enum rds_state` (`RDS_EMPTY` ... `RDS_C_RECEIVED`) in `v4l2_rds_add`.
- Group-independent decode: `rds_decode_a/b/c/d` (PI, group metadata, TP/PTY, raw block storage).
- Group-specific decode dispatch: `decode_group[16]` -> `rds_decode_group0/1/2/3/4/8/10/14`.
- Robustness strategy: repeated-value confirmation before accepting many fields (PI, PTY, ECC/LC, PS/PTYN segments, TMC groups).
- TMC path:
  - `rds_decode_group8`, `rds_decode_tmc_single_group`, `rds_decode_tmc_multi_group`,
  - `rds_tmc_decode_additional` (label/data parsing),
  - tuning helpers (`rds_add_tmc_station`, `rds_add_tmc_af`, `rds_decode_tmc_tuning`).
- AF conversion and lists: `rds_decode_af`, `rds_add_af_to_list`, `rds_add_af`.
- Lookup tables for PTY/language/country/coverage translation.

**Dependencies**
- Platform V4L2 headers (`<linux/videodev2.h>` or OpenBSD `<sys/videoio.h>`).
- Public contract from `../include/libv4l2rds.h` (types, flags, array limits like `MAX_*`).
- Standard C/POSIX headers (`time.h`, `string.h`, etc.).

**Integration role**
- Core decode engine behind any user-space component consuming V4L2 RDS blocks.
- `v4l2_rds_add()` is the operational entry point: one block in, bitmask of updated fields out, with cumulative state in `handle`.

**Risks / notable code-level concerns**
- `rds_check_eon_entry`: loop uses `i <= handle->rds_eon.size`; likely one-past-end read risk.
- `rds_tmc_decode_additional`: `memset(fields, 0, sizeof(*fields))` clears only first additional-field slot, not whole array.
- EON update logic appears inverted in places:
  - variant 12: `new_a = (eon_entry->lsf == lsf_on)` then update when equal.
  - variant 13: `new_a/new_b` use equality for “new” checks, potentially missing true changes and flagging unchanged values.
- Multi-group TMC bit buffering/index math is dense and easy to regress; boundary validation relies on message length/sequence correctness.

**Study notes**
- Cross-check with `libv4l2rds.h` for field capacities and `MAX_*` limits to validate overflow safety.
- Validate EON/TMC behavior against IEC 62106 / ISO 14819 expectations (especially “accept on repeat” and update semantics).
- Useful targeted tests: malformed block order, repeated/changed PI/PTY, AF announcements, EON variants 12/13, TMC multi-group completion.

---

### `sources/multimedia/v4l-utils/lib/libv4l2rds/meson.build`

**Purpose**
- Meson build definition for producing/installing shared library `libv4l2rds` and publishing pkg-config metadata.

**Important symbols/configuration**
- Sources: `libv4l2rds.c`.
- Installed API header: `../include/libv4l2rds.h`.
- Library config:
  - `library('v4l2rds', ...)`
  - `soversion: '0'`, `version: '0.0.0'`
  - optional `-fvisibility=hidden` when `have_visibility`.
- Declares and overrides Meson dependency:
  - `dep_libv4l2rds = declare_dependency(link_with: libv4l2rds)`
  - `meson.override_dependency('libv4l2rds', dep_libv4l2rds)`
- `pkg.generate(...)` exports pkg-config entry `libv4l2rds`.

**Dependencies**
- Explicit: `dep_threads`.
- Include paths via `v4l2_utils_incdir` from the parent project.

**Integration role**
- Integrates this library into the broader v4l-utils build graph and external consumers via pkg-config + Meson dependency override.

**Risks / notes**
- Hardcoded ABI versioning (`0` / `0.0.0`) means ABI-change discipline must be enforced manually.
- Thread dependency is linked even though this unit is decode-focused; worth confirming if inherited project policy vs actual need.

**Study notes**
- Check top-level Meson for `have_visibility`, `dep_threads`, `v4l2_utils_incdir` definitions and install/export expectations across sibling libs.

