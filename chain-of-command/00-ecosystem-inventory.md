# KUJO Ecosystem Inventory

This inventory summarizes the inspected KUJO ecosystem for the agent chain. It is concise by design; use the referenced repo docs before making tool-behavior claims.

## Existing Agents

The public agent roster lives entirely under `chain-of-command/`. Each role uses
a package directory containing `AGENT.md` and `SKILL.md`; supporting maps and
templates remain in the same chain package.

## Existing Skills

The local `kujo-skills/skills/` folder currently contains 139 focused skills
covering Agents SDK, AI SDK, CaseFile, ChangeBucket, Concord, Dispatch, Eval,
Fence, Howl, Kennel, Lens, MCP, Muzzle, PackWrite, PatchBrief, RAG, RunLedger,
Scent, Scout, ShipCheck, Spec, SSG, Watchdog, Redact, Capsule benchmark work,
the Kujo Way development baseline, WebOps, Publishing House, VideoOps, release
gates, readiness auditing, maintainer review, security hardening, tool building,
runtime parity, CLI contracts, docs drift, and related KUJO repo work. Treat the
skills repository as support/distribution guidance; it does not enforce runtime
behavior by itself.

## Existing Workflows

- `kujo-workflows/`: runnable workflow kits such as agency runner, verified fix loop, AI SDK + Muzzle benchmark, CaseFile evidence packet, Dispatch approval router, MCP agent gateway review, RAG enterprise knowledge gate, Howl content factory, doc generation contract runner, loop engineering, Tribunal decision gate, Relay lifecycle handoff, and Workcell execution gate.
- Individual tool repos include repo-specific workflow scripts, release gates, contract tests, examples, and AGENTS guidance.

## Existing Tools

Confirmed tool repos include Kujo runtime, Kujo Doctor, Agents SDK, AI SDK, Spec, Eval, Scout, Dispatch, MCP, RAG, Watchdog, Scent, Redact, Fence, PatchBrief, ShipCheck, Concord, RunLedger, Muzzle, Howl, ChangeBucket, PackWrite, CaseFile, Lens, Kennel, Kennel Registry, CMS, CRUD API, SSG, AI Chat, Intake, Cinch, Site Kit, Relay, Workcell, Tribunal, Source, StegoCipher Kujo, CMS Experience, Capsule benchmark tooling, Benchmark System prompt kits, Kujo Hyperframes, Presentations, TotalRecall, Ward, Leash, Kujo Docs, `docs.kujolang.ai`, SiteProbe, SearchBridge, ContentGraph, StoryDesk, Dossier, GalleyPack, BluePencil, AssetWorks, VersionSeal, PressWire, ReaderSignal, Commerce, TruthLens, Kujo Pi, Kujolang MCP, Kujo OpenAI local plugin, Workcell Studio, Hermes Kujo Discord Agents, Agent City, the `agents.kujolang.ai` static agent library, and other benchmark/showcase repos.

Confirmed Kujo AI provider package repos include Anthropic, OpenAI, Gemini, OpenRouter, xAI, Groq, Together, Fireworks, Mistral, Cerebras, DeepInfra, DeepSeek, Cloudflare AI, Hugging Face, Replicate, Cohere, Bedrock, Azure AI, Vertex AI, NVIDIA NIM, Perplexity, Z.ai, fal.ai, Baseten, and Ollama. Treat them as provider adapter surfaces owned by Integration Engineer, Backend Developer, Security Reviewer, QA Lead, and Release Verifier when explicitly assigned. Offline release gates and package fixtures are directly usable; live provider calls require explicit credentials, model choice, quota/cost boundary, data-retention review, and current provider-doc checks.

## Recently Verified Agent-Facing Capabilities

These repositories changed during the 2026-07-18 audit window and expose usable but bounded agent-facing capabilities:

- `relay`: Kujo-native bounded agent mission composition, pause/resume/cancel, lifecycle handoff receipts, provider/tool bridges, run evidence export, and repair replay. Treat as a local alpha orchestration layer for Integration Engineer, General Commander, Chief of Staff, Triage Agent, Receipt Collector, and Release Verifier. Do not treat it as remote exactly-once delivery, enterprise tenancy, or universal provider proof.
- `workcell`: local Docker/Podman-backed disposable execution workspaces with declared commands, exported artifacts, receipts, verification, and cleanup. Treat as a bounded execution gate for Tooling Developer, Routine Worker, Test Runner, QA Lead, Security Reviewer, Release Verifier, and Risk Officer when host Docker/Podman trust is acceptable. Do not treat it as a hardened microVM or hosted sandbox.
- `tribunal`: local-first adversarial decision review engine with hearing, fatal-flaw, ruling, and decision-packet artifacts. Treat as advisory governance evidence for Risk Officer, Product Strategist, Systems Architect, General Commander, and Release Verifier. Human authority remains required for consequential business, release, security, legal, or production decisions.
- `site-kit`: private internal design-system and component bundle with token, component, CSS, snapshot, lint, and validation commands. Treat as a frontend/documentation capability for Frontend Developer, Visual QA Agent, Documentation Writer, Product Strategist, and Release Verifier. Browser/accessibility proof remains separate for consuming layouts.
- `stego-cipher-kujo`: educational steganography/obfuscation CLI with Kujo smoke tests. Treat as a narrow demo or security-review subject only. Do not route secrets or cryptographic security requirements to it.
- `cms-experience`: Studio/public-site application layer for the sibling CMS backend with explicit auth and production-readiness gaps. Treat as a frontend/backend/integration showcase tied to `cms`; do not claim CMS human auth, preview-token, or public production readiness.

The 2026-07-25 audit window added or refreshed these agent-facing relationships:

- `benchmarks-capsule-v3`: Kujo-native Capsule CLI that writes deterministic, offline project handoff packages (`capsule.json`, `capsule.md`, `manifest.json`) with command detection, checksums, shallow secret exclusions, and validation. Treat as a directly verified context-packaging and benchmark-evidence capability for Context Packager, Research Analyst, QA Lead, and Receipt Collector. Do not treat its filename/keyword redaction as a complete secret scanner.
- `benchmarks-system`: provider-neutral benchmark execution and review prompt kits that currently drive saved AI Chat pane profiles and produce quality, token/cost, time, dream-team, and PDF review outputs. Treat as a documentation/prompt-kit reference for QA Lead, Product Strategist, General Commander, and Documentation Writer, not as a supported standalone CLI until repository-backed executable contracts exist.
- `kujo-hyperframes`: static public campaign and video composition repository backed by a source-grounded handoff dossier and claim map. Treat as a frontend/documentation/product surface for Frontend Developer, Visual QA Agent, Documentation Writer, and Product Strategist when assigned. Do not let campaign copy bypass source-grounded claim constraints.
- `watchdog`: recent changes strengthened dashboard, backup/archive views, long-running trace display, session token visibility, and telemetry preservation. Existing Integration Engineer and Receipt Collector ownership remains current; use Watchdog evidence for visible local proxy telemetry only.
- `ai-chat`: recent changes hardened streaming durability, tool continuation timeout handling, local runtime tool errors, public tunnel probe endpoints, usage accounting, sidebar/archive UI state, and token-budget behavior. Existing Integration Engineer, Backend Developer, Frontend Developer, Visual QA Agent, and QA Lead routing remains current.
- `eval`, `fence`, `patchbrief`, `shipcheck`, and `changebucket`: recent CLI parsing and policy-gate fixes strengthen existing verification relationships but do not change agent ownership.

The 2026-08-01 audit window added or refreshed these agent-facing relationships:

