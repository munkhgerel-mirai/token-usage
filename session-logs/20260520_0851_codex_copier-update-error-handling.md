# Session Log: Copier Update Error Handling

**Duration:** 2026-05-20, short implementation session  
**Skills Used:** None

## Summary

- Added Copier update preflight validation for missing `.copier-answers.yml` and missing `_src_path`.
- Added friendlier wrapper diagnostics for missing Copier executables and Copier `Template not found` failures.
- Updated the root README with Template-Adopted Project update prerequisites and troubleshooting guidance.
- Added regression tests for the new preflight and Copier invocation behavior.

## Decisions

- Kept `update` scoped to Copier-managed Template-Adopted Projects.
- Kept Newly Adopting Project adoption on the existing `copier copy --vcs-ref v0.2.0 ... .` flow.
- Preserved the existing README edit that removed `git log --oneline -10` from the Newly Adopting Project preflight block.

## Verification

- `python -m pytest tests/test_template_sync_policy.py` passed.
- `python -m compileall tools tests` passed.
- `python tools\ai_dlc_template_sync.py update --vcs-ref v0.2.0` now prints a clear preflight error from the template source repo.
- `python tools\ai_dlc_template_sync.py update --skip-copier` still runs policy checks without requiring Copier metadata.

## Next Steps

- Use the wrapper from a Copier-managed project root for Template-Adopted Project upgrades.
- Use `copier copy --vcs-ref v0.2.0 https://github.com/miraitechnologies/ai_dlc_template.git .` for Newly Adopting Project brownfield adoption.
