# Research: sources/base-system/bluez/doc/btmon-a2dp.rst

- Purpose: Deep protocol walkthrough of A2DP/AVDTP/AVRCP flows as decoded by `btmon`.
- Important symbols/config: Covers SEP discovery, codec capability negotiation (SBC/AAC/vendor codecs), Set Configuration/Open/Start/Suspend/Close/Abort, delay reporting, AVRCP control/metadata/notifications.
- Dependencies: BR/EDR ACL + L2CAP PSM 25/23/27 behaviors and btmon decoder support for AVDTP/AVRCP structures.
- Integration role: Diagnostic playbook for interpreting classic audio stream setup and failure points from traces.
- Risks: Misreading signaling vs media channels can lead to false conclusions; vendor codec interpretation requires correct vendor IDs.
- Study notes: The included grep-based triage recipes are practical and should be retained in debug runbooks.