- `redact`: deterministic local scan/sanitize/verify/pack pipeline for text and Markdown with `.redact/runs/<timestamp>/` audit artifacts. Treat as directly verified for Security Reviewer, Context Packager, and Receipt Collector when sensitive context must be anonymized before sharing or retention. Do not treat it as complete PII removal, compliance approval, full YAML support, stdin support on current Kujo VM builds, or permission to store originals.
- `ssg`: deterministic Kujo static-site generator with generated-output validation, release gates, DocGen bridge, and reusable docs starter. Treat as directly verified for Documentation Writer, Frontend Developer, Visual QA Agent, and Release Verifier when static docs/sites are in scope. Do not treat it as hosted publishing or a production-certified docs platform.
- `agents-sdk`: MCP 2026 adapter helpers now cover stateless JSON-RPC helpers, per-request `_meta`, Streamable HTTP routing headers, tool-list cache metadata, input-required normalization, unsupported-version errors, and schema/display metadata mapping. Existing Systems Architect and Integration Engineer ownership remains current.
- `ai-chat`: recent changes improved sidebar action/title behavior, provider-independent offline smoke, clean port-conflict handling, stream continuity after browser disconnects, and streamed provider error handling. Existing app/integration/frontend/QA ownership remains current; do not infer broader provider quality or production readiness.
- `kujo-workflows`: weekly workflow audit refreshed the catalog and confirmed Workcell temp-root repair plus contract-gated Tribunal, Relay, and Workcell integrations. Existing General Commander, Chief of Staff, Integration Engineer, QA, Release, Risk, and worker boundaries remain current.
- `kujo-skills`: weekly skill audit refreshed Agents SDK, AI Chat, SiteKit, and SSG skills. Prefer canonical `kujo-site-kit-workflows`; keep `kujo-sitekit-workflows` only as a compatibility alias.
- `kujo-hyperframes`: `kujo-ai-transmission/` added a new source-grounded video composition and rendered media outputs. Existing Frontend Developer, Visual QA Agent, Documentation Writer, and Product Strategist ownership remains current.
- `diff-viewer-demo`, `diff-viewer-demo-fresh`, and `diff-viewer-verified`: small diff-review fixture repositories. Treat as unsupported for active agent capability routing outside testing review UI behavior.
- `intake`: local-first inbound work normalization, policy-gated actions, dashboard, adapter, and audit-log app. Defer chain integration until a dedicated Kujo skill/workflow contract or explicit task assignment exists.
- `cinch`: macOS-first local AI development harness with workspaces, files, git, commands, MCP, proof artifacts, and Trail export. Defer broad chain integration until a dedicated Kujo skill/workflow contract exists.

The 2026-08-08 audit window added or refreshed these agent-facing relationships:

- `kujo`: v1.0.0 launch evidence, release artifact handling, DocGen concurrency, stable contract version guards, and launch inventory rationale were refreshed. Existing Tooling Developer, Core Developer, Release Verifier, Security Reviewer, and Documentation Writer ownership remains current; use `kujo-testing-release-gates`, `kujo-cli-contracts`, `kujo-docgen-agent-readable`, and related core skills for repository work.
- `kujo-docs`: official `docs.kujolang.ai` static documentation site built through sibling `ssg`, vendored SiteKit assets, production deployment docs, favicon assets, mobile navigation, content IA, and validation guidance. Treat as directly verified for Documentation Writer, Frontend Developer, Visual QA Agent, Product Strategist, and Release Verifier when public documentation site work is explicitly in scope. Do not treat it as a generic docs generator or as proof that every documented sibling repo is production-ready.
- `howl`: branded social-card rendering and the refreshed `kujo-howl-workflows` skill make Howl directly useful for deterministic launch/docs/social showcase artifacts. Existing Documentation Writer ownership remains current; Product Strategist may frame source-backed campaign use, and Visual QA/Frontend can inspect rendered HTML/SVG when assigned. Howl remains offline and must not invent claims, post content, or call LLM/network services.
- `kennel`: v1.0.0 release prep, CLI compatibility shims, module-name collision repair, and refreshed `kujo-kennel-workflows` guidance preserve Kennel as the directly verified dependency/package capability for Dependency Scanner and Tooling Developer. Root compatibility shims must stay aligned with `src/` until downstream root-module imports are retired.
- `ssg`: v1.0.0 release prep, nested-output directory repair, and Kujo documentation IA support strengthen existing Documentation Writer, Frontend Developer, Visual QA Agent, and Release Verifier ownership.
- `agents-sdk`, `eval`, `lens`, `mcp`, `muzzle`, `packwrite`, `patchbrief`, `rag`, `runledger`, `scent`, `scout`, `shipcheck`, and `watchdog`: v1.0.0 release prep refreshed repository maturity without changing existing role ownership. Watchdog also refreshed pricing catalogs for the August audit; treat pricing knowledge as retrieval-date sensitive.
- `kujo-skills`: refreshed Kujo v1 release skill guidance plus Howl and Kennel workflow routing. Existing skill-reference relationships remain current.
- `kujo-workflows`: weekly workflow audit refreshed catalog validation and preserves contract-gated workflow relationships. Existing Dispatch, Workcell, Relay, Tribunal, Howl, RAG, CaseFile, MCP, and DocsGen workflow boundaries remain current.
- `totalrecall`: local-first ingestion and recall pipeline for Fathom, chat exports, Slack threads, and GitHub activity into Strata, markdown, HTML, or local indexes with dry-run/plan/report JSON, state, retry, and deduplication surfaces. Defer chain integration until a dedicated skill/workflow contract exists and live-provider credential boundaries are reviewed; existing Research Analyst, Context Packager, SITREP Agent, and Receipt Collector can inspect its artifacts when explicitly assigned.
- `ward`: local Dependabot security command center with read-only default collection/planning/report/dashboard and explicit `--apply` for fix preparation. Defer active chain routing until a dedicated skill/workflow exists and GitHub token/process-list exposure boundaries are accepted; existing Dependency Scanner, Security Reviewer, Issue Hygiene Worker, Risk Officer, and Release Verifier can review Ward outputs when explicitly assigned.
- `leash`: local-first mobile control plane for supervising AI coding agents through policy, adapters, JWT auth, audit trail, and Android/mobile approval flows. Defer active chain integration until a dedicated skill/workflow and device/runtime validation exist; existing Integration Engineer, Security Reviewer, Risk Officer, Dispatch-oriented agents, and Receipt Collector can review Leash artifacts when explicitly assigned.
- `diff-viewer-inline-review-fresh`: small inline-review fixture repository with finite-score validation. Treat as unsupported for active Kujo agent capability routing outside review UI fixture testing.

The 2026-08-15 audit window added or refreshed these agent-facing relationships:

- `storydesk`, `dossier`, `galleypack`, `bluepencil`, `assetworks`, `versionseal`, `presswire`, and `readersignal`: these eight local-first Publishing House tools now back the standalone Publishing House roster and eleven lifecycle workflow kits. Treat their role bindings as directly verified through `publishing-house/00-tool-workflow-map.md`, `publishing-house/publishing-house-catalog.json`, and sibling README contracts. They do not grant publication approval, rights/consent decisions, hosted identity, distributed coordination, or live adapter access by implication.
- `agents.kujolang.ai`: static public library for Chain of Command, WebOps, and Publishing House agent contracts. Treat as a documentation/frontend/release surface owned by Documentation Writer, Frontend Developer, Visual QA Agent, Release Verifier, and Product Strategist when assigned. Canonical content remains `kujo-agents`; do not hand-maintain divergent generated pages.
- `siteprobe`, `searchbridge`, and `contentgraph`: WebOps toolchain contracts remain current. SiteProbe owns read-only crawl artifacts, SearchBridge owns capability-scoped provider evidence with fail-closed submission authorization, and ContentGraph owns deterministic content relationships. Existing WebOps agents may use them through the WebOps maps; Chain of Command roles should treat them as task-specific website-intelligence tools rather than generic Scout, Lens, RAG, or SEO judgment replacements.
- `commerce`: provider-agnostic static-site commerce layer for Kujo SSG with versioned catalog, cart, and event contracts. Treat as a deferred task-specific capability for Frontend Developer, Backend Developer, Integration Engineer, Security Reviewer, QA Lead, and Release Verifier when a site explicitly needs commerce. Do not fold it into SSG, infer payment/order storage, or grant live checkout/provider authority without an explicit contract and credentials boundary.
- `truthlens`: privacy-first MV3 Chrome extension for local AI-image confidence labeling with deterministic Node/Chrome validation and an explicit probabilistic limitation statement. Treat as a product/security/browser QA target when assigned, not as a general WebOps, editorial fact-checking, or evidence-verification tool.
- `kujo`, `agents-sdk`, `ai-sdk`, `eval`, `fence`, `mcp`, `patchbrief`, `rag`, `runledger`, `scout`, `scent`, `shipcheck`, `ssg`, `watchdog`, `dispatch`, `kennel`, `lens`, `muzzle`, `site-kit`, `tribunal`, `workcell`, and `relay`: recent hardening commits refresh existing ownership and verification relevance without broadening authority or changing role boundaries.

