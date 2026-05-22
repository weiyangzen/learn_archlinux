# Group Research Trace: group-000201-a7ed5071d19c

## Scope Summary
- Worker slot: 38
- Manifest files processed: 30 (all text Python test modules)
- Focus: aurweb test coverage across git update parsing, localization, HTML/pages, package models, package-maintainer routes, package routes/utilities, notifications, and script entrypoints.

## Group Findings
- The group is test-heavy and acts as regression protection for both ORM constraints and route/script behavior.
- Highest-change-risk modules by breadth are `test_packages_routes.py`, `test_package_maintainer_routes.py`, and `test_notify.py` because they couple to templates, permissions, and workflow text.
- Model-level tests are intentionally small and mostly enforce nullability/relationship guarantees.

## Per-File Research Docs
- Docs/researches/sources/arch-packaging/aurweb/test/test_git_update.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_git_update_legacy.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_group.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_homepage.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_html.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_initdb.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_l10n.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_license.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_logging.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_metrics.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_mkpkglists.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_notify.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_official_provider.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_base.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_blacklist.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_comaintainer.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_comment.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_dependency.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_group.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_keyword.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_license.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_maintainer_routes.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_notification.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_relation.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_request.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_source.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_package_vote.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_packages_routes.py_research.md
- Docs/researches/sources/arch-packaging/aurweb/test/test_packages_util.py_research.md
