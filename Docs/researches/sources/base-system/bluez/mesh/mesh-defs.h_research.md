# Research: sources/base-system/bluez/mesh/mesh-defs.h

## Purpose
Central constants/macros for mesh addressing, feature modes, key phases, status codes, packet limits, and index bounds.

## Important symbols/config
- Address classes and predicates: `IS_UNICAST`, `IS_GROUP`, `IS_VIRTUAL`, etc.
- Key refresh constants/phases and max key indices.
- Protocol bounds: `MAX_MSG_LEN`, TTL mask/default, sequence masks.
- Mesh status code numeric definitions used in model responses.

## Dependencies
- Included by most mesh modules.

## Integration role
Single shared semantic base that keeps protocol parsing and validation consistent.

## Risks
- Changes ripple broadly; subtle macro changes can break routing/validation behavior.

## Study notes
Use this header as primary reference when auditing packet/address validity checks.