The 2026-08-22 audit window added or refreshed these agent-facing relationships:

- `source`: agent-first Git collaboration platform covering the `Project -> Work -> Session -> Change -> Evidence -> Decision -> Canonical Git State` lifecycle, capability-gated HTTP/Git transport, `source submit`, SQLite/JSON stores, tenant-scoped org/project routes, rate limiting, credential scanning, and 101-test local evidence. Treat as a deferred platform/review target for Systems Architect, Integration Engineer, Tooling Developer, Security Reviewer, Code Reviewer, QA Lead, Risk Officer, Release Verifier, and Receipt Collector when explicitly assigned. Do not grant active chain routing, remote mutation, Git-transport authority, organization policy control, acceptance authority, or credential use until a dedicated skill/workflow contract and governance boundary exist.
- `kujo`: the current stable public runtime is now `v1.0.1`; ecosystem installer and noexec temporary-directory fixes strengthen Tooling Developer, Core Developer, Release Verifier, Security Reviewer, and Documentation Writer guidance. Do not infer that the source tree version string is the published stable release; use release tags, `docs/V1_SCOPE.md`, and release artifact evidence for compatibility claims.
- `workcell`: Git patch secret handling now redacts declared secrets and common base64 encodings from persisted run patches and can reject runs whose generated patch contained declared secrets. Existing Workcell ownership remains current; still treat Docker/Podman and host isolation as operator-owned boundaries.
- `ai-chat`: recent stream handling and tool-path fixes refresh existing Integration Engineer, Backend Developer, Frontend Developer, Visual QA Agent, and QA Lead routing. Existing app boundaries remain current: local showcase app, provider-gated chat workflows, offline fixtures, SQLite state, and no blanket model-quality or production certification claims.
- `kujo-skills`: the catalog now includes 95 focused skills, a release-to-site `kujo-ecosystem-launch` coordinator, refreshed SearchBridge and Workcell evidence, and Publishing House skill hardening notes. Treat these as skill-routing refreshes only; they do not expand agent authority beyond the owning repository and workflow contracts.
- `kujo-workflows`: weekly workflow audit refresh preserves cross-repository validation for agents, skills, website-intelligence tools, workflows, and public-site source content. Existing Dispatch, Workcell, Relay, Tribunal, WebOps, and Publishing House workflow boundaries remain current.
- `watchdog`: pricing catalog refresh is retrieval-date sensitive evidence for telemetry cost estimates only. Do not treat pricing snapshots as stable financial guidance.

The 2026-08-29 audit window added or refreshed these agent-facing relationships:

- `anthropic`, `openai`, `gemini`, `openrouter`, `xai`, `groq`, `together`, `fireworks`, `mistral`, `cerebras`, `deepinfra`, `deepseek`, `cloudflare-ai`, `huggingface`, `replicate`, `cohere`, `bedrock`, `azure-ai`, `vertex-ai`, `nvidia-nim`, `perplexity`, `zai`, `fal`, `baseten`, and `ollama`: first-party Kujo provider packages now expose native provider clients and/or AI SDK provider drivers with deterministic offline release gates. Treat them as contract-verified provider adapter work for Integration Engineer, Backend Developer, Security Reviewer, QA Lead, and Release Verifier when explicitly assigned. Do not grant live model access, quota use, provider data retention, pricing claims, or current model-capability claims without explicit live authorization and current provider documentation.
- `kujo-pi`: opt-in Pi integration package exposes trusted-project Kujo tools, configured absolute workflow entrypoints, approval gates, path containment, bounded output, and optional Watchdog/Leash network edges. Treat as an integration/security/tooling review target, not as a replacement for Kujo runtime, provider adapters, workflow engines, MCP authorization, or mobile approval policy.
- `kujolang-mcp`: read-only product-specific MCP catalog server for Kujo projects, skills, workflows, installer profiles, and WebOps capabilities. Treat as a directly verified discovery/catalog integration for Research Analyst, Documentation Writer, and Integration Engineer; public deployment claims still require ingress, Worker, and edge verification.
- `workcell-studio`: WebMCP-native workspace UI for small project creation, file inspection/editing, real Workcell execution, Kujo Eval checks, receipts, patches, manifests, and evidence inspection. Treat as a product/review surface for Frontend Developer, Integration Engineer, QA Lead, Visual QA Agent, Security Reviewer, and Release Verifier when explicitly assigned; do not treat it as a generic chain runtime or approval authority.
- `hermes-kujo-discord-agents`: eight Hermes profile contracts, avatars, installer, read-only knowledge MCP, Discord permission runbooks, and bot-loop limits for a resident Kujo Discord team. Treat as a deployment/profile package owned by Documentation Writer, Product Strategist, Integration Engineer, Security Reviewer, and Release Verifier when explicitly assigned. Do not infer Discord credentials, public bot operation, channel authority, or live community automation.
- `docs.kujolang.ai`: current official docs-site repository with versioned site release policy, SSG build, Site Kit assets, favicon generation, GitHub Pages/Cloudflare deployment docs, and Dispatch 1.2 documentation refresh. Treat as the current public docs site surface for Documentation Writer, Frontend Developer, Visual QA Agent, Product Strategist, and Release Verifier; keep component maturity claims tied to each source repository.
- `kujo`, `kujo-skills`, `kujo-workflows`, `dispatch`, `relay`, `watchdog`, `ai-sdk`, `agents-sdk`, `kennel`, `ssg`, `mcp`, `ai-chat`, `cms`, `spec`, `muzzle`, `packwrite`, `runledger`, and `source`: recent changes refresh existing ownership and verification relevance without broadening role authority. Preserve existing separation between planning, implementation, independent verification, release decision, credential use, and durable evidence capture.

The 2026-09-05 audit window added or refreshed these agent-facing relationships:

- `ability`: portable `kujo.ability/v1` operation contracts with canonical digests, registries, policy/approval/idempotency/audit runtime paths, JSON Schema, SDK previews, an offline pack verifier, and local fixture devkit. Treat as directly verified for Systems Architect, Integration Engineer, Backend Developer, Security Reviewer, QA Lead, and Release Verifier when operation semantics, tool projection, approval binding, or execution receipts are in scope. Do not treat Ability as a network server, global registry, identity provider, authorization system, workflow engine, provider framework, credential store, or production execution substrate.
- `ability-gateway`: Cloudflare Workers control plane and remote MCP transport for the controlled-beta Ability surface at `ability.kujolang.ai`, with GitHub OAuth, tenant-scoped catalog/execution, separate approval flow, idempotency, quotas, D1/KV state, audit history, and local/live certification guidance. Treat as an integration/security/release review target; do not claim broader public-beta or managed-service readiness until live refresh/revocation, negative-token, cross-tenant isolation, approval, audit-export, recovery, privacy, and RPO/RTO gates are complete.
- `paperclip`: host plugin package exposing Scent Context Pack, ChangeBucket/PatchBrief Review Pack, and CaseFile Failure Evidence tools inside Paperclip with pinned component snapshots, path/content guards, bounded child-process execution, and UI/contract/supply-chain verification. Treat as a Paperclip host integration for Integration Engineer, Tooling Developer, Security Reviewer, QA Lead, Code Reviewer, and Context Packager; do not treat it as a replacement for Scent, ChangeBucket, PatchBrief, CaseFile, or Paperclip host policy.
- `email`: Kujo-native email infrastructure foundation with deterministic CLI/API/MCP contracts, diagnostics, DNS planning, queues, reputation, suppression, SMTP/HTTPS services, credential files, receipts, provider-feedback ingestion, and extensive local verification. Treat as a task-specific backend/integration/security/release review target only. The repository explicitly remains not ready for production or Internet exposure because live DNS, public listener, provider enrollment, ClamAV deployment, sustained load, multi-node service adoption, and operator credential boundaries remain incomplete.
- `kujo-workflows` and `kujo-skills`: recent commits refresh workflow/skill catalog state, but no narrow chain skill or workflow contract for routine Ability Gateway, Paperclip, or Email delegation was verified this week. Keep their usage task-specific under existing agents until dedicated contracts appear.

