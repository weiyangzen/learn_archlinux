# Research: sources/multimedia/gstreamer/security-advisories/alert-template.md

Source group: `group-023727-1cc9c1c471eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/security-advisories/alert-template.md`
- **Purpose:** Canonical authoring template for new GStreamer security advisories.
- **Important symbols/config:** Placeholder fields for SA/CVE/ZDI IDs, date, affected versions, release/patch links, section skeleton (`Details`, `Impact`, `Workarounds`, etc.).
- **Dependencies:** Site markdown renderer, `.vertical-table` styling, internal `/releases/...` and `/src/...` link conventions.
- **Integration role:** Ensures consistent advisory structure and machine/human readability across all SA documents.
- **Risks & study notes:** Placeholder drift (`XXXX`) can leak to published docs; validate ID/date/version/link completeness before publishing.

## `sources/multimedia/gstreamer/security-advisories/sa-2016-0001.md`
- **Purpose:** Advisory for VMNC decoder integer overflow + uninitialized output memory.
- **Important symbols/config:** `GStreamer-SA-2016-0001`, `CVE-2016-9445`, `CVE-2016-9446`, affected `gst-plugins-bad` version ranges.
- **Dependencies:** CVE entries, GNOME Bugzilla bug 774533, two upstream patch commits.
- **Integration role:** Early-era baseline for exploitability language (crash/RCE/info leak) and plugin-disable workaround guidance.
- **Risks & study notes:** Includes explicit binary workaround (`libgstvmnc.*`), useful for operational mitigation playbooks.

## `sources/multimedia/gstreamer/security-advisories/sa-2016-0002.md`
- **Purpose:** Advisory for multiple FLC/FLI/FLX decoder memory safety issues.
- **Important symbols/config:** `GStreamer-SA-2016-0002`, four CVEs, affected versions listed under `gst-plugins-bad`.
- **Dependencies:** Two Bugzilla tickets + five `gst-plugins-good` patch commits.
- **Integration role:** Documents multi-CVE bundled fix and backport expectations.
- **Risks & study notes:** **Consistency risk:** details/patches refer to `gst-plugins-good` while affected/solution text says `gst-plugins-bad`.

## `sources/multimedia/gstreamer/security-advisories/sa-2019-0001.md`
- **Purpose:** RTSP parser heap overflow advisory.
- **Important symbols/config:** `GStreamer-SA-2019-0001`, `CVE-2019-9928`, generic affected `gst-plugins-bad`.
- **Dependencies:** CVE record, release note/tarball links, MR 157.
- **Integration role:** Tracks server-response-driven client-side RCE risk.
- **Risks & study notes:** **Potential package mismatch:** affected says `gst-plugins-bad`, solution says `gst-plugins-base 1.16.0`.

## `sources/multimedia/gstreamer/security-advisories/sa-2021-0001.md`
- **Purpose:** ID3v2 out-of-bounds read crash risk advisory.
- **Important symbols/config:** `GStreamer-SA-2021-0001`, `CVE-2021-3522`, affected `gst-plugins-base` incl. legacy `0.10.36`.
- **Dependencies:** 1.18.4 release notes/tarball + direct commit patch link.
- **Integration role:** Illustrates targeted parser hardening with single-CVE remediation.
- **Risks & study notes:** No workaround section; incident responders rely on upgrade/patch path only.

## `sources/multimedia/gstreamer/security-advisories/sa-2021-0002.md`
- **Purpose:** Matroska demuxing use-after-free advisory.
- **Important symbols/config:** `GStreamer-SA-2021-0002`, `CVE-2021-3497`, affected `gst-plugins-good`.
- **Dependencies:** CVE DB, 1.18.4 artifacts, patch commit.
- **Integration role:** One of coordinated Matroska security fixes from same disclosure date.
- **Risks & study notes:** RCE marked “possible”; prioritize parser fuzzing around error paths.

## `sources/multimedia/gstreamer/security-advisories/sa-2021-0003.md`
- **Purpose:** Matroska demuxing heap corruption advisory.
- **Important symbols/config:** `GStreamer-SA-2021-0003`, `CVE-2021-3498`, affected `gst-plugins-good <=1.18.3`.
- **Dependencies:** CVE DB + 1.18.4 release and patch links.
- **Integration role:** Companion to SA-2021-0002 in same subsystem/release window.
- **Risks & study notes:** Shared release/patch cadence suggests fix-bundle testing over isolated regression testing.

## `sources/multimedia/gstreamer/security-advisories/sa-2021-0004.md`
- **Purpose:** RealMedia demux OOB read advisory.
- **Important symbols/config:** `GStreamer-SA-2021-0004` (no CVE in file), affected `gst-plugins-ugly`.
- **Dependencies:** 1.18.4 release links + patch commit.
- **Integration role:** Tracks non-CVE-tagged crash bug with security impact.
- **Risks & study notes:** Uses `ID` singular (not `IDs`), minor schema inconsistency for parsers.

## `sources/multimedia/gstreamer/security-advisories/sa-2021-0005.md`
- **Purpose:** Stack corruption in `gst_ffmpeg_channel_layout_to_gst()` advisory.
- **Important symbols/config:** `GStreamer-SA-2021-0005`, affected `gst-libav <=1.18.3`, high-channel-count trigger.
- **Dependencies:** 1.18.4 release artifacts + patch commit.
- **Integration role:** Documents boundary assumptions (64 channels) in codec bridge logic.
- **Risks & study notes:** No CVE field; keep local SA IDs mapped in internal vulnerability trackers.

