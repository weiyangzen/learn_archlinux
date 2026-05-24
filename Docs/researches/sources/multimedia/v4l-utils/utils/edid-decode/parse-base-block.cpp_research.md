# Research: sources/multimedia/v4l-utils/utils/edid-decode/parse-base-block.cpp

Source group: `group-026302-54ea3185b3f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/utils/edid-decode/LICENSE`
- **Purpose:** Declares permissive MIT-style licensing terms for `edid-decode` sources.
- **Important terms/config:** Copyright holders include Red Hat (2006–2012) and Cisco (2018–2024). Requires retaining copyright + permission text.
- **Integration role:** Governs reuse/distribution for this subproject inside `v4l-utils`.
- **Risks:** Downstream packaging must preserve notice text; warranty disclaimer is explicit.
- **Study notes:** Treat all touched files in this directory as MIT-licensed unless overridden per-file.

## `sources/multimedia/v4l-utils/utils/edid-decode/README`
- **Purpose:** Contributor/process guide for patches, sample EDIDs, naming conventions, and wasm/web build usage.
- **Important symbols/config:** EDID filename schema (`<vendor>-<model>-<port>[-tileX]`), `meson setup ... --cross-file wasm-crossfile.txt`, and `python3 -m http.server` for local serving.
- **Dependencies:** linux-media mailing list workflow, DCO `Signed-off-by`, Meson, Emscripten toolchain.
- **Integration role:** Defines data hygiene for EDID corpus and how browser build is produced.
- **Risks:** Artificial EDIDs are explicitly discouraged; malformed naming reduces dataset consistency.
- **Study notes:** Use this as canonical policy when adding fixtures under data/test trees.

## `sources/multimedia/v4l-utils/utils/edid-decode/calc-gtf-cvt.cpp`
- **Purpose:** Implements formula-based timing generation for GTF and CVT modes.
- **Important symbols/config:** `calc_gtf_mode`, `calc_cvt_mode`, wrappers `edid_gtf_mode`/`edid_cvt_mode`; constants like `CELL_GRAN`, `CVT_RB_MIN_VBLANK`, `RB_CVT_V1/V2/V3`, `RB_ALT`.
- **Dependencies:** `timings` struct + flags from `edid-decode.h`; math/rounding behavior.
- **Integration role:** Used by CLI options (`--gtf`, `--cvt`) and by parsing paths that derive/check timings.
- **Risks:** Boundary-sensitive rounding/ceil/floor can shift porch/blanking; RBv3 custom `hblank`/`vblank` constraints may produce unexpected clamping.
- **Study notes:** Validate against VESA examples and edge cases (interlace, overscan, RBv3 early-vsync).

## `sources/multimedia/v4l-utils/utils/edid-decode/calc-ovt.cpp`
- **Purpose:** Implements OVT timing computation algorithm.
- **Important symbols/config:** `calc_ovt_mode`, helpers `roundup_to_power_of_two`, `greatest_power_of_two_divider`; hard constraints like `MaxChunkRate`, `MinClockRate420`, `PixelClockGranularity`.
- **Dependencies:** `gcd` from core, `timings` struct, math + `<numeric>`.
- **Integration role:** Backs CLI `--ovt` mode generation and RID-based timing output.
- **Risks:** Fatal exit on invalid helper input; iterative search loop correctness depends on granularity math and divisibility constraints.
- **Study notes:** Cross-check computed totals with CTA RID tables and high-refresh cases (240/360/480 Hz).

## `sources/multimedia/v4l-utils/utils/edid-decode/ddc.cpp`
- **Purpose:** Runtime I2C/DDC access for EDID, SCDC, HDCP, and reliability polling.
- **Important symbols/config:** I2C addresses (`EDID_ADDR`, `SCDC_ADDR`, `HDCP_PRIM_ADDR`), `read_edid_block`, `read_edid`, `test_reliability`, `read_hdcp*`, `read_scdc*`, timestamp helpers.
- **Dependencies:** Linux I2C ioctls (`I2C_RDWR`, `i2c_msg`), `parse_data`, `hex_block`, system calls (`open`, `ioctl`, `usleep`).
- **Integration role:** Activated only when built with `__HAS_I2C_DEV__`; powers CLI `--i2c-*` workflows.
- **Risks:** Hardware/bus fragility, partial read semantics, infinite loop in `read_hdcp_ri`, subtle assumptions about extension-block overrides and HDCP register map.
- **Study notes:** Good target for fault-injection testing (NACKs, short reads, adapter permissions).