The 2026-09-12 audit window added or refreshed these agent-facing relationships:

- `kennel` and `kennel-registry`: the native installer and publishing workflow now use reviewed Kujo-native registry generation, GitHub Release reconciliation, atomic registry commits, production Pages distribution at `kennel.kujolang.ai`, immutable archive/provenance metadata, and installer protocol review notes. Treat Kennel Registry as directly verified distribution evidence for Dependency Scanner, Tooling Developer, Release Verifier, Documentation Writer, and Security Reviewer when package discovery, install provenance, or registry immutability is in scope. Do not treat it as third-party publishing, account management, a database-backed package service, or permission to rewrite historical package artifacts.
- `kujo` and `kujo-native-package-primitives`: recent branches added or reviewed native package publication primitives such as safe directory symlink cleanup, installation import isolation, process replacement, ownership checks, file locking, and atomic symlink publication. Treat these as Kujo runtime/tooling surfaces for Tooling Developer, Security Reviewer, QA Lead, Release Verifier, and Kennel-related work. Do not claim the currently published stable runtime has unreleased branch-only capabilities until tags, release artifacts, and installer evidence agree.
- `kujo-skills`, `kujo-workflows`, and `kujo-agents` VideoOps: reusable video style and release skills moved into `kujo-skills`, workflow fixtures now resolve production media stages through canonical `kujo-agents/videoops/tools`, and this repository owns the executable VideoOps media, audio QA, and exact-candidate review tools. Existing VideoOps Producer and specialist boundaries remain current; the retired standalone `kujo-videoops` repository remains source provenance only, not a runtime dependency.
- `agent-city`: local visual agent-observation and mission-demo app with real SDK/Dispatch/RAG/MCP/Watchdog integrations, a local Codex subscription provider adapter, browser and mission proof scripts, and explicit release blockers. Treat as a product/review surface for Frontend Developer, Integration Engineer, Visual QA Agent, QA Lead, Security Reviewer, Documentation Writer, and Product Strategist when explicitly assigned. Do not treat it as a chain runtime, universal broker, custom-team importer, production release, or authority over Codex subscription credentials.
- `kujolang-mcp`, `mcp`, `docs.kujolang.ai`, and `kujolang.ai-work`: recent public catalog, installer-profile, release-marker, and documentation refreshes distinguish current runtime release state from website metadata and preserve verified deployment/source provenance. Existing Research Analyst, Documentation Writer, Integration Engineer, Frontend Developer, Visual QA Agent, Product Strategist, and Release Verifier ownership remains current.
- `dispatch`, `agents-sdk`, `rag`, `ai-chat`, `watchdog`, `siteprobe`, `lens`, `fence`, `scent`, `scout`, `redact`, `howl`, `dossier`, `shipcheck`, `casefile`, and `email`: recent hardening commits refreshed evidence boundaries, canonical intake, RAG/docs workflows, local browser/fixture reliability, package release pins, and email readiness proof. Preserve existing role ownership and verification relevance without broadening authority.
- `kujo-payments-review`: a branch-local architecture and fixture evidence packet under a docs-site-shaped repository defines proposed Kujo Payments intent/execution/authorization/receipt contracts, lifecycle transitions, provider evidence limits, and acceptance budgets. Treat it as deferred architecture/security/risk evidence for Systems Architect, Backend Developer, Integration Engineer, Security Reviewer, Risk Officer, QA Lead, Release Verifier, and Product Strategist. Do not treat it as an implemented payments tool, checkout runtime, credential broker, production finance authority, or supported chain capability.
- `astra.robertdevore.com` and `astra2.robertdevore.com`: personal static SiteKit/SSG showcase sites with Cloudflare deployment evidence, WebMCP or Pages notes, SEO audit artifacts, and explicit concept/showcase boundaries. Treat as task-specific website surfaces for WebOps, Frontend Developer, Visual QA Agent, Documentation Writer, and Release Verifier only when assigned; do not add them as Kujo agent capabilities.

The 2026-09-19 audit window added or refreshed these agent-facing relationships:

- `payments`: developer-alpha Kujo Payments repository now implements a simulated local purchase flow, Ability-bound approval semantics, single-use execution claims, uncertain-result reconciliation, private operator controls, crash/concurrency tests, optional MCP/Agents SDK/Dispatch/Workcell integrations, and Link adapter tests with synthetic provider responses. Treat it as a high-risk backend/integration/security/release review target for Backend Developer, Integration Engineer, Systems Architect, Security Reviewer, Risk Officer, QA Lead, Release Verifier, and Product Strategist when explicitly assigned. Do not treat it as real-money ready, a credential broker, a wallet, a merchant checkout service, a production payment authority, or a supported routine chain capability; real Link sandbox validation, deployment isolation, provider authority, recovery, and independent release/security signoff remain open.
- `kujo-cmd`: Command Code local integration package now exposes profile-selected Kujo Abilities and canonical Agent Skills through one local STDIO MCP server, with local source acquisition, Ability IDs/digests/effects, approval/idempotency/receipt handling, bounded output, restart recovery, optional loopback Watchdog, and documented Command Code 1.53.1 evidence. Treat as a host-integration surface for Integration Engineer, Tooling Developer, Security Reviewer, QA Lead, Release Verifier, Context Packager, Code Reviewer, and Documentation Writer when Command Code support is in scope. Do not treat Command Code permission prompts as Kujo approvals, caller-supplied host/session/model identity as verified attestation, or Kujo CMD as a managed gateway or replacement for the owning Kujo tools.
- `kujo-foreman`: release-readiness agent and operator console built with Kujo, Strands Agents, Bedrock, and AgentCore. It reconstructs change intent, derives acceptance criteria, runs verification and risk lanes, applies only bounded low-risk repairs, fails closed through a deterministic Kujo release judge, emits checksummed evidence, and escalates high-consequence ambiguity to a human decision. Treat as a product/review surface for Systems Architect, Integration Engineer, Tooling Developer, QA Lead, Code Reviewer, Security Reviewer, Risk Officer, Release Verifier, Frontend Developer, Visual QA Agent, Documentation Writer, and Product Strategist when explicitly assigned. Do not treat it as the chain's release authority, a universal pull-request reviewer, production CI replacement, or permission to operate Bedrock/AgentCore/cloud resources without explicit credentials and release governance.
- `bb-kujo`: bb theme/plugin repository with bundled fonts/artwork, light/dark palettes, local install commands, compatibility notes, and UI contract tests. Treat as a task-specific design-system/product surface for Frontend Developer, Visual QA Agent, Documentation Writer, Product Strategist, and Release Verifier when assigned. Do not route it as a Kujo tool capability, agent runtime, or proof of bb host compatibility beyond the documented `bb 0.43.x` boundary.
- `ability`: portable Ability profiles were added on top of the existing `kujo.ability/v1` definition/runtime contracts. Existing ownership remains current; profiles control host discovery/exposure only and still do not install code, grant authority, weaken policy, or replace consumer-owned handlers, credentials, transports, persistence, or production isolation.
- `kujo`: recent runtime work refreshed strict URI component decoding, canonical PDF pagination, PostgreSQL lease recovery, unsafe-boundary review, and release/test portability evidence. Existing Tooling Developer, Core Developer, Backend Developer, Security Reviewer, QA Lead, Release Verifier, and Documentation Writer ownership remains current; do not infer new published-stable behavior until version tags, release artifacts, and installer evidence agree.
- `searchbridge`: recent Node 22 SDK typing alignment and pinned GitHub Action refresh preserve the existing WebOps toolchain relationship. No chain ownership changes were warranted.
- `watchdog`, `workcell`, `dispatch`, `paperclip`, and `email`: recent pricing, launch-environment, dependency, pinned dependency, and email hardening commits refresh existing evidence boundaries without broadening chain authority or routine delegation.

The 2026-09-26 audit window added or refreshed these agent-facing relationships:

