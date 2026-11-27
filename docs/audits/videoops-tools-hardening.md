# VideoOps production tools hardening

## Scope and baseline

Repository `kujolang/kujo-agents`, branch `main`. The clean starting checkout was `d576663aa46718c443f1bbc0f03aa2f23f3dbd3e`. Upstream advanced to `f5df6a079dacfa4ca05837064dea23e1d0296324` during the pass. The changes incorporate its media input bounds, atomic JSON writer, read-only review polling, and audio provenance checks. The ending implementation is `47be1da20e85fd157dee2ddc393f05362aeaf701`.

The audit covered the canonical Python media, audio QA, and exact-candidate review tools and their agent-facing entry points. The tools use Python and jsonschema for contracts, SQLite and POSIX locks for workspace state, FFmpeg/ffprobe for measurement, and a scoped transport for ElevenLabs. Agent templates, the standalone legacy runtime, and sibling orchestration code were outside the implementation scope. The initial offline suite passed 76 tests. The updated upstream checkout passed 79 tests in isolation. Existing repository validators passed at the initial checkout and after the rebase.

## Findings

| ID | Priority | Area | Finding and evidence | Action | Status |
| --- | --- | --- | --- | --- | --- |
| VO-01 | P0 | Request replay | Media execution read preflight inputs before checking the request ID. An archived input or manifest prevented retrieval. Unsupported operations also skipped the retry lineage check. | Check the saved request first under the request lock and validate lineage before persisting any new attempt. Tests cover archived inputs, changed request content, and unsupported lineage. | Fixed |
| VO-02 | P0 | Receipt integrity | Reconciliation updated only the result receipt. A later failed request could replace the manifest pointer to an already resolved asset. | Publish the reconciled handoff with the new receipt hash and preserve newer or already resolved manifest entries. Tests assert handoff hash and resolved asset consistency. | Fixed |
| VO-03 | P0 | Review evidence | A mutable ledger could serve as its own evidence. Submitting the same bytes at a new path returned status for the old path and skipped validation of a supplied render-attempt ID. | Exclude mutable review runtime files from evidence, update the active path, and bind any supplied successful render attempt. Tests cover both receipt rejection and same-byte relocation with counters and approval intact. | Fixed |
| VO-04 | P0 | QA integrity | A report path could replace existing workspace inputs. Non-finite tolerances could make the frame-rate or duration comparison silently pass. | Accept fresh report paths and existing QA reports only. Check tolerances and expected measurements before scoring. CLI tests use a real one-second render and check that inputs survive. | Fixed |
| VO-05 | P1 | Audio QA runtime | Preservation checked every declared edit range against every channel sample. Cue comparisons could decode the same input twice. | Sort rounded boundaries and compare only the complement. Reuse decoded audio and its verified hash for identical cue paths. Tests include overlapping, disordered, and zero-frame edits. | Fixed |
| VO-06 | P1 | Interrupted publication | An injected handoff write error left a `SUCCESS` receipt on disk, an `UNKNOWN_OUTCOME` SQLite row, and no handoff. One mocked provider call occurred even after replay. | Commit the result with a publication record and replay local writes for the same request or disposition. | Fixed in follow-up |

## Performance

On macOS x86-64 with Python 3.10.5, five runs of a 15-second, 48 kHz stereo preservation comparison with 50 edit ranges took a median of 14.929 seconds before and 1.123 seconds after. Ranges were 14.564–15.320 seconds and 1.019–1.382 seconds. Both compared 1,344,000 channel samples and passed. The fixture used identical float64 PCM at amplitude 0.25 and 20 ms edit windows spaced every 300 ms. It timed `compare_preservation` directly, excluding decode and setup. Peak memory, model tokens, and production render throughput were unmeasured.

Review polling reads the same ledger with a shared lock and avoids duplicate hashing within a status evaluation. Tool responses preserve the evidence fields and paths downstream roles consume.

## Security and compatibility

Reviewed local consent, budgets, lock boundaries, exact-hash checks, process arguments, artifact paths, provider output normalization, and the boundary between deterministic evidence and human review. The inputs and outputs use the existing schema versions, commands, flags, environment variables, and package version. Existing valid ledgers remain readable. A supplied same-byte candidate path can now replace an obsolete path, while newly recorded evidence must be separate from the review runtime. QA outputs must be new paths or existing reports. Invalid inputs now fail before reporting a passing profile.

Provider calls used the offline fake transport. No paid or authenticated execution was exercised. No sibling repository change is required. The original no-redispatch guarantee held in the injected failure. The follow-up below closes VO-06 in the repository. Its original SignalBox evidence is indexed under `sig_4ac13d39-e330-4473-84fb-d0033c547f27`.

## Checklist coverage

| Hardening phases | Evidence and scope |
| --- | --- |
| 0–2 | Inspected the agent command catalog, CLI, tool source, schemas, migration docs, test fixtures and CI. Compared the starting suite with the updated implementation and consolidated duplicate media preflight paths. |
| 3–6 | Benchmarked sample comparisons. Reviewed decoded PCM bounds, temporary files, redundant decodes, provider replay, selective role registration, review handoffs and returned evidence volume. Role prompts and machine output formats remain outside the changes. |
| 7–10 | Exercised failure and replay, manifest consistency, source identity, exact-candidate lineage, workspace paths and authorization. Reviewed atomic file replacement, SQLite reservation locking and review state. VO-06 records the remaining publication gap. |
| 11–13 | Reviewed Python requirements, installed wheel schema contents, provider-offline tests and the existing CI gate. Added deterministic regressions through that gate. |
| 14–16 | Cross-checked provider and QA docs, workspace handoffs and failure states. The documented optional profile matrix and role compatibility interfaces remain supported. |
| 17–18 | Implemented fixes and reran the offline tool suite, role validation and packaging smoke. |

## Verification

- `bash videoops/tools/tests/run.sh` passed all 91 tests and checked schema generation, packaging parity, and CLI help.
- `bash .github/scripts/check-kujo-tool-artifacts.sh`, `python3 scripts/validate_webops.py`, `python3 scripts/validate_publishing_house.py`, `python3 scripts/validate_agent_packages.py`, `kujo run scripts/validate_videoops.kujo`, and `kujo run scripts/sync_videoops_media_contracts.kujo -- --check` passed.
- `python3 -m pip wheel --no-cache-dir --no-deps --wheel-dir <scratch> <archived-tools>` and `python3 -m pip install --no-cache-dir --no-deps --target <scratch>/site-packages <wheel>` passed. An isolated Python interpreter verified package version 0.3.0, all four bundled contracts and CLI help outside the repository.
- `test "$(cat VERSION)" = 1.5.0` and `git diff --check` passed.

## VO-06 follow-up

Implementation commit `31ff816c1a4b5118fb3c5d9d634a21f37cfec82b` records the settled outcome and its pending
publication in the same SQLite transaction. Repeating the same request or
disposition verifies successful artifacts and completes local publication
without a provider call. Status reports `ARTIFACT_PUBLICATION_PENDING` while
publication is incomplete. A delayed recovery preserves newer manifest
selections. An interruption before SQLite settles the outcome still requires
operator reconciliation.

`bash videoops/tools/tests/run.sh` passed 95 tests. The new regressions inject
write failures at the receipt, handoff, and manifest boundaries. They verify
recovery through a new service instance, exact receipt hashes, provider call
counts, and replay of cancelled dispositions without duplicate audit entries.
The repository validators and runtime-contract parity check also passed.
