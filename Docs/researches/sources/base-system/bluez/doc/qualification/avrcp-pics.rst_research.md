# Research: sources/base-system/bluez/doc/qualification/avrcp-pics.rst

## Purpose
This is the AVRCP ICS/PICS declaration that defines controller/target versions, supported command families, pass-through operation categories, browsing/search/cover-art options, volume control behavior, and external profile requirements.

## Important symbols/config
- Core symbol namespace: `TSPC_AVRCP_*`.
- Versions:
- Controller and Target both select `AVRCP 1.6` and `1.6.2` patch versions.
- `1.5` options unselected.
- Roles: both `Controller` and `Target` selected.
- Controller profile highlights:
- Category 2 pass-through enabled (volume control operations).
- `Register Notification`, `Absolute Volume`, `SetAbsoluteVolume`, `NotifyVolumeChange` selected.
- Most browsing/search/cover-art/OBEX and player-app-setting features unselected.
- Discoverable mode selected.
- Target profile highlights:
- Accept connection from CT and handle control release selected.
- Category 1 + category 2 pass-through reception selected; category 3/4 unselected.
- Metadata/notification essentials selected (`Get Capabilities`, `Get Element Attributes`, `Get Play Status`, notifications).
- Media player selection related features selected; broader browsing/search/cover-art unselected.
- Absolute volume triplet selected; general reject selected; discoverable mode selected.
- Operation-ID tables:
- CT category-2 explicitly selects volume up/down.
- TG category-1 explicitly selects play/stop; TG category-2 selects volume up/down.

## Dependencies
- Transport dependency on AVCTP semantics.
- Media/streaming context dependency on A2DP/AVDTP behavior.
- Conditional constraints (`C.x`) are extensive and cross-link multiple feature families.

## Integration role
- Defines remote-control interoperability surface for BlueZ qualification.
- Bridges low-level transport and user-facing controls (media control + absolute volume).
- Provides claim boundaries for what AVRCP PTS campaigns should execute.

## Risks
- High conditional complexity: many `C.x` gates mean small feature toggles can invalidate matrix consistency.
- Asymmetric richness: target side includes more selected metadata/control features than controller side, which can complicate bi-directional interop expectations.
- Cover-art/OBEX paths disabled, so enabling later requires coordinated profile and test expansion.

## Study notes
- Start analysis from role tables, then category operation tables, then conditional blocks; this reduces misread risk.
- Volume-control behavior is a key implemented subset and should remain synchronized across CT/TG declarations.