- `kujo`: current stable runtime documentation now identifies `v1.5.0` as the stable baseline and adds Agent Project CLI contracts, editor-adapter baselines, machine-readable CLI contract detail, generator/async completion notes, and AI-native release evidence. Existing Tooling Developer, Core Developer, Release Verifier, Security Reviewer, Documentation Writer, Systems Architect, and Integration Engineer ownership remains current; do not infer that Agent Projects bypass package, skill, workflow, approval, credential, or host-policy boundaries.
- `kujo-skills`: the skills pack is now a `0.7.0` support/distribution technical preview with 135 skills, including the Kujo Way development baseline, WebOps, Publishing House, VideoOps operator/production skills, and reusable video presets. Existing skill-routing relationships remain current; skills are agent-readable guidance and must not be represented as runtime enforcement.
- `kujo-workflows`: the workflow catalog remains a support/distribution repository for local proof workflows, not a hosted workflow runner. Recent Paperclip-oriented catalog work strengthens task-specific workflow selection for Integration Engineer, Tooling Developer, QA Lead, Security Reviewer, Context Packager, and Documentation Writer without granting live-provider, deployment, package-publication, or hosted-runner authority.
- `scout`: Scout is now `v1.1.0`, requires Kujo `1.5.0+`, and converts security-scan, performance, and labeled-analysis quality checks into release-gated evidence while preserving its explicit non-goal of being a complete static analyzer or enterprise security certification. Existing Research Analyst and Security Reviewer ownership remains current; QA Lead and Release Verifier may rely on Scout receipts only within the documented corpus and contract boundaries.
- `cms` and `cms-example`: CMS now has a certified local/customer-hosted Ability gateway contract and documented production-deployment boundaries, while CMS Example is a separate frontend/Studio adapter and portable theme package for the sibling backend. Treat CMS Core as a backend/integration/security/release review target and CMS Example as a frontend/Studio/theme target when assigned; do not claim managed multi-tenant production readiness, hosted auth, marketplace distribution, or backend contract ownership from the example repository.
- `kujo-pi`, `leash`, `dispatch`, `eval`, `site-kit`, `lens`, `watchdog`, `kennel`, `kennel-registry`, `workcell`, `muzzle`, `redact`, `relay`, `tribunal`, `siteprobe`, `ssg`, `commerce`, and the Publishing House tools (`storydesk`, `dossier`, `galleypack`, `bluepencil`, `assetworks`, `versionseal`, `presswire`, `readersignal`) received recent hardening, release, contract, or documentation updates. These refresh existing role ownership and verification relevance but do not create new chain agents or broaden approval, credential, live-service, publication, or production authority.

The 2026-10-03 audit window added or refreshed these agent-facing relationships:

- `kujo`: current stable runtime documentation now identifies `v1.7.0` as the stable baseline with native and npm artifacts for Linux, macOS, and Windows, VM-first execution, package workflows, and AI-native runtime mechanisms. Existing Tooling Developer, Core Developer, Release Verifier, Security Reviewer, Documentation Writer, Systems Architect, and Integration Engineer ownership remains current. Recent native AOT work was reverted, so do not claim AOT as a stable chain capability.
- `dispatch`: Dispatch 1.3.0 adds durable failure/review controls, restart-safe replay admission, bounded operator rehearsal paths, and stricter continuation handling. Existing General Commander, Chief of Staff, Integration Engineer, Triage Agent, QA Lead, Risk Officer, Release Verifier, and Receipt Collector relationships remain current; live provider and target-infrastructure certification remain deployment-specific.
- `intake`: Intake is now a local-first live mailbox smoke and source-adapter development surface with a tokenized local dashboard, provider webhooks, backup/restore/retention commands, learning export, and policy-gated actions. Broad chain routing remains deferred because no dedicated chain skill/workflow contract was verified; existing Chief of Staff, Triage Agent, Issue Hygiene Worker, Security Reviewer, QA Lead, Release Verifier, Integration Engineer, Backend Developer, and Receipt Collector roles can inspect or improve it when explicitly assigned.
- `presentations`: the new optional slide-deck repository builds browser-native decks with Kujo SSG and SiteKit, JSON deck schemas, static numbered slide URLs, readable text editions, print/PDF output, presenter tools, starter decks, and deterministic preview/build checks. Treat it as a directly verified documentation/frontend/product/release surface for Documentation Writer, Frontend Developer, Visual QA Agent, Product Strategist, and Release Verifier when assigned. Do not create a new deck agent, infer factual accuracy from `check --ready`, or make it an upstream SSG/SiteKit dependency.
- `kujo-openai`: the local plugin repository is now a private native OpenAI local-MCP experiment that projects Kujo Ability contracts through bounded stdio with durable receipts. Treat it as a task-specific host-integration review surface for Integration Engineer, Tooling Developer, Security Reviewer, QA Lead, Release Verifier, and Documentation Writer. Public local-MCP approval, native distribution, Windows acceptance, and end-user support boundaries remain unresolved.
- `workcell`: recent retained-workspace observation and gated local Git-effect changes refresh Tooling Developer, Test Runner, QA Lead, Security Reviewer, Risk Officer, and Release Verifier relevance without changing the operator-owned Docker/Podman, E2B, host-isolation, and Git-effect approval boundaries.
- `ability`: recent durable approval/idempotency services, trusted local review Ability packs, optional ShipCheck release scanning, and host-neutral JSON process handler binding strengthen existing Systems Architect, Integration Engineer, Backend Developer, Security Reviewer, QA Lead, and Release Verifier relationships without turning Ability into a hosted authorization, credential, registry, or execution service.
- `ssg`, `mcp`, `watchdog`, `agents-sdk`, `runledger`, `assetworks`, `tribunal`, `email`, `kujolang-mcp`, `kujo-skills`, `kujo-workflows`, `ai-chat`, `patchbrief`, `shipcheck`, and recent personal/site showcase repositories received hardening, release, contract, SEO, or hosted-metadata updates. These refresh existing task-specific ownership and verification relevance without broadening routine chain authority or creating new agents.

The 2026-10-10 audit window added or refreshed these agent-facing relationships:

