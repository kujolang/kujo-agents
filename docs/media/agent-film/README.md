# Kujo Agents

[Watch the 90-second film](film.mp4) · [ElevenLabs v4 transcript](transcript.txt) · [Timed cues](script.json) · [Final captions](captions.srt) · [Explore the agents](https://agents.kujolang.ai/)

These are reusable role contracts. Each row shows one example tool. Factories select roles by task and permissions. The roster shows the broader catalog, including roles outside the default factory routes.

## 00:07.5 · [Software Factory](https://github.com/kujolang/software-factory/blob/8c9d6bc/README.md)

CHAIN OF COMMAND   /   28 ROLES

Dispatch routes the work. Workcell runs the code. Reviewers check the result. Replay the evidence on the Factory Floor.

### 00:12.5 · Who decides what to build?

Agent | [Tool example](../../../chain-of-command/00-tool-agent-map.md)
---|---
[General Commander](../../../chain-of-command/general-commander/AGENT.md) | Dispatch
[Chief of Staff](../../../chain-of-command/chief-of-staff/AGENT.md) | Spec
[Product Strategist](../../../chain-of-command/product-strategist/AGENT.md) | Tribunal
[Research Analyst](../../../chain-of-command/research-analyst/AGENT.md) | Scout
[Systems Architect](../../../chain-of-command/systems-architect/AGENT.md) | Agents SDK
[Risk Officer](../../../chain-of-command/risk-officer/AGENT.md) | Concord
[Planner](../../../chain-of-command/planner/AGENT.md) | Spec

### 00:16.5 · From spec to working code

Agent | [Tool example](../../../chain-of-command/00-tool-agent-map.md)
---|---
[Spec Writer](../../../chain-of-command/spec-writer/AGENT.md) | Spec
[Core Developer](../../../chain-of-command/core-developer/AGENT.md) | Kujo runtime
[Backend Developer](../../../chain-of-command/backend-developer/AGENT.md) | AI SDK
[Frontend Developer](../../../chain-of-command/frontend-developer/AGENT.md) | SiteKit
[Integration Engineer](../../../chain-of-command/integration-engineer/AGENT.md) | Agents SDK
[Tooling Developer](../../../chain-of-command/tooling-developer/AGENT.md) | Kennel
[Documentation Writer](../../../chain-of-command/documentation-writer/AGENT.md) | Kujo Docs

### 00:20.5 · The independent checks

Agent | [Tool example](../../../chain-of-command/00-tool-agent-map.md)
---|---
[Code Reviewer](../../../chain-of-command/code-reviewer/AGENT.md) | PatchBrief
[Security Reviewer](../../../chain-of-command/security-reviewer/AGENT.md) | Fence
[QA Lead](../../../chain-of-command/qa-lead/AGENT.md) | Eval
[Test Runner](../../../chain-of-command/test-runner/AGENT.md) | Workcell
[Visual QA Agent](../../../chain-of-command/visual-qa-agent/AGENT.md) | Lens
[Dependency Scanner](../../../chain-of-command/dependency-scanner/AGENT.md) | Kennel
[Lint Runner](../../../chain-of-command/lint-runner/AGENT.md) | Muzzle

### 00:24.5 · What changed? Can it ship?

Agent | [Tool example](../../../chain-of-command/00-tool-agent-map.md)
---|---
[Triage Agent](../../../chain-of-command/triage-agent/AGENT.md) | Dispatch
[Issue Hygiene Worker](../../../chain-of-command/issue-hygiene-worker/AGENT.md) | Intake
[Context Packager](../../../chain-of-command/context-packager/AGENT.md) | Scent
[Routine Worker](../../../chain-of-command/routine-worker/AGENT.md) | Kujo Doctor
[Receipt Collector](../../../chain-of-command/receipt-collector/AGENT.md) | RunLedger
[SITREP Agent](../../../chain-of-command/sitrep-agent/AGENT.md) | RunLedger
[Release Verifier](../../../chain-of-command/release-verifier/AGENT.md) | ShipCheck

## 00:28.5 · [WebOps Factory](https://github.com/kujolang/webops-factory/blob/b6e6f57/README.md)

WEBOPS   /   28 ROLES

Inspect a site copy. Apply scoped repairs. Compare before and after. You review the patch. The original site stays untouched.

### 00:33.5 · Where are readers looking?

Agent | [Tool example](../../../webops/webops-catalog.json)
---|---
[Trend Scout](../../../webops/trend-scout/AGENT.md) | SearchBridge
[Keyword Opportunity Analyst](../../../webops/keyword-opportunity-analyst/AGENT.md) | SearchBridge
[Competitor Intelligence Analyst](../../../webops/competitor-intelligence-analyst/AGENT.md) | SiteProbe
[Content Gap Analyst](../../../webops/content-gap-analyst/AGENT.md) | ContentGraph
[Backlink & Mention Analyst](../../../webops/backlink-mention-analyst/AGENT.md) | SearchBridge
[Search Performance Analyst](../../../webops/search-performance-analyst/AGENT.md) | SearchBridge
[AI Search Visibility Analyst](../../../webops/ai-search-visibility-analyst/AGENT.md) | SearchBridge

### 00:37.5 · Which pages still earn a place?

Agent | [Tool example](../../../webops/webops-catalog.json)
---|---
[Content Decay Analyst](../../../webops/content-decay-analyst/AGENT.md) | SearchBridge
[Internal Link Specialist](../../../webops/internal-link-specialist/AGENT.md) | ContentGraph
[Content Accuracy Reviewer](../../../webops/content-accuracy-reviewer/AGENT.md) | RAG
[Cannibalization Analyst](../../../webops/cannibalization-analyst/AGENT.md) | ContentGraph
[Content Portfolio Manager](../../../webops/content-portfolio-manager/AGENT.md) | ContentGraph
[Content Pruning Analyst](../../../webops/content-pruning-analyst/AGENT.md) | ContentGraph
[Information Architecture Auditor](../../../webops/information-architecture-auditor/AGENT.md) | ContentGraph

### 00:41.5 · What breaks the visit?

Agent | [Tool example](../../../webops/webops-catalog.json)
---|---
[Site QA Operator](../../../webops/site-qa-operator/AGENT.md) | Lens
[Performance Analyst](../../../webops/performance-analyst/AGENT.md) | SearchBridge
[Accessibility Auditor](../../../webops/accessibility-auditor/AGENT.md) | Lens
[Schema Auditor](../../../webops/schema-auditor/AGENT.md) | SiteProbe
[Link Health Auditor](../../../webops/link-health-auditor/AGENT.md) | SiteProbe
[Metadata Auditor](../../../webops/metadata-auditor/AGENT.md) | SiteProbe
[Technical SEO Auditor](../../../webops/technical-seo-auditor/AGENT.md) | SiteProbe

### 00:45.5 · Can people find the fix?

Agent | [Tool example](../../../webops/webops-catalog.json)
---|---
[SEO Auditor](../../../webops/seo-auditor/AGENT.md) | SiteProbe
[Indexation Analyst](../../../webops/indexation-analyst/AGENT.md) | SiteProbe
[Search Submission Operator](../../../webops/search-submission-operator/AGENT.md) | SearchBridge
[Analytics Analyst](../../../webops/analytics-analyst/AGENT.md) | SearchBridge
[Distribution Operator](../../../webops/distribution-operator/AGENT.md) | Howl
[Search & Web Standards Watch](../../../webops/search-web-standards-watch/AGENT.md) | RAG
[WebOps Reporter](../../../webops/webops-reporter/AGENT.md) | RunLedger

## 00:49.5 · [Publishing House Factory](https://github.com/kujolang/publishing-house-factory/blob/639b6c3/README.md)

PUBLISHING HOUSE   /   23 ROLES

Start with a sourced brief. Trace claims to excerpts. Review the exact draft. Open a station to inspect its editorial handoff.

### 00:54.5 · Who sets the editorial brief?

Agent | [Tool example](../../../publishing-house/00-tool-workflow-map.md)
---|---
[Publisher](../../../publishing-house/publisher/AGENT.md) | StoryDesk
[Editor-in-Chief](../../../publishing-house/editor-in-chief/AGENT.md) | StoryDesk
[Managing Editor](../../../publishing-house/managing-editor/AGENT.md) | StoryDesk
[Editorial Strategy Director](../../../publishing-house/editorial-strategy-director/AGENT.md) | StoryDesk
[Brand Strategy Director](../../../publishing-house/brand-strategy-director/AGENT.md) | BluePencil
[Director of Editorial Intelligence](../../../publishing-house/director-of-editorial-intelligence/AGENT.md) | Dossier

### 00:58.5 · One idea, several formats

Agent | [Tool example](../../../publishing-house/00-tool-workflow-map.md)
---|---
[Creative Director](../../../publishing-house/creative-director/AGENT.md) | StoryDesk
[Commissioning Editor](../../../publishing-house/commissioning-editor/AGENT.md) | StoryDesk
[Features Writer](../../../publishing-house/features-writer/AGENT.md) | GalleyPack
[Technical Editor & Writer](../../../publishing-house/technical-editor-writer/AGENT.md) | Dossier
[Campaign Copywriter](../../../publishing-house/campaign-copywriter/AGENT.md) | StoryDesk
[Art Director](../../../publishing-house/art-director/AGENT.md) | AssetWorks

### 01:02.5 · Who challenges the draft?

Agent | [Tool example](../../../publishing-house/00-tool-workflow-map.md)
---|---
[Developmental Editor](../../../publishing-house/developmental-editor/AGENT.md) | BluePencil
[Copy Chief](../../../publishing-house/copy-chief/AGENT.md) | BluePencil
[Standards & Evidence Editor](../../../publishing-house/standards-evidence-editor/AGENT.md) | Dossier
[Franchise & Adaptation Editor](../../../publishing-house/franchise-adaptation-editor/AGENT.md) | StoryDesk
[Audience Development Director](../../../publishing-house/audience-development-director/AGENT.md) | ReaderSignal
[Production Editor](../../../publishing-house/production-editor/AGENT.md) | VersionSeal

### 01:06.5 · Where does the story go?

Agent | [Tool example](../../../publishing-house/00-tool-workflow-map.md)
---|---
[Publishing Operations Director](../../../publishing-house/publishing-operations-director/AGENT.md) | PressWire
[Newsletter Editor](../../../publishing-house/newsletter-editor/AGENT.md) | StoryDesk
[Social & Community Editor](../../../publishing-house/social-community-editor/AGENT.md) | StoryDesk
[Case Study Editor](../../../publishing-house/case-study-editor/AGENT.md) | StoryDesk
[Video & Audio Producer](../../../publishing-house/video-audio-producer/AGENT.md) | AssetWorks

## 01:10.5 · [VideoOps Factory](https://github.com/kujolang/videoops-factory/blob/a2fa046/README.md)

VIDEOOPS   /   6 ROLES

Register the assets. Edit in HyperFrames. Inspect the render. Follow the handoffs from brief to review cut.

### 01:15.5 · Who gets the final cut?

Agent | [Tool example](../../../videoops/videoops-catalog.json)
---|---
[VideoOps Producer](../../../videoops/producer/AGENT.md) | Dispatch
[Video Creative Director](../../../videoops/creative-director/AGENT.md) | Spec
[Video Asset Scout](../../../videoops/asset-scout/AGENT.md) | VideoOps Media
[Video Media Generator](../../../videoops/media-generator/AGENT.md) | FFmpeg
[Video HyperFrames Editor](../../../videoops/hyperframes-editor/AGENT.md) | HyperFrames
[Video Critic](../../../videoops/video-critic/AGENT.md) | VideoOps Review

## 01:19.5 · [Product Launch Factory](https://github.com/kujolang/product-launch-factory/blob/6354079/README.md)

CROSS-TEAM HANDOFFS

One brief across teams. Site, article and video. Newsletter and social posts. Inspect the launch package before you approve it.

## Production

Built from Kujo Agents 1.5.1 with the Kujo dither-proof template, original site mark, Departure Mono and the [agent platform hero](https://agents.kujolang.ai/assets/images/agent-development-platform.webp). Original instrumental score generated with Sound and mastered for this film. Narrated by ElevenLabs stock Brian with eleven_v4. The final subtitles follow the recorded takes. Run `node narrate.mjs --plan` for the planned timings and plain text.

Use Node 26 and FFmpeg with libx264 and AAC. In this directory run `npm ci`, `node build.mjs`, `node brief.mjs` and `node film.mjs preview`. Check the previews and move the existing film.mp4 aside before running `bash render.sh`. Without voice.json the renderer produces an instrumental cut. For narration, copy script.json to voice.json and reuse local takes. Generating missing takes with `node narrate.mjs --allow-tts` requires authorized ElevenLabs credits. The original instrumental is available at commit 3179629.