## `sources/multimedia/v4l-utils/utils/edid-decode/edid-decode.1.in`
- **Purpose:** Authoritative man page for behavior, standards coverage, and CLI options.
- **Important symbols/config:** Documents decode/check modes, conversion output formats, timing calculators (`--cvt/--gtf/--ovt`), and I2C/DDC options.
- **Dependencies:** Must track actual CLI parser in `edid-decode.cpp`.
- **Integration role:** User-facing contract; also useful for downstream packaging/help consistency.
- **Risks:** Drift from implementation can mislead users; very broad option surface increases maintenance burden.
- **Study notes:** Compare against `usage()` text and getopt table for sync checks.

## `sources/multimedia/v4l-utils/utils/edid-decode/edid-decode.cpp`
- **Purpose:** Main executable entrypoint: option parsing, input extraction, decode orchestration, checks, and output formatting.
- **Important symbols/config:** global `state`, `options[]`, `long_options`, `parse_edid`, `extract_edid*` heuristics, `print_timings`, `edid_to_file`, parser entrypoints for InfoFrame/ELD/SCDC/HDCP, calculator parsers (`parse_cvt/gtf/ovt`).
- **Dependencies:** `edid_state` API (`parse_*`, `check_*`), timing lookup helpers, I2C functions (conditional), Meson-provided version/SHA macros.
- **Integration role:** Central coordinator connecting all parser modules and timing calculators.
- **Risks:** Large monolithic control flow; global mutable state and option side effects; parsing heuristics may accept ambiguous input formats.
- **Study notes:** Highest-priority file for refactor mapping: split CLI parsing, I/O extraction, and report generation.

## `sources/multimedia/v4l-utils/utils/edid-decode/edid-decode.h`
- **Purpose:** Core shared interface/types/state for all decode modules.
- **Important symbols/config:** `timings`, `timings_ext`, `parse_data`, `edid_state` (large state machine), RB flags, warning/failure macros, function prototypes across CTA/DisplayID/ELD/SCDC/HDCP paths.
- **Dependencies:** STL containers, C string helpers, compile-time `__HAS_I2C_DEV__` toggles.
- **Integration role:** Contract layer linking all `.cpp` units; also defines behavioral invariants via comments.
- **Risks:** High coupling and broad mutable state surface in `edid_state`; macro-based `min/max` can conflict with other headers.
- **Study notes:** Map ownership of each `edid_state` sub-struct to corresponding parser file for maintainability review.

## `sources/multimedia/v4l-utils/utils/edid-decode/meson.build`
- **Purpose:** Build manifest for `edid-decode` target.
- **Important symbols/config:** `edid_decode_sources` list, conditional inclusion of `ddc.cpp`, `-D__HAS_I2C_DEV__` define, `meson.override_find_program('edid-decode', ...)`, man page registration.
- **Dependencies:** Meson, C++ compiler header detection (`linux/i2c-dev.h`).
- **Integration role:** Controls feature gating of live I2C support at compile time.
- **Risks:** Platform-dependent behavior changes when I2C headers missing; tests/docs should account for option availability differences.
- **Study notes:** Confirm CI matrix covers both with-I2C and without-I2C builds.

## `sources/multimedia/v4l-utils/utils/edid-decode/oui.h`
- **Purpose:** Data table for known OUIs/CIDs/PNP-ASCII mappings.
- **Important symbols/config:** `oneoui(...)` entries (HDMI, HDMI Forum, VESA, vendor OUIs, ascii Apple ID).
- **Dependencies:** Included twice with different `oneoui` macro definitions (enum-like constants and switch cases).
- **Integration role:** Drives vendor name decoding and validation in `data_block_oui` / `oui_name`.
- **Risks:** Stale or incomplete registry causes unknown-OUI warnings and weaker diagnostics.
- **Study notes:** Keep aligned with IEEE OUI/CID lists and known HDMI/CTA ecosystem identifiers.

## `sources/multimedia/v4l-utils/utils/edid-decode/parse-base-block.cpp`
- **Purpose:** Parses and validates EDID base block; hosts DMT/established timings databases and descriptor decoders.
- **Important symbols/config:** Large `dmt_timings` table, `established_timings12`, `established_timings3_dmt_ids`, `parse_base_block`, `check_base_block`, descriptor handlers (`detailed_*`), string extraction/encoding tables (`cp437`, ISO-8859-1 map).
- **Dependencies:** Core printing/check helpers (`print_timings`, `fail/warn`, checksum helpers), CTA preparse data for cross-validation.
- **Integration role:** Foundational decode stage that seeds global state used by extension-block parsing and final conformity checks.
- **Risks:** Static tables are correctness-critical; legacy EDID quirks and mixed-spec behavior (1.3 vs 1.4) create many conditional paths.
- **Study notes:** Regression tests should focus on descriptor edge cases (range limits, serial/name strings, SPWG detection, border/DTD anomalies).