- `kujo`: current stable runtime documentation now identifies `v1.8.0` as the stable baseline with VM-first execution, native and npm artifacts, current command/AI/package guidance, Windows/runtime subprocess hardening, DNS dependency updates, database pool fairness repairs, and context-fitting improvements. Existing Tooling Developer, Core Developer, Backend Developer, Security Reviewer, QA Lead, Release Verifier, Documentation Writer, Systems Architect, and Integration Engineer ownership remains current; do not treat Wave C/D ecosystem previews, unpublished participant SDKs, or branch-local hardening notes as released chain capabilities without matching tags and release artifacts.
- `kujo-skills`: the skills pack remains a `0.7.0` technical preview with 135 skills and now points skills at the Kujo `v1.8.0` runtime baseline plus refreshed Kujo MCP/runtime guidance. Existing skill-routing relationships remain current; skills are support guidance and do not enforce runtime behavior.
- `kujo-workflows`: the `0.6.0` support/distribution workflow catalog refreshed its weekly audit while preserving local, fixture-first workflow boundaries. The WebOps dashboard, Publishing House operator, and VideoOps production initializer are usable workflow surfaces when explicitly assigned, but the repository still is not a hosted runner or live-provider authority.
- `kujolang-mcp`: the product-specific read-only MCP catalog refreshed its public ecosystem snapshot. Treat it as deterministic catalog discovery for Research Analyst, Documentation Writer, and Integration Engineer; it still exposes no write, install, filesystem, arbitrary fetch, or secret-reading capability.
- `eval`: recent inventory-gate repairs keep Eval aligned with its 27-check/14-command `v1.0.0` contract and metadata-only Watchdog telemetry projection. Existing QA Lead, Test Runner, and Release Verifier ownership remains current; Eval does not become a sandbox or acceptance authority by itself.
- `dispatch`: recent subgraph settlement fixes scoped settlement to declared members and retained verification evidence. Existing General Commander, Chief of Staff, Integration Engineer, Triage Agent, QA Lead, Risk Officer, Release Verifier, and Receipt Collector relationships remain current; this refresh strengthens graph/replay correctness without granting live-provider or infrastructure certification.
- `commerce`: recent work added operator recovery and safe checkout restart workflows, Square capability-boundary documentation, credential/lifecycle binding, money-state preservation, recovery-race fences, outbox indexing, teardown/restart submission guards, and dependency hardening. Treat Commerce as a high-risk task-specific static-commerce/checkout review surface for Frontend Developer, Backend Developer, Integration Engineer, Security Reviewer, QA Lead, Release Verifier, Risk Officer, and Product Strategist when explicitly assigned; do not grant payment-provider credentials, checkout mutation, order/customer data authority, production checkout readiness, or broad chain routing without a dedicated skill/workflow and independent security/release evidence.
- `tribunal`: `v1.0.2` publication, protected-main tag publication, Kujo 1.8 verification, and clearer README guidance refresh Tribunal as an advisory decision-evidence engine for Risk Officer, Product Strategist, General Commander, and Release Verifier. It still does not replace human release, legal, security, or production decisions.
- `workcell`: dependency integrity and native process-cancellation repairs refresh Workcell's local Docker/Podman execution-gate relevance for Tooling Developer, Test Runner, QA Lead, Security Reviewer, Risk Officer, and Release Verifier. Host isolation, external providers, image governance, and Git-effect approvals remain operator-owned boundaries.
- `watchdog`: canonical record batching, SQLite writer contention handling, native canonical JSON/regex validation, telemetry ID validation, and October pricing refreshes strengthen local telemetry/proxy evidence. Use Watchdog for visible local observability and retrieval-date-sensitive pricing evidence; do not infer production monitoring or current pricing without current retrieval.
- `agent-city`: Agent City reached a verified `0.2.0` local release with standalone installer guidance, workflow setup guides, public showcase/catalog/registry updates, real pixel-video acceptance evidence, and cross-site verification. Existing product, frontend, integration, visual QA, QA, security, documentation, and product-strategy roles remain sufficient; do not promote it to a chain runtime, custom-team importer, production agent host, or Codex credential authority.
- `ai-chat` and `ai-chat-diff-viewer`: recent work prepared AI Chat `v1.3.0`, hardened forwarded-IP guidance and proxy dependencies, fixed attention inbox/notification controls, stopped expired approval loops, preserved approvals during execution recovery, added scoped MCP/attention harness surfaces, extension inbox/command UI, chat supervision UI, and pinned remote transport destinations. Existing Integration Engineer, Backend Developer, Frontend Developer, Visual QA Agent, Security Reviewer, QA Lead, Code Reviewer, and Product Strategist routing remains current; do not treat harness supervision surfaces as a managed production agent host or blanket MCP permission boundary.
- `kujo-cmd`: `0.2.0` added broader Command Code integrations including offline Tribunal review, Dossier evidence inspection, Howl validation/rendering, Lens browser QA lifecycle, a projected browser-review agent, and Command Code 1.75.1 compatibility evidence. Existing Integration Engineer, Tooling Developer, Security Reviewer, QA Lead, Release Verifier, Context Packager, Code Reviewer, and Documentation Writer ownership remains current; Command Code permissions remain separate from Kujo approvals and host/session/model identity remains caller-asserted.
- `kujo-docs`, `docs.kujolang.ai`, `kujo-site-release`, and related site worktrees published Kujo 1.8, Kujo CMD 0.2.0, AI Chat 1.3.0, Tribunal 1.0.2, Presentations, and Agent City guidance across docs, website, MCP catalog, and registry surfaces. Treat these as documentation/frontend/release surfaces with provenance checks, not as maturity promotion for every documented repository.

The 2026-10-31 audit window added or refreshed these agent-facing relationships:

- `kujo`: current stable runtime is `v1.10.0`; recent performance work remains runtime-local and does not broaden agent authority or introduce a new chain capability. Existing implementation, verification, security, documentation, architecture, and integration ownership remains current.
- `kujo-skills`: current support/distribution pack is `0.7.1` with the 136-skill inventory. The Agents SDK maintenance-agent example and authenticated Hermes/Watchdog routing notes are repo-backed guidance with bounded offline/live-verification requirements; they do not create a new agent or grant provider credentials.
- `kujo-workflows`: current support/distribution catalog is `0.6.2` with 44 active workflows. The 2026-10-31 audit refreshed compatibility evidence and Publishing House support pins without changing workflow ownership or promoting live-provider execution beyond existing boundaries.
- `agents-sdk`: the offline maintenance-agent example, approval boundary, redaction, stores, budget behavior, and contract tests are now explicit. Integration Engineer and Systems Architect ownership remains current; use the maintenance fixture as contract evidence, not as production execution or approval authority.
- `watchdog`: authenticated Hermes routing now requires the named `hermes` profile through the local OAuth proxy, a separate Watchdog proxy token, and an actual completion check. Integration Engineer and Receipt Collector ownership remains current; listener health alone is insufficient evidence.

The 2026-10-31 audit did not promote `intake`, `wordpress-migrator`, `workcell`, `kujo-videoops`, or other recently changed sibling repositories to active chain capabilities. Their changes remain repository-local, experimental, or lacking a stable chain skill/workflow contract; existing agents may inspect them only when explicitly assigned.

The 2026-11-07 audit window added or refreshed these agent-facing relationships:

- `kujo-skills`: the `0.7.1` pack now has 136 skills and adds the repository-hardening skill `kujo-hardening`. It is directly useful to Systems Architect, Tooling Developer, Security Reviewer, Code Reviewer, QA Lead, and Release Verifier for bounded review or fix work; it does not authorize commits, pushes, publication, destructive changes, or live external operations.
- `kujo-workflows`: the `0.6.2` catalog refreshed its weekly audit and support evidence for Kujo, Kujo Skills, AI Chat, and Watchdog. The 44-workflow catalog and existing ownership boundaries remain current; sibling-local failures and the Kujo disk-space blocker remain explicit watch items.
- `kujo`, `ai-chat`, and `watchdog`: current heads advanced in workflow compatibility evidence. Their existing runtime, local chat, and telemetry relationships remain supported only within their documented fixture, host, authentication, and live-service boundaries.
- `agent-black-box`, `kujo-hermes`, `hermes-kujo-discord-agents`, and `wordpress-migrator`: recent changes expose product, media, Discord-profile, and migration surfaces, but no new stable chain skill/workflow contract or ownership gap was verified. Keep them task-specific and deferred rather than adding broad agent access.

The 2026-11-21 audit window added or refreshed these agent-facing relationships:

- `kujo-skills`: current `0.7.1` support pack has 136 skills. SiteKit 1.2 routing and AI SDK/RAG provider-registry guidance are directly useful to existing frontend, documentation, integration, backend, security, QA, and release roles; external provider execution remains credential-, cost-, and fixture-gated.
- `kujo-workflows`: the 2026-11-21 weekly audit refreshed evidence for Kujo Skills, SiteKit, AI SDK, RAG, Howl, Lens, and Kujo Agents. Existing AI SDK/Watchdog, RAG, WebOps, Publishing House, and VideoOps relationships remain supported within their documented fixture and host boundaries; external RAG adapters and provider certification remain partial or deferred.
- `software-factory`: `0.2.0` exposes a local, bounded mission controller using canonical roles, Kujo Dispatch, Workcell, Eval, Lens, ShipCheck, and portable evidence. It is a product/integration surface rather than a new chain authority; local candidates do not grant merge, publication, deployment, provider, or approval authority.
- `agent-collaboration`: the deterministic collaboration host has a scoped Slack pilot and local Matrix/fixture paths, with explicit human admission, deployment identity, and operator-owned credentials. It remains a task-specific integration surface; no broad transport authority or new agent is warranted.
- `ai-sdk`, `rag`, `kujo`, `lens`, `digidex`, `docs.kujolang.ai`, `kennel`, `kennel-registry`, `kujolang-mcp`, and `agents.kujolang.ai`: recent changes refresh provider setup, evidence recovery, release/discovery, and Slack/documentation surfaces without changing chain ownership. Preserve independent review and current-runtime verification boundaries.

The 2026-11-28 audit window added or refreshed these evidence-backed observations:

