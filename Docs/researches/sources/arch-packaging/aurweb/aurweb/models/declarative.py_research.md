# Research: sources/arch-packaging/aurweb/aurweb/models/declarative.py

- Purpose: Defines shared SQLAlchemy declarative base and object serialization helpers.
- Important symbols/config: `Base = declarative_base()`, global `Base.__table_args__ = {"autoload": False, "extend_existing": True}`, helper methods `to_dict`, `to_json`, and monkey-patched `Base.as_dict`/`Base.json`.
- Dependencies: `json`, `sqlalchemy.ext.declarative.declarative_base`, `aurweb.util.jsonify`.
- Integration role: Core foundation inherited by all models; standardizes serialization and table argument defaults.
- Risks: Global monkey-patching on Base affects every model; serialization includes raw columns only (no relationships), which may surprise consumers.
- Study notes: `to_json` normalizes non-JSON-native values through `util.jsonify`.
