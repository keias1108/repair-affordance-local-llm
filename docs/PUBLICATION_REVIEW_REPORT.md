# Publication review report for Zenodo v0.1 candidate

## Outcome

The experiment stream has been paused and frozen into a local Zenodo release
candidate at `release/zenodo_v0_1/`. No upload, repository publication, release,
commit, push, or DOI creation was performed.

## Created or materially updated public files

- `paper/RESEARCH_NOTE.md`
- `docs/PUBLIC_RESULT_SUMMARY.md`
- `docs/EXPERIMENT_LINEAGE.md`
- `docs/CLAIMS_AND_EVIDENCE.md`
- `docs/LIMITATIONS_AND_INVALID_RUNS.md`
- `docs/REPRODUCTION_GUIDE.md`
- `docs/ENVIRONMENT.md`
- `docs/LICENSE_RECOMMENDATION.md`
- `docs/ZENODO_METADATA_DRAFT.md`
- `docs/KEY_RESULTS_GENERATED.md`
- `docs/PUBLICATION_REVIEW_REPORT.md`
- `scripts/build_public_tables.py`
- `CITATION.cff`
- `.zenodo.json`
- `release/zenodo_v0_1/` package tree

The original experiment directories were not moved, renamed, or deleted.

## Validation completed

1. Frozen headline metrics regenerated from `summary.json` and matched expected
   values.
2. Before compacting the package, the selected full-code candidate passed:

   ```text
   96 passed in 2.22s
   ```

3. The earlier full-code candidate initially omitted two specimen-policy
   fixtures used by web
   tests, causing 94 passes and 2 failures. Those two policy files were added at
   their original relative paths; the final 96/96 result is the relevant one.
4. The final compact package intentionally omits the application and test suite;
   its standard-library result verifier passes and confirms all frozen headline
   values.
5. Automated scans found no matches for common secret-bearing credential
   patterns, email addresses, absolute local user paths, `.env`, private key,
   PEM, or credential files.
6. Draft Zenodo JSON parses successfully.
7. Relative table-regeneration paths work from inside the release root.
8. The saved v2 parent and the v2 source embedded in the successful v3 lineage
   are byte-identical.
9. Final file manifest and SHA-256 checksums are generated after this report is
   copied into the package.

## Expected package size

The compact document-and-evidence candidate is approximately 1.9 MB before its
final inventory and checksums. It contains public documents, central summary
JSON, direct natural-lineage evidence, representative invalid/post-hoc evidence,
and selected preregistrations. Complete run trees, application source, tests,
early logs, screenshots, and unrelated side branches are excluded.

The full source workspace contains approximately 30.6 million logical bytes
excluding `.venv` and the release directory, with `frontier_runs` using about
55 MiB of allocated space and `.venv` about 38 MiB. An optional full archive can
be uploaded separately after human review.

## Three strongest defensible claims

1. One natural unedited two-generation local-LLM artifact lineage accumulated a
   second concrete repair and improved from 41.0448 to 56.0853 on a common
   frozen suite; natural v3 success was 1/40.
2. Behaviorally equivalent parents with semantically aligned comments produced
   10/20 later acquisition passes versus 0/20 with neutral comments.
3. With comments matched at 88 characters and 15 words, aligned direction
   produced 7/10 passes while neutral and misleading directions produced 0/10;
   the aligned function-header cell passed 5/5.

## Five highest-risk exaggerations

1. Calling the package a completed autonomous self-improvement system.
2. Generalizing one 12B model and one synthetic task to general LLM evolution.
3. Reporting the post-hoc `next`-normalized 4/20 as the preregistered runtime
   replication result; the strict result was 0/20.
4. Claiming that comments generally improve repair, rather than reporting the
   frozen aligned-versus-neutral and aligned-versus-misleading conditions.
5. Treating scores from different suite digests as one direct leaderboard or
   claiming a universal 2,048-character memory optimum.

## Missing or unverifiable information

- Stable upstream URL or rebuild recipe for the exact local `gemma4:12b` model.
- The complete local manifest, generated Modelfile, template, parameters,
  license, and blob identifiers are now recorded, but upstream conversion
  provenance and official-name status remain unresolved.
- Exact GPU, driver, and VRAM snapshot for every experiment.
- Git commit identifiers; the project directory is not a Git repository.
- ORCID and any preferred legal author-name formatting.
- File-level third-party attribution review under the adopted Apache-2.0 license.
- Final GitHub repository/release URL.
- Zenodo DOI and actual publication date.
- Standalone result documents for some early plumbing/hardened runs; their raw
  manifests remain available, but no central claim depends on them alone.

## Human decisions required before publication

1. Confirm the file-level scope and attribution review for the adopted
   Apache-2.0 license.
2. Confirm author display as “Keias L” and affiliation as “Independent
   Researcher” or “Independent.”
3. Confirm the title and bounded central claim.
4. Decide whether to upload only the compact package or also an optional full
   raw archive.
5. Provide a stable model source/rebuild reference, if legally and technically
   possible.
6. Decide whether the SCAR logs and Residual Observatory side branch should be
   included in the optional archive.
7. Review the AI-assistance disclosure for Codex and the separate web GPT.
8. Create or choose the public GitHub repository and release URL.
9. Set the actual publication date at upload and backfill the Zenodo DOI.

## Zenodo upload checklist

- [ ] Read `paper/RESEARCH_NOTE.md` end to end.
- [ ] Verify every claim against `docs/CLAIMS_AND_EVIDENCE.md`.
- [ ] Confirm invalid and post-hoc labels remain visible.
- [ ] Review the included Apache-2.0 `LICENSE` and third-party attribution scope.
- [ ] Confirm author name, affiliation, and optional ORCID.
- [ ] Add stable model provenance or explicitly retain the limitation.
- [ ] Run `python scripts/build_public_tables.py --check` from package root.
- [ ] Run the full source-workspace test suite if the optional code archive changes.
- [ ] Run `sha256sum -c SHA256SUMS`.
- [ ] Re-run credential, email, absolute-path, and private-key scans.
- [ ] Review successful and representative failed raw model outputs manually.
- [ ] Decide compact-only versus compact-plus-full-archive upload.
- [ ] Create GitHub public repository and `v0.1` release only after review.
- [ ] Add the GitHub release as a related identifier in Zenodo metadata.
- [ ] Set the real upload date.
- [ ] Deposit on Zenodo and obtain DOI.
- [ ] Add DOI to `CITATION.cff`, README, and repository metadata.
- [ ] Recompute checksums if any file changes after review.