- `ability`: receipt identity is preserved through audit and persistence, fixture idempotency keys are reserved before handler invocation, and retry outcomes are recorded. Existing Integration Engineer, Systems Architect, Backend Developer, Security Reviewer, QA Lead, and Release Verifier ownership remains current; these changes strengthen contract and recovery evidence rather than granting handler, credential, or approval authority.
- `mcp`: the packaged Ability connector now has verified host compatibility, bounded gateway replies, bounded recent audit-log reads, and size/time-bounded native search caching. Keep MCP and Ability Gateway relationships contract-verified and deployment-scoped; do not infer public gateway readiness or remote execution authority.
- `workcell`, `scout`, `eval`, `ssg`, and `tribunal`: recent performance and hardening work reuses validation/redaction evidence, trims report and traversal cost, preserves incomplete Eval outcomes and handwritten DocGen pages, and strengthens evidence/bundle verification. These changes improve existing QA, release, security, documentation, and bounded-execution workflows without changing role ownership.
- `agent-collaboration`, `slack-agent-templates-release`, and `agents.kujolang.ai`: customer-owned Slack setup, active-installation/Worker-origin binding, event-admission hardening, and per-role model receipts are now documented and verified for the scoped pilot. Keep Slack/Matrix credentials, human admission, deployment, external writes, and public bot operation operator-owned; no new agent or broad transport capability is warranted.
- `digidex`, `intake`, `kujo`, `paperclip`, `site-kit`, and `videoops-factory`: recent audits and performance/security fixes are repository-local evidence refreshes. Existing agents may inspect or improve them when explicitly assigned, but no new stable chain skill/workflow contract or ownership gap was verified.

The 2026-12-07 audit window added or refreshed these evidence-backed observations:

- `kujo-grokbuild`: `0.1.0` is a local Grok Build host integration that provisions pinned Kujo components, exposes PatchBrief/ChangeBucket/ShipCheck and related Ability profiles, and exports digest-checked receipts. Treat it as a directly verified host-integration review surface for Integration Engineer, Tooling Developer, Security Reviewer, QA Lead, Release Verifier, Context Packager, Code Reviewer, and Documentation Writer; host/model accounts, downloads, workspace trust, and execution remain operator-owned.
- `kujo-hermes`: `0.1.0` is a native Hermes plugin exposing six Kujo tools with trusted-workspace setup, profile-scoped capabilities, receipts, background execution, and bounded source installation. Treat it as a directly verified host-integration review surface for Integration Engineer, Tooling Developer, Security Reviewer, QA Lead, Release Verifier, Context Packager, and Documentation Writer; Hermes prompts, credentials, containers, browser services, and live-provider prerequisites remain outside the plugin contract.
- `kujo-opencode`: `0.2.1` is a public OpenCode 2 host integration with six specialists, profile-scoped capabilities, explicit effect review, receipts, recovery, and local ShipCheck/demo paths. Treat it as a directly verified host-integration review surface for Integration Engineer, Tooling Developer, Security Reviewer, QA Lead, Release Verifier, Context Packager, Code Reviewer, and Documentation Writer; OpenCode model/provider access, host approval, downloads, and publication remain operator-owned.
- `citadel`, `overwatch`, `watchtower`, and `spectre`: recently changed local-first workstation applications with documented CLI/API contracts, synthetic fixtures, privacy/security boundaries, and release/verification evidence. Their vault/research, authorized wireless/infrastructure diagnostics, camera capture, and biometric comparison capabilities are task-specific product surfaces, not general chain tools; keep them deferred pending a narrow chain skill/workflow contract and explicit privacy, consent, hardware, credential, and independent-review boundaries.
- `digidex`, `kujo-cmd`, `kujo-hermes`, `kujo-opencode`, `kujo-pi`, and the factory repositories: recent changes improve local product, host-integration, and release evidence without creating a new chain role. Existing implementation, integration, security, QA, documentation, receipt, and release roles remain sufficient.

The 2026-12-12 audit window added or refreshed these evidence-backed observations:

- `cms`: v1.2.1 plugin-query and evidence hardening preserves CMS as a directly inspectable backend/Ability/MCP contract for Backend Developer, Integration Engineer, Security Reviewer, QA Lead, and Release Verifier. Plugin installation remains bounded and does not establish hosted auth, managed tenancy, or production infrastructure readiness.
- `eval`: the development checkout now records 29 checks, 16 CLI commands, telemetry qualification, and artifact-manifest verification. QA Lead, Test Runner, and Release Verifier ownership remains current; the new evidence does not make Eval a sandbox or acceptance authority.
- `mcp`: v1.3.3 refreshes certified Ability-host compatibility evidence. Keep MCP as a local, contract-verified integration surface; host, transport, auth, and deployment readiness remain environment-specific.
- `ai-sdk`: v1.2.0 adds certification metadata for forty provider smoke paths while retaining offline-first and credential/cost boundaries. Integration Engineer, Backend Developer, Security Reviewer, and QA Lead ownership remains current; provider certification is retrieval-date and environment sensitive.
- `agents-sdk`: v1.1.3 continues to expose bounded runner, approval, memory, handoff, artifact, cancellation, and budget primitives. The offline harness change only improves environment-read coverage and does not broaden execution authority.
- `email`, `source`, `infrastructure-lab`, `kujo-openclaw`, and `kujo-kiro`: recent local qualification and hardening evidence strengthens existing task-specific integration, tooling, security, QA, release, and receipt review surfaces. No dedicated chain skill/workflow contract or ownership gap was verified, so active routine routing remains deferred.
- `spiel` and `strata`: recent performance records concern local product or memory infrastructure, not a new Kujo chain capability. Strata remains the durable-memory system used for audit handoffs; no agent authority is inferred from its application repository.
- `watchdog`: the full-suite disk-exhaustion record is an unresolved operational watch item. Preserve local telemetry ownership, require capacity-aware verification, and do not claim a clean full-suite result until the documented storage boundary is addressed.
- `watchtower`, `overwatch`, `rig-evaluation`, and `searchbridge`: recent release, qualification, or governance records refresh task-specific product and WebOps evidence without changing chain ownership. Keep camera, wireless/infrastructure, external-service, hardware, and provider boundaries explicit.

The 2026-12-19 audit window added or refreshed these evidence-backed observations:

- `kujo-skills`: the `0.7.1` / 136-skill pack now aligns its Dispatch, Eval,
  Watchdog, SiteKit, and AI SDK guidance with current sibling contracts. The
  changes strengthen existing routing only; they do not grant authority to
  publish, use live providers, bypass approvals, or treat skills as runtime
  enforcement.
- `kujo-workflows`: the `0.6.2` / 44-workflow catalog refreshed evidence pins
  for Kujo, Dispatch, Eval, Watchdog, and Kujo Skills. The weekly audit passed
  catalog, contract, docs, static, and skill validation, but host-dependent
  Tribunal, Relay, Workcell, and relationship gates remained partial because
  the Kujo release binary and Docker/Colima boundary were unavailable.
- `eval`: v2.0.0 now documents 29 checks, 16 CLI commands, typed/closed JSON
  shapes, Watchdog projection, artifact manifests, and exit status `2` for
  inconclusive, incomplete, or invalid evaluation. QA Lead, Test Runner, and
  Release Verifier ownership remains current; release decisions must consume
  the recorded verdict and coverage rather than exit status `0` alone.
- `dispatch`: v1.4.1 hardening covers byte-based control limits, effect-replay
  rejection, retained-host recovery, sourced resource accounting, and bounded
  graph controls. Effect assurance beta and participant interoperability alpha
  remain experimental and opt-in; existing orchestration and approval routing
  ownership is unchanged.
- `watchdog`: v2.0.0 preserves telemetry/export acknowledgement behavior under
  failure, adds bounded export queues and atomic backup/pricing publication,
  and keeps cost values as estimates. The prior full-suite disk-exhaustion
  boundary remains unresolved, so Receipt Collector and Integration Engineer
  must retain capacity-aware verification and must not claim a clean full suite.
- `kujo`, `kujo-rig-runtime`, and `infrastructure-lab`: recent runtime,
  interpreter, standard-library, and Dispatch replay evidence improves local
  performance and qualification records without changing the chain's tool
  authority or requiring a new agent. Keep runtime, host, account, and
  experiment provisioning boundaries with existing Tooling, QA, Security, and
  Release roles.
- `site-kit`, `source`, `watchtower`, `kujo-openclaw`, and `kujo-kiro`: recent
  release or hardening records remain task-specific product/host surfaces.
  No new stable chain skill/workflow contract or ownership gap was verified;
  preserve the existing deferred or explicitly assigned routing.

