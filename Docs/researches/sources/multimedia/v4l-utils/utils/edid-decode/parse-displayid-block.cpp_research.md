# Research: sources/multimedia/v4l-utils/utils/edid-decode/parse-displayid-block.cpp

Source group: `group-026303-e3e0c1b31615`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/v4l-utils/utils/edid-decode/parse-cta-block.cpp`

- **Purpose**
  - Core CTA-861 parser/validator for `edid-decode`: decodes CTA data blocks (video/audio/vendor/HDR/HDMI Forum/etc.), maps timing codes (VIC/HDMI VIC/RID), builds preferred/native timing lists, and enforces spec consistency with `fail()`/`warn()` diagnostics.

- **Important symbols/configuration**
  - Large static timing/rate tables: `edid_cta_modes1`, `edid_cta_modes2`, `rids`, `rid2vic`, `vf_rate_values`, HDMI VIC map.
  - Lookup/mapping helpers: `find_vic_id`, `find_hdmi_vic_id`, `find_rid`, `rid_fps_to_vic`, `hdmi_vic_to_vic`.
  - Main decoders: `cta_audio_block`, `cta_svd`, `cta_hdmi_block`, `cta_hf_scdb`, `cta_vfdb`, `cta_vfpdb`, `cta_nvrdb`, `cta_rcdb`, `cta_sldb`, `cta_block`.
  - Lifecycle: `preparse_cta_block()` collects cross-block context; `parse_cta_block()` decodes/validates; `cta_resolve_svrs()` resolves symbolic references; `check_cta_blocks()` performs global CTA checks.

- **Dependencies**
  - Heavy reliance on `edid_state` shared state (`cta`, `base`, `dispid`) and shared helpers from `edid-decode.h` (`print_timings`, `calc_ovt_mode`, `calc_cvt_mode`, `match_timings`, `timings_close_match`, `memchk`, `hex_block`, `containerid2s`, etc.).
  - Uses many OUIs/constants (`kOUI_HDMI`, `kOUI_HDMIForum`, `kOUI_Dolby`, …).

- **Integration role**
  - Central bridge between raw CTA bytes and normalized timing/audio/HDR capability model used by later checks and output formatting.
  - Feeds CTA findings into DisplayID cross-check paths (`check_cta_blocks` vs `dispid` native size/resolution).

- **Risks / notable issues**
  - `cta_close_match_to_vic()` and `cta_matches_vic()` second loop appears to index `edid_cta_modes1` instead of `edid_cta_modes2` for VIC 193+, likely a bug.
  - Very stateful parse order assumptions (e.g., HDMI VSDB adjacency rules) can create fragile behavior if malformed-but-common EDIDs are encountered.
  - Large hardcoded tables are correctness-critical; maintenance drift with CTA revisions is a long-term risk.
  - Many spec rules are strict `fail()` checks; practical interop may require nuanced severity tuning.

- **Study notes**
  - Best read in phases: (1) static maps, (2) block dispatch in `cta_block`, (3) preparse/parse/check pipeline.
  - Track fields mutated in `cta` to understand cross-block validations (VIC sets, native/preferred timing vectors, HDMI max-rate fields).

---

### FILE: `sources/multimedia/v4l-utils/utils/edid-decode/parse-di-ext-block.cpp`

- **Purpose**
  - Parses DI (Display Information) extension block sections: digital interface, display device traits, capabilities, and transfer curves.

- **Important symbols/configuration**
  - Entry point: `parse_di_ext_block`.
  - Sub-parsers: `parse_digital_interface`, `parse_display_device`, `parse_display_caps`, `parse_display_xfer`.
  - Extensive byte/bitfield decoding with explicit reserved-bit validation.

- **Dependencies**
  - Uses shared output/error helpers (`block_hex_dump`, `hex_block`, `memchk`, `fail`) and shared `edid_state::data_block` labeling.

- **Integration role**
  - Adds legacy DI extension coverage complementary to CTA/DisplayID paths; mostly independent parsing/validation surface.

- **Risks / notable issues**
  - Some naming/wording inconsistencies (“Capabities”, typo in “convertred”) indicate low-risk presentation defects.
  - Validity checks are strict; legacy/nonconformant devices may trigger frequent failures.

- **Study notes**
  - Byte offsets are fixed; easiest approach is cross-referencing spec table offsets while reading each parser in order.

---

### FILE: `sources/multimedia/v4l-utils/utils/edid-decode/parse-displayid-block.cpp`

- **Purpose**
  - Full DisplayID parser (v1.x and v2.x), including many timing block types, product/display parameters, interface features, tiled topology, adaptive sync, AR/VR blocks, vendor blocks, and CTA-in-DisplayID passthrough.

- **Important symbols/configuration**
  - Dispatcher: `displayid_block()` and top-level `parse_displayid_block()`.
  - Validation helpers: `check_displayid_datablock_revision`, `check_displayid_datablock_length`, `set_displayid_native_res`.
  - Timing decoders: `parse_displayid_type_1_7_timing`, `type_2`, `type_3`, `type_4_8`, `type_5`, `type_6`, `type_9`, `type_10`.
  - Cross-block consistency: `preparse_displayid_block`, `check_displayid_blocks`.
  - Rich state flags in `dispid` (presence, native size, stereo, YCbCr420, AR/VR, preferred timings).

- **Dependencies**
  - Strong coupling with CTA parser (`cta_block`, `find_vic_id`, `find_hdmi_vic_id`) and global EDID/base metadata.
  - Uses many shared math/format helpers and OUI constants.

- **Integration role**
  - Primary modern metadata path; provides structured capability model and timing sets used by final consistency checks across EDID/CTA/DisplayID.

- **Risks / notable issues**
  - Very broad scope and deep branching increase regression risk when extending new DisplayID revisions.
  - Multiple “reserved” validations and version-gated interpretations require careful spec synchronization.
  - AR/VR sections are complex and dense; easy area for subtle decoding/validation mistakes.

- **Study notes**
  - Read with a tag-centric approach (0x00/0x20, 0x21, 0x22, 0x2a, 0x2c/0x2d, 0x81 are high-impact).
  - Follow `dispid` flags from parse to `check_displayid_blocks()` to understand mandatory-block policy.

---

### FILE: `sources/multimedia/v4l-utils/utils/edid-decode/parse-eld.cpp`

- **Purpose**
  - Parses baseline ELD (EDID-Like Data) for audio-capable interfaces and reuses CTA audio/speaker decoders.

- **Important symbols/configuration**
  - Single function: `parse_eld_baseline`.
  - Extracts MNL, SAD count, connection type, audio latency, speaker allocation, port ID, manufacturer/model/product name, then delegates SAD parsing to `cta_audio_block`.

- **Dependencies**
  - Depends on CTA parsers (`cta_sadb`, `cta_audio_block`) and utility helpers (`manufacturer_name`, `extract_string`, `hex_block`, `fail`).

- **Integration role**
  - Audio diagnostics path separate from normal EDID block parsing; bridges ELD payload to existing CTA audio reporting logic.

- **Risks / notable issues**
  - Manual offset/length arithmetic; overflow checks exist but are critical.
  - Manufacturer string ownership/freeing is not shown here; safety depends on `manufacturer_name` contract.

- **Study notes**
  - Good example of parser reuse: CTA SAD logic is leveraged rather than reimplemented.

---

### FILE: `sources/multimedia/v4l-utils/utils/edid-decode/parse-hdcp.cpp`

- **Purpose**
  - Dumps HDCP register/capture state for primary (and optional secondary) link: KSVs, status bits, FIFO content, HDCP2 status fields.

- **Important symbols/configuration**
  - `parse_hdcp` interprets fixed offsets in `hdcp` blob and prints flags from `Bcaps`, `Bstatus`, `RxStatus`.

- **Dependencies**
  - Relies on `memchk` to detect absent secondary-link payload; otherwise mostly standalone formatting.

- **Integration role**
  - Diagnostic parser for HDCP state, not EDID structure parsing; useful for link/authentication troubleshooting.

- **Risks / notable issues**
  - No explicit `size` bounds checks despite `size` argument; assumes sufficiently large buffer.
  - Secondary-link `Ri'` prints the same byte twice (`hdcp_sec[9], hdcp_sec[9]`), likely a typo.

