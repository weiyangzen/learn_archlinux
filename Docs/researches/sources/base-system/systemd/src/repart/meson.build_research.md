# Research: sources/base-system/systemd/src/repart/meson.build

Source group: `group-008782-d71a42eacca4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/repart/iso9660.c`

- **Purpose**: Implements ISO9660 helper logic for `systemd-repart`: timestamp encoding, directory timestamp encoding, and constrained string validation/formatting for volume metadata fields.
- **Important symbols/configuration**:
  - `iso9660_datetime_zero()` fills an `iso9660_datetime` with ASCII zero fields and `zone=0`.
  - `validate_tm()` enforces bounded `struct tm` ranges before ISO conversion (`tm_mon`, `tm_mday`, `tm_hour`, `tm_min`, `tm_sec`).
  - `iso9660_datetime_from_usec()` converts `usec_t` to full ISO9660 timestamp (`YYYYMMDDhhmmssdd + zone`), clamps leap second to 59, rejects negative or >4-digit years, encodes zone in 15-minute units.
  - `iso9660_dir_datetime_from_usec()` converts to compact directory timestamp (`iso9660_dir_time`), requiring year to fit `uint8_t` offset-from-1900 form.
  - `iso9660_set_string()` validates allowed charset and fixed-width field size, then space-pads.
  - `iso9660_volume_name_valid()`, `iso9660_system_name_valid()`, `iso9660_publisher_name_valid()` enforce allowed chars and max lengths (32/32/128).
- **Dependencies**:
  - Internal utilities: `localtime_or_gmtime_usec()` (`time-util.h`), `log_error_errno()` + `SYNTHETIC_ERRNO` (`log.h`), `xsprintf()` (`stdio-util.h`), charset macros + `in_charset()` (`string-util.h`).
  - Data types from `iso9660.h`.
- **Integration role**: Data-sanitization boundary between generic timestamps/strings and packed ISO9660 on-disk structures used during image/partition artifact generation in `repart`.
- **Risks**:
  - Uses `tm_gmtoff`; portability depends on libc/platform support.
  - Leap seconds are intentionally degraded to `59`, which may lose exactness.
  - Charset policy intentionally permits lowercase for a-chars (pragmatic but spec-looser behavior).
  - Year handling differs between full timestamp (4-digit absolute year) and dir timestamp (`tm_year` byte); edge cases near limits need test coverage.
- **Study notes**:
  - `assert_cc(sizeof(buf)-1 == offsetof(struct iso9660_datetime, zone))` is a layout guard tying formatter output to struct packing.
  - `iso9660_set_string()`’s space-padding is critical for fixed-size descriptor fields; not NUL-terminated by design.

### FILE: `sources/base-system/systemd/src/repart/iso9660.h`

- **Purpose**: Defines packed ISO9660 and El Torito on-disk layout types, constants for block placement, and API surface used by writer code.
- **Important symbols/configuration**:
  - Block topology constants: `ISO9660_BLOCK_SIZE=2048`, `ISO9660_START=16`, fixed block indices for primary descriptor, El Torito descriptor, terminal descriptor, boot catalog, root directory, and `ISO9660_SIZE=5`.
  - Packed structs for descriptors and entries: `iso9660_primary_volume_descriptor`, `iso9660_directory_entry`, `iso9660_datetime`, `iso9660_dir_time`, `iso9660_eltorito_descriptor`, `el_torito_*`.
  - Endianness dual fields (`le*` and `be*`) mirror ISO9660 spec requirements.
  - `assert_cc(sizeof(...)=2048)` checks enforce exact sector-sized records for key descriptors.
  - Function declarations for timestamp/string helpers and name validators.
- **Dependencies**:
  - `shared-forward.h` for common systemd typedefs/macros (`usec_t`, assertions).
  - `sparse-endian.h` for endian-annotated integer types (`le16_t`, `be32_t`, etc.).
- **Integration role**: Contract layer shared by ISO9660 serialization code; ensures binary compatibility and deterministic sector layout in built images.
- **Risks**:
  - Any packing/alignment/compiler behavior drift would corrupt disk layout; `_packed_` and size asserts mitigate but don’t validate every field offset.
  - `ident[1]` flexible-tail style in `iso9660_directory_entry` requires careful manual sizing in callers.
  - Hard-coded block plan assumes minimal ISO9660 footprint for this use case; extensions may require revisiting constants.
- **Study notes**:
  - Full descriptor structs are spec-shaped templates; writers likely fill only subset fields while reserving strict padding.
  - The split between `iso9660_datetime` (ASCII) and `iso9660_dir_time` (binary compact) matches spec dual date formats.

### FILE: `sources/base-system/systemd/src/repart/meson.build`

- **Purpose**: Build and install rules for the `repart` component, including `systemd-repart` binaries and repart definition files.
- **Important symbols/configuration**:
  - Gated by `conf.get('ENABLE_REPART') != 1` with `subdir_done()`.
  - Builds `systemd-repart` from extracted sources including `repart.c` and `iso9660.c`.
  - Builds `systemd-repart.standalone` reusing `systemd-repart` objects and linking static systemd libs.
  - Declares external deps: `blkid`, `fdisk`, `mount`, `openssl` cflags/deps.
  - Installs multiple predefined `.repart.d` config snippets for `confext`, `portable`, `sysext`.
- **Dependencies**:
  - Meson template variables (`executable_template`, static libs, install dir variables) from upper-level build scripts.
  - External system libraries/toolchain pkg-config integration.
- **Integration role**: Connects ISO9660 helper implementation (`iso9660.c`) into distributable binaries and ships default repart policy fragments for common image types.
- **Risks**:
  - Feature gating can silently skip build outputs if `ENABLE_REPART` is off.
  - Standalone variant links many static libs; ABI/size/link-order issues can surface differently than shared build.
  - Installed definition files are operational defaults; wrong install paths or mismatched content affect runtime repart behavior.
- **Study notes**:
  - Presence of `iso9660.c` in `extract` confirms ISO9660 logic is first-class in repart binary, not optional plugin code.
  - Installed config set suggests repart is used in multiple artifact contexts (`confext`, `portable`, `sysext`) with root/verity/sig variants.