The 2026-12-26 audit window added or refreshed these evidence-backed observations:

- `kujo-skills`: the `0.7.1` pack currently validates 139 skills. The native
  search guidance was refined, and `kujo-grid-rush`, `kujo-duel`, and
  `kujo-speed-race` provide source-grounded media-production procedures with
  local evidence and deterministic checks. No workflow manifest or chain
  output contract consumes these three media skills, so they remain available
  only to existing VideoOps, documentation, frontend, product, and release
  roles when explicitly assigned; they do not grant publishing or provider
  authority.
- `kujo-workflows`: `0.6.3` still contains 44 workflows. The 2026-12-26 audit
  advanced evidence pins to Kujo Skills `3e390e6`, Kujo `d48717b`, and Watchdog
  `bbc822a`, while preserving existing workflow ownership. Native search and
  the new media skills remain deferred because no stable workflow consumer or
  accepted input/output contract was verified. SiteProbe/ContentGraph,
  Tribunal, Relay, Workcell, and Publishing House host-dependent gates remain
  partial where the required binaries, Docker/Colima, or full fixtures were
  unavailable.
- `postgres-lab`: the repository now exposes a frozen offline baseline,
  correctness/quality checks, 25 workload measurements, queue and recovery
  fixtures, and a disposable-Neon branch lifecycle with explicit cleanup and
  credential boundaries. It is a useful task-specific benchmark and database
  qualification surface for existing Core/Backend/Integration/QA/Security/
  Release roles, but has no chain skill, workflow, or agent-facing manifest;
  keep routine routing deferred.
- `digidex`, `tiny.kujolang.ai`, `connect-4`, `kujo-icons`, `kujo-zed`,
  `site-kit`, `production-lab`, and `infrastructure-lab`: recent release,
  editor, benchmark, visual, and qualification changes remain product or host
  surfaces. Existing frontend, tooling, integration, documentation, QA,
  security, and release roles are sufficient; no new agent or broad capability
  access is justified without a stable chain contract and independent proof.
- `watchdog`, `dispatch`, and `kujo`: current pricing/provenance, replay/
  settlement, and native-runtime changes refresh existing evidence only. Keep
  Watchdog capacity-aware full-suite verification and Dispatch experimental
  assurance/interoperability boundaries explicit; do not promote partial or
  host-dependent checks to supported runtime guarantees.

The 2027-01-02 audit window added or refreshed these evidence-backed observations:

- `kujo-workflows` is `0.6.3` with 44 workflows and `kujo-skills` is `0.7.1` with 139 skills. Their current README/package/version evidence confirms the catalog sizes; the newly published media surfaces do not establish a new workflow consumer or agent output contract.
- `dispatch` is `1.4.2` and now documents WAL/effect observation and replay protections. Effect assurance beta and participant interoperability alpha remain opt-in; existing orchestration, integration, QA, security, and release ownership is sufficient.
- `watchdog` is `2.0.1` and refreshes pricing provenance while retaining the unresolved capacity-aware full-suite boundary. Receipt Collector and Integration Engineer must continue to report storage limits rather than claim a clean full suite.
- `kujolang-mcp` is `0.3.0` with a read-only catalog server and generated Worker contract. The local/catalog contract is directly inspectable; hosted analytics, provenance, and interoperability remain target-specific and do not grant install, write, arbitrary-fetch, or secret access.
- `ssg` is `1.3.1`, `lens` is `1.2.1`, and `ollama` is `0.1.11`. SSG and Lens refresh existing documentation/frontend/visual QA/release relationships. Ollama's native NDJSON path is explicitly provisional and opt-in, so it remains an Integration/Backend/Security/QA review target rather than a broadly enabled agent capability.
- `citadel`, `docs.kujolang.ai`, `email`, and the recent factory/product repositories changed during the window, but their evidence remains product, documentation, or deployment-specific. No stable chain skill/workflow contract or ownership gap justified new agents or broad access.
- Kujo runtime version evidence is inconsistent across the checked-out sibling README, tags, and current ecosystem documentation. Treat `v1.12.0` as the current ecosystem/documentation signal, but require release-artifact or target-runtime verification before claiming compatibility for a specific tool.

## Repeated Operational Patterns

- Read README and AGENTS files first.
- Prefer canonical copyable examples over tests when learning usage.
- Treat tests and fixtures as behavior contracts.
- Exclude generated, dependency, cache, and output folders from broad searches.
- Preserve CLI output and JSON contracts unless intentionally changing them.
- Prefer local deterministic commands and artifact paths over memory.
- Mark enterprise or production claims narrowly and with maturity boundaries.
- Capture evidence through reports, JSON summaries, traces, logs, receipts, or case bundles.

## Mature Enough To Recommend For Routine Use

Repo docs support routine local use for Spec, Eval, Scout, Dispatch offline fixture workflows, CaseFile, RunLedger, Scent, Redact local anonymization, Muzzle trusted local workflows, PackWrite local/team pack generation, Fence architecture checks, ShipCheck release scanning, Lens local browser QA, Kennel launch-safe package workflows, SSG local static-site builds, Watchdog local telemetry/proxy workflows, Relay local alpha lifecycle handoffs, Workcell local Docker/Podman execution gates, Tribunal advisory decision gates, SiteKit local design-system builds, Kujolang MCP local read-only catalog discovery, and offline Kujo AI provider package release gates. Each still requires environment-specific validation before broad enterprise claims.

## Experimental Or Underdocumented

- Concord is useful but explicitly early dogfood and not enterprise-ready.
- PatchBrief is dogfood beta.
- Lens is beta/stabilizing.
- ShipCheck is production-forward alpha.
- MCP is launch-honest as a local foundation but production deployment needs target validation.
- Public Kennel registry behavior, public discovery, moderation, malware scanning, and trust scoring are deferred.
- SITREP appears as a useful role name but not as a confirmed standalone KUJO tool.
- Intake, Cinch, TotalRecall, Ward, Leash, Commerce, Source, Ability Gateway, Paperclip Plugin, Email, Payments, Kujo CMD, Kujo Foreman, Kujo OpenAI local plugin, Kujo Pi, Workcell Studio, Agent City, AI Chat harness surfaces, Hermes Kujo Discord Agents, Citadel, Overwatch, Watchtower, Spectre, and Digidex are deferred as broad chain capabilities until stable chain-specific skills or workflow contracts exist and their approval/credential/runtime/public-operation boundaries are reviewed.
- Presentations is directly useful as a deck-authoring/product surface, but a specialized Presentation agent is rejected for now because existing documentation, frontend, visual QA, product, and release roles cover the lifecycle and no recurring deck-ops workflow requires separate authority.
- Agent Project operation, CMS site/theme operation, Pi capability operation, and Leash mobile-supervision operation remain covered by existing planning, execution, verification, integration, security, release, documentation, and product roles. Do not create specialized agents for these surfaces without a repeated workload and a stable chain-specific workflow contract that preserves independent verification.
- Kujo AI provider packages are supported as package/adapter review targets and AI SDK/native client integrations, but live model usage remains explicit-task-only because credentials, quota, pricing, provider retention, and current model availability are outside static repository proof.
- TruthLens is a product/browser-extension target, not a chain capability. Use existing frontend, security, QA, and release roles for assigned work instead of adding routing or evidence authority.
- Ability is mature enough for routine operation-contract review and integration design; its consumers still own credentials, handlers, persistence, authorization, and production runtime evidence.
- Diff Viewer demo repositories are fixtures, not tool capabilities.

## Missing Docs For Agent Onboarding

- A consolidated "which KUJO tool should my agent use?" guide did not exist before this folder.
- A dedicated SITREP tool or format reference was not found.
- Cross-repo maturity status is spread across individual READMEs.
- Worker-agent guardrails were not centralized before this chain.
- Issue-hygiene workflows appear dependent on external tracker tooling rather than a KUJO-native documented tool.

## Formatting Convention

New agents in this chain use:

```text
chain-of-command/<agent-name>/AGENT.md
chain-of-command/<agent-name>/SKILL.md
```

Non-agent chain support material lives under `00-docs/` so the remaining folders are visually reserved for agent packages:

```text
chain-of-command/00-docs/templates/
chain-of-command/00-docs/benchmarks/
```