- **Study notes**
  - Treat as register dump formatter; verify buffer contract at caller sites.

---

### FILE: `sources/multimedia/v4l-utils/utils/edid-decode/parse-if.cpp`

- **Purpose**
  - Parses HDMI/CTA InfoFrames: Vendor-specific, AVI, SPD, Audio, MPEG Source, NTSC VBI, DRM metadata.

- **Important symbols/configuration**
  - Header validator: `parse_if_hdr`.
  - Vendor-specific branches: `parse_if_vendor`, `parse_if_hdmi`, `parse_if_hdmi_forum`.
  - Core media payloads: `parse_if_avi`, `parse_if_audio`, `parse_if_drm`, plus SPD/MPEG/VBI decoders.
  - Extensive maps for symbolic field decoding (scan/colorimetry/audio allocations/etc.).

- **Dependencies**
  - Uses CTA timing/audio/speaker helpers (`find_vic_id`, `find_hdmi_vic_id`, `find_rid`, `rid_fps_to_vic`, `cta_speaker_map`, `calc_ovt_mode`).
  - Uses global EDID-derived capabilities (`cta.*`) for consistency checks.

- **Integration role**
  - Validates runtime-transmitted InfoFrame content against EDID-advertised capability and spec bit constraints.

- **Risks / notable issues**
  - `parse_if_hdr()` dummy-byte check uses `memchk(x + length + 3, length + 3 - size)` under `length+3 < size`; subtraction underflows (unsigned) and likely checks wrong range.
  - Several strict bit checks can be noisy with real-world source behavior.
  - Large map tables and many special cases increase maintenance burden.

- **Study notes**
  - Start with `parse_if_hdr` + vendor/AVI paths; they carry most interop validation logic.

---

### FILE: `sources/multimedia/v4l-utils/utils/edid-decode/parse-ls-ext-block.cpp`

- **Purpose**
  - Parses Localized String (LS) extension block, including UTF encoding type, country/language IDs, manufacturer/model/serial strings.

- **Important symbols/configuration**
  - Core functions: `parse_string_table`, `parse_ls_ext_block`.
  - Preparse mutator: `preparse_ls_ext_block` anonymizes serial strings when `replace_unique_ids` is enabled.

- **Dependencies**
  - Uses shared helpers (`hex_block`, `memchk`, `replace_checksum`, `fail`) and global privacy flags (`hide_serial_numbers`, `replace_unique_ids`).

- **Integration role**
  - Human-readable localization metadata parser plus privacy-preserving preprocessing hook.

- **Risks / notable issues**
  - Pointer-walk parsing depends on length bytes; malformed tables can stress boundary assumptions.
  - UTF width enforcement is basic (length multiple checks), not full encoding validation.

- **Study notes**
  - Useful reference for how this codebase handles anonymization at preparse stage while preserving checksum correctness.

