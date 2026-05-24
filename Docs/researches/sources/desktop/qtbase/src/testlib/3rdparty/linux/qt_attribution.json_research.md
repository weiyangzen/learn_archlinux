# Research: sources/desktop/qtbase/src/testlib/3rdparty/linux/qt_attribution.json

Source group: `group-014704-f2050c9ac19a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/testlib/3rdparty/linux/LICENSE.txt`
**Purpose**
- Vendored license text for Linux `perf_event` UAPI copy, including GPLv2 terms plus Linus Torvalds syscall-note preface.

**Important legal/config points**
- GPLv2 redistribution/modification obligations are present in full.
- The preface explicitly states normal kernel syscall use by user programs is not treated as derived work.
- Warranty disclaimer and liability limitation sections are included.

**Dependencies / integration role**
- Serves as the legal companion to `perf_event_p.h` and attribution metadata.
- Referenced by `qt_attribution.json` via `"LicenseFile": "LICENSE.txt"`.

**Risks**
- Compliance risk if header updates happen without synchronized license/attribution updates.
- Misinterpretation risk if consumers read GPLv2 text but miss syscall-note context.

**Study notes**
- Treat this as compliance artifact, not runtime code.
- For Qt packaging/audits, this file is the authoritative bundled license text for this third-party import.

---

### `sources/desktop/qtbase/src/testlib/3rdparty/linux/REUSE.toml`
**Purpose**
- REUSE metadata declaring SPDX license/copyright for vendored `perf_event_p.h`.

**Important symbols/configuration**
- `version = 1`
- Annotation scope: `path = ["perf_event_p.h"]`, `precedence = "closest"`
- `SPDX-License-Identifier = "GPL-2.0-only WITH Linux-syscall-note"`
- Explicit upstream copyright holders.

**Dependencies / integration role**
- Integrates with REUSE/SPDX tooling for automated license scanning and CI compliance.
- Aligns licensing metadata with `qt_attribution.json` and file header SPDX tag.

**Risks**
- Drift risk if `perf_event_p.h` is replaced but SPDX/copyright block not updated.
- Tooling ambiguity risk if multiple overlapping REUSE annotations are added later.

**Study notes**
- This is the machine-readable compliance source; keep it synchronized with upstream header and attribution JSON.

---

### `sources/desktop/qtbase/src/testlib/3rdparty/linux/perf_event_p.h`
**Purpose**
- Vendored Linux UAPI header exposing `perf_event_open` ABI types/constants for Qt Test on Linux/Android.

**Important symbols/configuration**
- Event type enums: `perf_type_id`, `perf_hw_id`, `perf_sw_ids`, cache enums.
- Sampling/record format flags: `PERF_SAMPLE_*`, `PERF_FORMAT_*`, `PERF_RECORD_*`.
- Core ABI struct: `struct perf_event_attr` with versioned sizes `PERF_ATTR_SIZE_VER0..VER8`.
- mmap ring buffer ABI: `struct perf_event_mmap_page`.
- ioctl controls: `PERF_EVENT_IOC_*`.
- Data interpretation types: `union perf_mem_data_src`, `struct perf_branch_entry`, `union perf_sample_weight`.
- Numerous `/* non-ABI */` sentinels (`*_MAX`) indicate internal bounds, not stable API contracts.

**Dependencies**
- Includes: `<linux/types.h>`, `<linux/ioctl.h>`, `<asm/byteorder.h>`.
- Endianness-dependent layouts guarded by `__LITTLE_ENDIAN_BITFIELD` / `__BIG_ENDIAN_BITFIELD`.

**Integration role**
- Provides local, stable compile-time interface for QtTest perf-related functionality without depending on system headers at build time.
- Bridges Qt testlib code to kernel perf event syscall/ioctl/mmap protocol.

**Risks**
- Kernel-version skew: vendored header may lag/lead runtime kernel capabilities.
- ABI misuse risk: bitfields, flags, and struct-size negotiation in `perf_event_attr` must match kernel expectations.
- Architecture/endian risk: wrong endianness defines break field interpretation.
- Maintenance risk: large surface area; easy to miss semantic changes in upstream UAPI updates.

**Study notes**
- Focus learning on: `perf_event_attr` lifecycle, `sample_type`/record layout coupling, and mmap ring-buffer ordering semantics (`data_head/data_tail` barriers).
- Treat comments describing record wire formats as ABI documentation, not optional guidance.

---

### `sources/desktop/qtbase/src/testlib/3rdparty/linux/qt_attribution.json`
**Purpose**
- Qt third-party attribution manifest entry for the vendored Linux perf header.

**Important symbols/configuration**
- Component identity: `"Id": "linuxperf"`, `"Name": "Linux Performance Events"`.
- Scope: `"QDocModule": "qttestlib"`, `"QtUsage": "Used on Linux and Android in the Qt Test module."`
- Upstream traceability: repository URL, upstream file path, version (`"6.13"`), PURL.
- Licensing mapping: `"LicenseId": "GPL-2.0-only WITH Linux-syscall-note"`, `"LicenseFile": "LICENSE.txt"`.
- Update policy notes and SPDX normalization guidance (deprecated `GPL-2.0` vs `GPL-2.0-only`).

**Dependencies / integration role**
- Feeds Qt’s attribution/compliance tooling and published third-party notices.
- Connects legal metadata to actual vendored file (`"Files": "perf_event_p.h"`).

**Risks**
- Metadata drift (version, upstream path, license text linkage) can create compliance/reporting inaccuracies.
- If header is updated without this file, provenance trail weakens.

**Study notes**
- Use this as the canonical “why this file is here” record.
- Cross-check consistency among `qt_attribution.json`, `REUSE.toml`, SPDX header tag, and `LICENSE.txt` during updates.