## `sources/multimedia/gstreamer/security-advisories/sa-2022-0001.md`
- **Purpose:** AVI demuxer heap overwrite advisory.
- **Important symbols/config:** `GStreamer-SA-2022-0001`, `CVE-2022-1921`, affected `gst-plugins-good <1.20.3`.
- **Dependencies:** CVE DB + 1.20.3 release artifacts + patch.
- **Integration role:** Start of June 2022 demuxer hardening cluster.
- **Risks & study notes:** Impact text includes “effect code execution” wording typo; semantics still clear.

## `sources/multimedia/gstreamer/security-advisories/sa-2022-0002.md`
- **Purpose:** Matroska/WebM decompression-path heap overwrite advisory.
- **Important symbols/config:** `GStreamer-SA-2022-0002`, four CVEs, mkv demux with zlib/bz2/lzo.
- **Dependencies:** CVE records, 1.20.3 release links, patch.
- **Integration role:** Multi-CVE advisory for compression backend attack surface.
- **Risks & study notes:** Prioritize test corpus covering all three decompression modes.

## `sources/multimedia/gstreamer/security-advisories/sa-2022-0003.md`
- **Purpose:** QuickTime/MP4 (`qtdemux`) decompression heap overwrite advisory.
- **Important symbols/config:** `GStreamer-SA-2022-0003`, `CVE-2022-2122`.
- **Dependencies:** CVE DB, 1.20.3 release links, patch.
- **Integration role:** Complements 2022 demuxer family issues in a separate format parser.
- **Risks & study notes:** Single “Patch 1” label implies room for future patch chaining.

## `sources/multimedia/gstreamer/security-advisories/sa-2022-0004.md`
- **Purpose:** `gst_matroska_demux_add_wvpk_header` heap overwrite advisory.
- **Important symbols/config:** `GStreamer-SA-2022-0004`, `CVE-2022-1920`.
- **Dependencies:** CVE DB, 1.20.3 release, patch link.
- **Integration role:** Narrow-function vulnerability attribution aids code owner triage.
- **Risks & study notes:** Combined with SA-2022-0002 indicates sustained Matroska risk concentration.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0001.md`
- **Purpose:** FLAC image-tag integer overflow leading to heap overwrite.
- **Important symbols/config:** `SA-2023-0001`, `ZDI-CAN-20775`, `CVE-2023-37327`, dual fix lines `1.22.4/1.20.7`.
- **Dependencies:** CVE DB + two stable-branch release paths + MR patch.
- **Integration role:** Demonstrates dual-branch maintenance policy in advisories.
- **Risks & study notes:** Verify both branch backports when building distro advisories.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0002.md`
- **Purpose:** `subparse` SRT heap overwrite advisory.
- **Important symbols/config:** `SA-2023-0002`, `ZDI-CAN-20968`, `CVE-2023-37328`.
- **Dependencies:** CVE DB, plugins-base release artifacts for 1.22.4 and 1.20.7, MR patch.
- **Integration role:** Tracks subtitle parser memory-safety risk.
- **Risks & study notes:** Subtitle parsers recur in later years; good fuzzing target category.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0003.md`
- **Purpose:** PGS subtitle decoder heap overwrite advisory.
- **Important symbols/config:** `SA-2023-0003`, `ZDI-CAN-20994`, `CVE-2023-37329`.
- **Dependencies:** CVE DB, dual release links, MR patch.
- **Integration role:** Completes subtitle-focused June 2023 trio.
- **Risks & study notes:** Cross-check Blu-ray subtitle pipelines in downstream products.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0004.md`
- **Purpose:** RealMedia demux integer overflow/heap overwrite advisory.
- **Important symbols/config:** `SA-2023-0004`, `ZDI-CAN-21443`, affected `gst-plugins-ugly`.
- **Dependencies:** 1.22.5 and 1.20.7 release references + MR patch.
- **Integration role:** One of paired RealMedia advisories sharing same fix.
- **Risks & study notes:** No CVE listed; track by ZDI+SA ID.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0005.md`
- **Purpose:** Second RealMedia overflow advisory (same component class as 0004).
- **Important symbols/config:** `SA-2023-0005`, `ZDI-CAN-21444`, same affected versions and patch as 0004.
- **Dependencies:** Same dual release links and MR 5072 patch.
- **Integration role:** Distinct report ID mapped to shared remediation.
- **Risks & study notes:** High duplication; ensure internal DB doesn’t collapse separate IDs incorrectly.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0006.md`
- **Purpose:** MXF uncompressed-video integer overflow/heap overwrite advisory.
- **Important symbols/config:** `SA-2023-0006`, `ZDI-CAN-21660`, `CVE-2023-40474`.
- **Dependencies:** CVE DB, 1.22.6 release, shared MR 5362 patch.
- **Integration role:** Paired with SA-2023-0007 under one patchset.
- **Risks & study notes:** Solution text says “releases” plural for single version; minor editorial issue.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0007.md`
- **Purpose:** MXF AES3-audio integer overflow/heap overwrite advisory.
- **Important symbols/config:** `SA-2023-0007`, `ZDI-CAN-21661`, `CVE-2023-40475`.
- **Dependencies:** CVE DB, 1.22.6 release, same MR 5362 patch as 0006.
- **Integration role:** Component-variant split of same underlying parser family.
- **Risks & study notes:** Shared patch note explicitly links sibling advisory.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0008.md`
- **Purpose:** H.265 parser integer overflow causing stack overwrite.
- **Important symbols/config:** `SA-2023-0008`, `ZDI-CAN-21768`, `CVE-2023-40476`.
- **Dependencies:** CVE DB, 1.22.6 release, MR 5364 patch.
- **Integration role:** Codec-parser stack safety tracking.
- **Risks & study notes:** “effect code execution” typo repeated; keep normalized severity labels internally.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0009.md`
- **Purpose:** AV1 parser heap overflow advisory.
- **Important symbols/config:** `SA-2023-0009`, `ZDI-CAN-22226`, `CVE-2023-44429`.
- **Dependencies:** CVE DB, 1.22.7 artifacts, MR 5634 patch.
- **Integration role:** Start of Nov 2023 parser hardening pair.
- **Risks & study notes:** AV1 parser appears in multiple later advisories; maintain longitudinal tracking.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0010.md`
- **Purpose:** MXF demuxer use-after-free advisory.
- **Important symbols/config:** `SA-2023-0010`, `ZDI-CAN-22299`, `CVE-2023-44446`.
- **Dependencies:** CVE DB, 1.22.7 release links, MR 5635 patch.
- **Integration role:** Complements 2023 MXF vulnerability history.
- **Risks & study notes:** Impact downgraded to crash-only vs earlier MXF advisories.

