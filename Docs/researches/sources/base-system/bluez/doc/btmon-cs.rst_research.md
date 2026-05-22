# Research: sources/base-system/bluez/doc/btmon-cs.rst

- Purpose: Extensive channel sounding (CS) and RAS/RAP protocol flow guide for btmon, from HCI capability/config/procedure to GATT data transfer.
- Important symbols/config: HCI CS command/event lifecycle (`Read*Capabilities`, `Security Enable`, `Create/Remove Config`, `Set Procedure Params`, `Procedure Enable`, result/continue events), step modes 0-3 semantics, abort/status nibble decoding, RAS characteristic/opcode/segmentation formats, combined HCI+GATT state machines.
- Dependencies: LE CS-capable controllers, encrypted links, feature bits, and GATT RAS service (`0x185B`) support.
- Integration role: Primary advanced diagnostics reference for distance-measurement telemetry and failure analysis.
- Risks: Very high complexity; misinterpreting segment headers/status bits can corrupt dataset reconstruction and distance conclusions.
- Study notes: Use this as a staged workflow: capabilities/security -> config -> procedure -> subevent decode -> RAS retrieval/ACK/loss recovery.
