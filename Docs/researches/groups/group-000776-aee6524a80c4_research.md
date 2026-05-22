# Group Research Trace: group-000776-aee6524a80c4

## Scope summary
This group covers seven BlueZ Bluetooth qualification sources under `sources/base-system/bluez/doc/qualification`, focused on A2DP/AVCTP/AVDTP/AVRCP ICS (capability declarations) and PTS (test evidence) artifacts.

## Group findings
- The set is qualification-centric, not implementation code: it encodes profile claims (`TSPC_*`) and verification evidence (PTS tables, setup notes, helper commands).
- Role coverage is broad (source/sink, initiator/acceptor, controller/target), but enabled feature subsets are intentionally narrow in several areas (e.g., optional codecs, browsing, cover art).
- Test artifacts include operational dependencies (`wireplumber`, `avtest`, `avdtptest`, cache cleanup, media-player manual actions) that are critical for reproducibility.
- Several files select withdrawn/legacy-labeled profile branches conditionally; maintenance requires careful version/condition coherence.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/doc/qualification/a2dp-pics.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/a2dp-pts.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/avctp-pics.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/avctp-pts.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/avdtp-pics.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/avdtp-pts.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/avrcp-pics.rst_research.md`
