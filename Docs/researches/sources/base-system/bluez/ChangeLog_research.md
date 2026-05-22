# Research: sources/base-system/bluez/ChangeLog

## Purpose
Chronological release history and feature/fix ledger from early `2.0-pre*` to `5.86`.

## Important symbols/config
- Structured by `ver X.Y:` blocks with concise bullet summaries.
- Captures major transitions:
- `4.0` marked as “Initial public release.”
- `5.0` introduces D-Bus ObjectManager/Properties redesign and integrated tools/OBEX changes.
- Recent `5.7x-5.86` focuses heavily on LE Audio (BAP/BASS/MCP/VCP/TMAP/GMAP/ASHA), HFP, privacy, and qualification fixes.

## Dependencies
- Historical artifact consumed by humans/release engineering, not build scripts.

## Integration role
Provides regression context, feature provenance, and long-term subsystem evolution for maintainers.

## Risks
- Manual changelog can become inconsistent with git tags/commit granularity.
- High-level summaries may omit edge-case behavior changes.

## Study notes
- Version span indicates deep continuity: modern LE Audio and mesh-era work layered over long legacy stack.
- Useful companion to `README`/`TODO` for roadmap and technical debt interpretation.
