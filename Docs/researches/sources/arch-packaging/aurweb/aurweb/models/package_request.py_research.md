# Research: sources/arch-packaging/aurweb/aurweb/models/package_request.py

- Purpose: Models package moderation workflow requests (deletion/orphan/merge) and their lifecycle.
- Important symbols/config: Status labels and IDs (`PENDING_ID`, `ACCEPTED_ID`, etc.); `PackageRequest` relationships (`RequestType`, `User`, `PackageBase`, `Closer`); `STATUS_DISPLAY`; constructor validates required keys/comments/closure comments; helpers `status_display`, `ml_message_id_hash`, `ml_message_url` using `config[options.ml_thread_url]`.
- Dependencies: `base64`, `hashlib`, `IntegrityError`, SQLAlchemy relationship APIs, `aurweb.config`, `aurweb.schema`, `Base`, `PackageBase`, `RequestType`, `User`.
- Integration role: Central object for request queue processing, closure actions, and mailing list linkage.
- Risks: URL generation depends on configuration format string correctness; SHA1-based hash is deterministic and assumes stable message-ID convention.
- Study notes: Embeds archive integration logic directly in the model for convenience.