## `sources/multimedia/gstreamer/security-advisories/sa-2023-0011.md`
- **Purpose:** Another AV1 parser heap overflow advisory.
- **Important symbols/config:** `SA-2023-0011`, `ZDI-CAN-22300`, IDs include `CVE-2023-50186`.
- **Dependencies:** 1.22.8 release links, MR 5823 patch.
- **Integration role:** Incremental hardening release after 1.22.7 fixes.
- **Risks & study notes:** Title omits CVE while table includes it; schema inconsistency.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0001.md`
- **Purpose:** AV1 tile-list parsing overflow advisory.
- **Important symbols/config:** `SA-2024-0001`, `ZDI-CAN-22873`, `CVE-2024-0444`, affected `<1.22.9`.
- **Dependencies:** CVE DB, 1.22.9 release links, MR 5970 patch.
- **Integration role:** Continues AV1 parser vulnerability chain.
- **Risks & study notes:** Impact wording split over lines; parse-safe but lint-style inconsistent.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0002.md`
- **Purpose:** EXIF parser integer overflow/heap overwrite advisory.
- **Important symbols/config:** `SA-2024-0002`, `ZDI-CAN-23896`, `CVE-2024-4453`, dual branches `<1.24.3` and `<1.22.12`.
- **Dependencies:** CVE DB, two branch release sections, MR 6766 patch.
- **Integration role:** Example of current+old stable support matrix format.
- **Risks & study notes:** Good reference for multi-branch advisory layout conventions.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0003.md`
- **Purpose:** Orc compiler stack overflow advisory (developer toolchain scope).
- **Important symbols/config:** `SA-2024-0003`, `JVN/JPCERT`, `CVE-2024-40897`, affected `orc <0.4.39`.
- **Dependencies:** CVE DB, Orc release note/tarball, MR 191 patch.
- **Integration role:** Distinct from runtime plugin advisories; targets `orcc` users/CI.
- **Risks & study notes:** Explicitly states liborc users not impacted; scope clarity is strong.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0004.md`
- **Purpose:** `gst-rtsp-server` assertion-abort DoS advisory.
- **Important symbols/config:** `SA-2024-0004`, `CVE-2024-44331`, affected `>=1.18.0,<1.24.9`.
- **Dependencies:** CVE DB, 1.24.9 release links, MR 7731 patch.
- **Integration role:** Server-side availability risk entry (non-RCE).
- **Risks & study notes:** Exploit requires assertions-enabled builds and authenticated setup phase.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0005.md`
- **Purpose:** MP4/MOV sample-table integer overflow/OOB write advisory.
- **Important symbols/config:** `SA-2024-0005`, 3 GHSL IDs, `CVE-2024-47537`, affected good `<1.24.10`.
- **Dependencies:** CVE DB, 1.24.10 release, MR 8059 patch.
- **Integration role:** Part of large coordinated Dec 2024 MP4/MOV fix wave.
- **Risks & study notes:** Same patch reused across multiple SA entries; map one-to-many correctly.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0006.md`
- **Purpose:** MP4/MOV sample-table OOB read advisory (raw audio tracks).
- **Important symbols/config:** `SA-2024-0006`, `GHSL-2024-246`, `CVE-2024-47598`.
- **Dependencies:** CVE DB, 1.24.10 release links, MR 8059 patch.
- **Integration role:** Companion to 0005 with lower exploit ceiling.
- **Risks & study notes:** Minor grammar issue (“a out-of-bounds reads”).

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0007.md`
- **Purpose:** MP4/MOV CEA608 closed-caption OOB write advisory.
- **Important symbols/config:** `SA-2024-0007`, `GHSL-2024-195`, `CVE-2024-47539`.
- **Dependencies:** Same release/patch grouping as 0005/0006.
- **Integration role:** Tracks subtitle track-specific demux path risk.
- **Risks & study notes:** Potential code execution mentioned via heap manipulation.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0008.md`
- **Purpose:** ID3v2 parser OOB read + NULL deref advisory.
- **Important symbols/config:** `SA-2024-0008`, `GHSL-2024-235`, `CVE-2024-47542`, affected base `<1.24.10`.
- **Dependencies:** CVE DB, 1.24.10 base release, MR 8033 patch.
- **Integration role:** Non-demux parser hardening item in same disclosure batch.
- **Risks & study notes:** Useful for mapping parser-level crash class to input metadata path.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0009.md`
- **Purpose:** MP4/MOV demuxer OOB read advisory.
- **Important symbols/config:** `SA-2024-0009`, `GHSL-2024-236`, `CVE-2024-47543`.
- **Dependencies:** CVE DB, 1.24.10 links, MR 8059.
- **Integration role:** One of several read/write boundary bugs fixed in shared demux patchset.
- **Risks & study notes:** Crash-only impact; still high parsing surface exposure.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0010.md`
- **Purpose:** MP4/MOV demux integer overflow causing OOB read.
- **Important symbols/config:** `SA-2024-0010`, `GHSL-2024-242`, `CVE-2024-47545`.
- **Dependencies:** CVE DB, 1.24.10, MR 8059.
- **Integration role:** Arithmetic validation issue in same parser family.
- **Risks & study notes:** Distinguish overflow-triggered read bugs from direct bounds bugs in triage.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0011.md`
- **Purpose:** MP4/MOV CENC NULL-deref cluster advisory.
- **Important symbols/config:** `SA-2024-0011`, 3 GHSL IDs, `CVE-2024-47544`.
- **Dependencies:** CVE DB, 1.24.10, MR 8059.
- **Integration role:** Encrypted-content handling robustness record.
- **Risks & study notes:** Multi-report single-CVE mapping; preserve provenance in vuln DB.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0012.md`
- **Purpose:** MP4/MOV sample-table OOB read + missing checks advisory.
- **Important symbols/config:** `SA-2024-0012`, `GHSL-2024-245`, `CVE-2024-47597`.
- **Dependencies:** CVE DB, 1.24.10 release links, MR 8059.
- **Integration role:** Completes sample-table parser issue cluster.
- **Risks & study notes:** Emphasizes error-checking gaps, not only arithmetic overflow.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0013.md`
- **Purpose:** MP4/MOV integer underflow leading to OOB reads.
- **Important symbols/config:** `SA-2024-0013`, `GHSL-2024-243`, `CVE-2024-47546`.
- **Dependencies:** CVE DB, 1.24.10 links, MR 8059.
- **Integration role:** Underflow-specific entry in demux hardening wave.
- **Risks & study notes:** Keep signed/unsigned conversion tests in parser fuzz suite.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0014.md`
- **Purpose:** Cross-module integer overflow causing OOB writes (core allocator + good demux).
- **Important symbols/config:** `SA-2024-0014`, `GHSL-2024-166`, `CVE-2024-47606`, affects both core and `gst-plugins-good`.
- **Dependencies:** CVE DB, 1.24.10 core+good artifacts, two direct commits + combined MR 8032.
- **Integration role:** Rare advisory spanning core + plugin repository components.
- **Risks & study notes:** Critical for downstream patch cherry-picks; both repos must be updated together.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0015.md`
- **Purpose:** MP4/MOV missing checks causing integer underflow/OOB read.
- **Important symbols/config:** `SA-2024-0015`, `GHSL-2024-244`, `CVE-2024-47596`.
- **Dependencies:** CVE DB, 1.24.10 release, MR 8059.
- **Integration role:** Additional edge-case guard fix in same demux area.
- **Risks & study notes:** Distinct CVE but shared patch; dedupe risk in tooling.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0016.md`
- **Purpose:** JPEG decoder NULL-deref via insufficient error handling.
- **Important symbols/config:** `SA-2024-0016`, `GHSL-2024-247`, `CVE-2024-47599`.
- **Dependencies:** CVE DB, 1.24.10 good release, MR 8040.
- **Integration role:** Decoder robustness issue outside MP4/MOV cluster.
- **Risks & study notes:** Good candidate for negative-test corpus around partial decode failures.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0017.md`
- **Purpose:** Matroska/WebM uninitialized stack memory usage advisory.
- **Important symbols/config:** `SA-2024-0017`, `GHSL-2024-197`, `CVE-2024-47540`.
- **Dependencies:** CVE DB, 1.24.10 release, MR 8057 patch.
- **Integration role:** Starts Matroska-focused Dec 2024 sub-cluster.
- **Risks & study notes:** Mentions uninitialized function pointers; potential higher severity despite crash framing.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0018.md`
- **Purpose:** `gst-discoverer-1.0` OOB read advisory.
- **Important symbols/config:** `SA-2024-0018`, `GHSL-2024-248`, `CVE-2024-47600`, affects commandline tool only.
- **Dependencies:** CVE DB, 1.24.10 base release, MR 8034.
- **Integration role:** Tool-specific vulnerability scoping entry.
- **Risks & study notes:** Scope limitation prevents over-alerting library consumers.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0019.md`
- **Purpose:** Matroska/WebM NULL-deref + OOB reads advisory.
- **Important symbols/config:** `SA-2024-0019`, `GHSL-2024-250`, `CVE-2024-47602`.
- **Dependencies:** CVE DB, 1.24.10 good release, MR 8057.
- **Integration role:** Combined fault-class advisory in same demux codepaths as 0017/0020/0021/0030.
- **Risks & study notes:** Shared patch linkage indicates broad parser refactor impact.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0020.md`
- **Purpose:** Matroska/WebM NULL-deref advisory.
- **Important symbols/config:** `SA-2024-0020`, `GHSL-2024-249`, `CVE-2024-47601`.
- **Dependencies:** CVE DB, 1.24.10 good release, MR 8057.
- **Integration role:** Fine-grained issue split under same remediation.
- **Risks & study notes:** Strong candidate for consolidated regression tests across all MR 8057 CVEs.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0021.md`
- **Purpose:** Matroska/WebM NULL-deref advisory (additional site).
- **Important symbols/config:** `SA-2024-0021`, `GHSL-2024-251`, `CVE-2024-47603`.
- **Dependencies:** CVE DB, 1.24.10 good release, MR 8057.
- **Integration role:** Completes multi-CVE Matroska crash set.
- **Risks & study notes:** Many near-duplicate advisories; accuracy in CVE-to-root-cause mapping matters.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0022.md`
- **Purpose:** Vorbis decoder stack buffer overflow advisory.
- **Important symbols/config:** `SA-2024-0022`, `GHSL-2024-115`, `CVE-2024-47538`.
- **Dependencies:** CVE DB, 1.24.10 base release, MR 8035 patch.
- **Integration role:** Audio decoder memory-safety record.
- **Risks & study notes:** Stack overflow class, even crash-labeled, deserves hardened compiler options review.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0023.md`
- **Purpose:** SSA subtitle parser OOB write advisory.
- **Important symbols/config:** `SA-2024-0023`, `GHSL-2024-228`, `CVE-2024-47541`.
- **Dependencies:** CVE DB, 1.24.10 base release, MR 8036.
- **Integration role:** Subtitle parser risk set item.
- **Risks & study notes:** Out-of-bounds write but impact text says crash only; treat as potential higher severity.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0024.md`
- **Purpose:** Opus decoder stack overflow advisory.
- **Important symbols/config:** `SA-2024-0024`, `GHSL-2024-116`, `CVE-2024-47607`.
- **Dependencies:** CVE DB, 1.24.10 base release, MR 8037.
- **Integration role:** Audio decoder bounds-check hardening.
- **Risks & study notes:** Pair with Vorbis advisory for decoder-family audit.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0025.md`
- **Purpose:** gdk-pixbuf decoder NULL-deref advisory.
- **Important symbols/config:** `SA-2024-0025`, `GHSL-2024-118`, `CVE-2024-47613`.
- **Dependencies:** CVE DB, 1.24.10 good release, MR 8041.
- **Integration role:** External-library-backed decoder robustness issue.
- **Risks & study notes:** Useful for verifying plugin wrappers around external decode APIs.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0026.md`
- **Purpose:** Ogg demuxer OOB write advisory.
- **Important symbols/config:** `SA-2024-0026`, `GHSL-2024-117`, `CVE-2024-47615`.
- **Dependencies:** CVE DB, 1.24.10 base release, MR 8038.
- **Integration role:** Demuxer write-primitive issue in non-MP4 formats.
- **Risks & study notes:** Impact text allows potential code execution; prioritize backporting.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0027.md`
- **Purpose:** WAV parser multiple OOB reads advisory.
- **Important symbols/config:** `SA-2024-0027`, 4 GHSL IDs, 4 CVEs.
- **Dependencies:** CVE DB batch, 1.24.10 good release, MR 8042.
- **Integration role:** Multi-issue parser hardening with one release vehicle.
- **Risks & study notes:** Multi-CVE advisory demands careful per-CVE changelog mapping.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0028.md`
- **Purpose:** AVI subtitle parser integer overflow -> OOB read advisory.
- **Important symbols/config:** `SA-2024-0028`, `GHSL-2024-262`, `CVE-2024-47774`.
- **Dependencies:** CVE DB, 1.24.10 good release, MR 8043.
- **Integration role:** Subtitle/AVI edge parsing risk record.
- **Risks & study notes:** Arithmetic overflow in parser metadata size handling pattern recurs across years.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0029.md`
- **Purpose:** LRC subtitle parser NULL-deref advisory.
- **Important symbols/config:** `SA-2024-0029`, `GHSL-2024-263`, `CVE-2024-47835`.
- **Dependencies:** CVE DB, 1.24.10 base release, MR 8039.
- **Integration role:** Another subtitle parser robustness entry.
- **Risks & study notes:** Good input for subtitle parser unit-test matrix completeness.

## `sources/multimedia/gstreamer/security-advisories/sa-2024-0030.md`
- **Purpose:** Matroska demuxer use-after-free advisory.
- **Important symbols/config:** `SA-2024-0030`, `GHSL-2024-280`, `CVE-2024-47834`.
- **Dependencies:** CVE DB, 1.24.10 good release, MR 8057.
- **Integration role:** Extends Matroska sub-cluster with lifetime-management bug.
- **Risks & study notes:** Shares fixset with multiple NULL/OOB issues; regression scope broad.

## `sources/multimedia/gstreamer/security-advisories/sa-2025-0001.md`
- **Purpose:** H.265 slice-header stack overflow advisory.
- **Important symbols/config:** `SA-2025-0001`, `ZDI-CAN-26596`, `CVE-2025-3887`, affected bad `<1.26.1`.
- **Dependencies:** CVE DB, 1.26.1 links, MR 8884.
- **Integration role:** Codec parser security tracking for 1.26 line.
- **Risks & study notes:** Crash-only impact text though stack overflow class can be higher-risk.

## `sources/multimedia/gstreamer/security-advisories/sa-2025-0002.md`
- **Purpose:** SubRip parser NULL-deref advisory.
- **Important symbols/config:** `SA-2025-0002`, `CVE-2025-47807`, affected base `<1.26.2`.
- **Dependencies:** CVE DB, 1.26.2 release links, MR 9132 (“3-in-1”).
- **Integration role:** Part of bundled subtitle parser fix release.
- **Risks & study notes:** Shared patch with 0003/0006; validate all three fixes when backporting.

## `sources/multimedia/gstreamer/security-advisories/sa-2025-0003.md`
- **Purpose:** TMPlayer parser NULL-deref advisory.
- **Important symbols/config:** `SA-2025-0003`, `CVE-2025-47808`, affected base `<1.26.2`.
- **Dependencies:** Same MR 9132 and 1.26.2 release artifacts.
- **Integration role:** Companion subtitle parser issue in same patch bundle.
- **Risks & study notes:** Good evidence of parser-family shared failure modes.

## `sources/multimedia/gstreamer/security-advisories/sa-2025-0004.md`
- **Purpose:** MOV/MP4 demux OOB read advisory with special backport note.
- **Important symbols/config:** `SA-2025-0004`, `CVE-2025-47219`, affected good `<1.26.2`, ref `MR-8929`.
- **Dependencies:** CVE DB, 1.26.2 release links, MR 9137 minimal patch.
- **Integration role:** Documents divergence between minimal patch and upstream refactor path.
- **Risks & study notes:** Important for downstream maintainers: fix exists in release via different implementation.

## `sources/multimedia/gstreamer/security-advisories/sa-2025-0005.md`
- **Purpose:** MOV/MP4 demux OOB read advisory (second issue).
- **Important symbols/config:** `SA-2025-0005`, `CVE-2025-47183`, affected good `<1.26.2`.
- **Dependencies:** CVE DB, 1.26.2 links, MR 9131.
- **Integration role:** Same subsystem as 0004 but independent report.
- **Risks & study notes:** Separate patch path implies distinct root cause; avoid assuming duplicate.

## `sources/multimedia/gstreamer/security-advisories/sa-2025-0006.md`
- **Purpose:** SubRip parser stack overflow advisory.
- **Important symbols/config:** `SA-2025-0006`, `CVE-2025-47806`, affected base `<1.26.2`.
- **Dependencies:** CVE DB, 1.26.2 links, MR 9132 (shared).
- **Integration role:** Escalates subtitle parser risk from NULL deref to stack overwrite class.
- **Risks & study notes:** Same parser as 0002; prioritize deep parser refactoring review.

## `sources/multimedia/gstreamer/security-advisories/sa-2025-0007.md`
- **Purpose:** H.266 parser stack overflow advisory.
- **Important symbols/config:** `SA-2025-0007`, `CVE-2025-6663`, `ZDI-CAN-27381`, affected `>=1.26.0,<1.26.3`.
- **Dependencies:** CVE DB, 1.26.3 release links, MR 9294.
- **Integration role:** Tracks emerging VVC parser security maturity.
- **Risks & study notes:** Range-bounded advisory (not all historic versions) is important for triage accuracy.

## `sources/multimedia/gstreamer/security-advisories/sa-2025-0008.md`
- **Purpose:** MIDI parser multiple OOB reads advisory (dual-branch fix).
- **Important symbols/config:** `SA-2025-0008`, `CVE-2025-67328/67329`, affected `<1.24.13` and `>=1.26.0,<1.26.2`.
- **Dependencies:** CVE DB, 1.26.2 + 1.24.13 release links, direct commit patch.
- **Integration role:** Demonstrates staggered branch exposure/fix matrix.
- **Risks & study notes:** Date is late 2025; ensure timeline interpretation in reports.

## `sources/multimedia/gstreamer/security-advisories/sa-2025-0009.md`
- **Purpose:** MIDI parser multiple OOB reads advisory (newer branch window).
- **Important symbols/config:** `SA-2025-0009`, `CVE-2025-67326/67327`, affected bad `<1.26.10`.
- **Dependencies:** CVE DB, 1.26.10 release links, direct commit patch.
- **Integration role:** Follow-up hardening after earlier MIDI fixes.
- **Risks & study notes:** Same bug class as 0008 suggests incomplete earlier remediation.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0001.md`
- **Purpose:** WAV parser OOB read advisory.
- **Important symbols/config:** `SA-2026-0001`, `CVE-2026-1940`, affected bad `<1.28.1`.
- **Dependencies:** CVE DB, 1.28.1 release/tarball, MR 10903.
- **Integration role:** First 1.28-era security entry.
- **Risks & study notes:** Short date format (no time) vs prior precise timestamps.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0002.md`
- **Purpose:** MP4 demux OOB read (PlayReady-related) advisory.
- **Important symbols/config:** `SA-2026-0002`, no CVE assigned, affected good `<1.28.1`.
- **Dependencies:** 1.28.1 release links, MR 10880.
- **Integration role:** Non-CVE vulnerability tracking with DRM-path context.
- **Risks & study notes:** **Package mismatch:** solution says `gst-plugins-bad` but affected is `gst-plugins-good`.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0003.md`
- **Purpose:** JPEG Huffman-table heap overflow advisory.
- **Important symbols/config:** `SA-2026-0003`, `ZDI-CAN-28840`, `CVE-2026-3082`.
- **Dependencies:** CVE entry (mitre URL style), 1.28.1 links, MR 10885.
- **Integration role:** Includes mitigation/workaround details beyond usual minimal format.
- **Risks & study notes:** Typos (`parse-jpep`, “address/addresses” grammar) and redundant solution/mitigation text.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0004.md`
- **Purpose:** RIFF parser integer overflow advisory.
- **Important symbols/config:** `SA-2026-0004`, `CVE-2026-2921`, `ZDI-CAN-28854`, affected base `<1.28.1`.
- **Dependencies:** CVE DB, 1.28.1 base release, MR 10882.
- **Integration role:** Parser arithmetic safety in base plugin line.
- **Risks & study notes:** Impact includes both read/write heap effects; prioritize severity accordingly.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0005.md`
- **Purpose:** RealMedia demux OOB write advisory.
- **Important symbols/config:** `SA-2026-0005`, `CVE-2026-2922`, `ZDI-CAN-28845`, affected ugly `<1.28.1`.
- **Dependencies:** CVE DB, 1.28.1 ugly release, MR 10883.
- **Integration role:** Continues RealMedia vulnerability lineage from earlier years.
- **Risks & study notes:** Crash-focused impact though OOB write can be more severe.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0006.md`
- **Purpose:** ASF demux OOB write advisory.
- **Important symbols/config:** `SA-2026-0006`, `CVE-2026-2920`, `ZDI-CAN-28843`.
- **Dependencies:** CVE DB, 1.28.1 ugly release, MR 10881.
- **Integration role:** Same release-day cluster with multiple demux write issues.
- **Risks & study notes:** `IDs` line has stray trailing `)` typo.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0007.md`
- **Purpose:** DVB subtitle decoder OOB read/write advisory.
- **Important symbols/config:** Filename `sa-2026-0007`, but title/table use `2026-0006`; includes `CVE-2026-2923`, `ZDI-CAN-28838`.
- **Dependencies:** CVE DB, 1.28.1 bad release, MR 10884.
- **Integration role:** Subtitle decoder memory safety entry.
- **Risks & study notes:** **Major metadata inconsistency:** duplicated SA number `0006` likely indexing/confusion risk.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0008.md`
- **Purpose:** RTP QDM2 depayloader multi-vulnerability advisory.
- **Important symbols/config:** `SA-2026-0008`, `CVE-2026-3083/3085`, two ZDI IDs.
- **Dependencies:** CVE DB, 1.28.1 good release links, patch placeholder.
- **Integration role:** Network-facing RTP element risk entry.
- **Risks & study notes:** **Critical doc issues:** malformed affected-version string and patch URL is `commit/FIXME`.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0009.md`
- **Purpose:** H.266 APS parsing OOB write advisory.
- **Important symbols/config:** `SA-2026-0009`, `CVE-2026-3086`, `ZDI-CAN-28911`, affected bad `>=1.25.1,<1.28.1`.
- **Dependencies:** CVE DB, 1.28.1 bad release, MR 10888.
- **Integration role:** VVC parser hardening set item.
- **Risks & study notes:** Range starts mid-line version; verify package lineage in distro backports.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0010.md`
- **Purpose:** H.266 `pic_timing` SEI stack overflow advisory.
- **Important symbols/config:** `SA-2026-0010`, `CVE-2026-3081`, `ZDI-CAN-28839`.
- **Dependencies:** CVE DB, 1.28.1 release links, MR 10889.
- **Integration role:** Same H.266 parser cluster as 0009/0011/0017.
- **Risks & study notes:** Stack-manipulation wording indicates possible higher exploitability than crash-only bugs.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0011.md`
- **Purpose:** H.266 picture-partition parsing OOB write advisory.
- **Important symbols/config:** `SA-2026-0011`, `CVE-2026-3084`, `ZDI-CAN-28910`.
- **Dependencies:** CVE DB, 1.28.1 bad release, MR 10887.
- **Integration role:** Completes triad of CVE-tagged H.266 parser memory bugs.
- **Risks & study notes:** Details say “out-of-bound” singular typo; meaning still clear.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0012.md`
- **Purpose:** H.265 parser potential DoS via missing bounds check/memory exhaustion.
- **Important symbols/config:** `SA-2026-0012`, no CVE assigned.
- **Dependencies:** 1.28.1 bad release links, MR 10902.
- **Integration role:** Non-CVE DoS tracking in parser component.
- **Risks & study notes:** Impact focused on resource exhaustion vs direct corruption.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0013.md`
- **Purpose:** H.264 parser NULL deref during SPS/MVC cleanup.
- **Important symbols/config:** `SA-2026-0013`, no CVE assigned/pending, affected bad `<1.28.2`.
- **Dependencies:** 1.28.2 release links, MR 11240.
- **Integration role:** Cleanup-path robustness advisory.
- **Risks & study notes:** Good example of partial-parse failure handling vulnerabilities.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0014.md`
- **Purpose:** AV1 LEB128 integer overflow advisory across base+bad.
- **Important symbols/config:** `SA-2026-0014`, no CVE yet, affects both `gst-plugins-base` and `gst-plugins-bad`.
- **Dependencies:** 1.28.2 release links for both packages, MR 11245.
- **Integration role:** Cross-module parser logic consistency fix.
- **Risks & study notes:** Shared parser semantics across typefind and codec parser should be unit-tested jointly.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0015.md`
- **Purpose:** JPEG2000 decimator integer overflow/div-by-zero advisory.
- **Important symbols/config:** `SA-2026-0015`, `CVE-2026-XXXX pending`, affected bad `<1.28.2`.
- **Dependencies:** placeholder CVE URL, 1.28.2 links, MR 11236.
- **Integration role:** Tracks parser math validation in JPEG2000 pipeline.
- **Risks & study notes:** Pending-CVE placeholder must be updated to avoid stale public metadata.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0016.md`
- **Purpose:** MOV/MP4 (`qtdemux`) integer overflow + OOB access advisory.
- **Important symbols/config:** `SA-2026-0016`, `CVE-2026-5056`, `ZDI-CAN-29392`, atoms `cmpd/cpat/uncC`.
- **Dependencies:** CVE DB, 1.28.2 good release, MR 11242.
- **Integration role:** High-detail demux parser advisory useful for root-cause taxonomy.
- **Risks & study notes:** Explicit atom-level detail supports precise regression tests.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0017.md`
- **Purpose:** H.266 parser integer overflow leading to stack overflow.
- **Important symbols/config:** `SA-2026-0017`, no CVE assigned, affected bad `<1.28.2`.
- **Dependencies:** 1.28.2 bad release links, MR 11241.
- **Integration role:** Continues H.266 parser vulnerability series.
- **Risks & study notes:** No CVE yet; track by SA and MR IDs in internal systems.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0018.md`
- **Purpose:** MOV/MP4 audio channel layout parsing vulnerabilities (`chan`/`chnl`).
- **Important symbols/config:** `SA-2026-0018`, `CVE-2026-XXXX pending`, channel-count threshold (>63), invalid layout index, div-by-zero.
- **Dependencies:** placeholder CVE entry, 1.28.2 good release, MR 11243.
- **Integration role:** Documents multiple bug classes in one parser subfeature.
- **Risks & study notes:** Explicit conditions are strong cues for targeted fuzz seeds.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0019.md`
- **Purpose:** mDVDsub subtitle parser NULL-deref advisory.
- **Important symbols/config:** `SA-2026-0019`, no CVE assigned, affected base `<1.28.2`.
- **Dependencies:** 1.28.2 base release links, MR 11238.
- **Integration role:** Subtitle parser resilience issue entry.
- **Risks & study notes:** Root cause tied to missing closing-brace checks; simple parser-state validation gap.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0020.md`
- **Purpose:** FLV demuxer assertion-failure DoS advisory.
- **Important symbols/config:** `SA-2026-0020`, no CVE assigned, affected good `<1.28.2`.
- **Dependencies:** 1.28.2 good release, MR 11244.
- **Integration role:** Availability-focused parser hardening.
- **Risks & study notes:** Assertion-trigger class often build-config dependent; check distro assert policies.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0021.md`
- **Purpose:** WAV cue-handling integer overflow advisory.
- **Important symbols/config:** `SA-2026-0021`, `CVE-2026-XXXX pending`, expression `ncues * 24`.
- **Dependencies:** placeholder CVE URL, 1.28.2 good release, MR 11247.
- **Integration role:** Arithmetic validation in `wavparse` chunk handling.
- **Risks & study notes:** Highlights multiplication overflow + potential memory exhaustion path.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0022.md`
- **Purpose:** Matroska bz2 decompression heap overflow advisory.
- **Important symbols/config:** `SA-2026-0022`, `CVE-2026-XXXX pending`, missing-parentheses calc bug.
- **Dependencies:** placeholder CVE link, 1.28.2 good release, MR 11248.
- **Integration role:** Documents subtle expression-precedence memory allocation bug class.
- **Risks & study notes:** Potential RCE explicitly mentioned; prioritize backport/testing.

## `sources/multimedia/gstreamer/security-advisories/sa-2026-0023.md`
- **Purpose:** SRT/WebVTT parser algorithmic DoS advisory.
- **Important symbols/config:** `SA-2026-0023`, no CVE assigned, quadratic regex behavior noted.
- **Dependencies:** 1.28.2 base release, MR 11237.
- **Integration role:** Performance-security (complexity attack) entry, not memory corruption.
- **Risks & study notes:** Contains concrete perf indicator (“1kB line >30s”), useful for benchmark-based regression tests.



