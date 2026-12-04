# Spec-driven development (SDD) frameworks for AI coding assistants: OpenSpec and alternatives as the "requirements writing and change" layer (status 4 Dec 2026)

Scope note: These notes cover the tools as of early December 2026. GitHub release pages show day and month only. The year 2026 comes from a dated third-party comparison of 18 Nov 2026 that lists the same versions ([Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)). Tools covered: OpenSpec, GitHub Spec Kit, Kiro, BMAD Method, Tessl, Agent OS, Task Master, cc-sdd, C², plus traceability add-ons and MCP servers (spec-kit-v-model, spec-kit-trace, SpecTrace.Tool, reqstool, Pharaoh/sphinx-needs, StrictDoc, commercial RM MCPs). Unverified points are marked **[unverified]**.

---

## 1. How are requirements expressed (format, notation), and do they get stable IDs?

### Takeaway
None of the mainstream SDD frameworks gives globally stable requirement IDs out of the box. OpenSpec identifies requirements by their header **name**. It uses RFC-2119 keywords (SHALL/MUST) and GIVEN/WHEN/THEN scenarios. Spec Kit numbers FR-001 and SC-001 **per feature spec**. Kiro uses EARS ("WHEN … THE SYSTEM SHALL …"), but the docs checked did not confirm an ID scheme. Real ID schemes come only from add-ons such as the Spec Kit V-Model pack (`REQ-NNN`, `ATP-NNN-X` …), cc-sdd (numbered EARS requirements) or classic RM tools (sphinx-needs, reqstool, StrictDoc).

### Cited Findings
**OpenSpec (Fission AI)**
- Requirement format in the README: header `### Requirement: Theme selection`, normative text "The app SHALL let users switch between light and dark themes", scenario header `#### Scenario: User toggles dark mode` with bold **WHEN**/**THEN** steps — [OpenSpec README](https://github.com/Fission-AI/OpenSpec)
- Concepts doc: requirements use `### Requirement: <name>` and scenarios use `#### Scenario: <name>`. Scenarios are GIVEN/WHEN/THEN bullets. Strength follows RFC 2119: SHALL/MUST (absolute), SHOULD, MAY — [OpenSpec docs/concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
- Neither the README nor the concepts doc describes requirement IDs. MODIFIED and REMOVED entries repeat the requirement **name** — [concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md); [README](https://github.com/Fission-AI/OpenSpec)
- Name-based identity is confirmed by release v1.15.0: verify was fixed "so a REMOVED requirement is matched to its baseline by exact name" — [OpenSpec releases](https://github.com/Fission-AI/OpenSpec/releases)
- Validation tightening in the releases:
  - v1.16.0 warns when a `Scenario:` lacks a WHEN/GIVEN or THEN step.
  - v1.16.1 fails on unrecognized delta sections such as `## DEPRECATED Requirements`.
  - v2.1.1 warns when a MODIFIED requirement exceeds 500 characters and **allows YAML frontmatter in delta specs**.
  - Source: [OpenSpec releases](https://github.com/Fission-AI/OpenSpec/releases)

**GitHub Spec Kit**
- The spec template has these sections:
  - Prioritized user stories ("Priority: P1"), each with an "Independent Test" and "Acceptance Scenarios" written as "**Given** [initial state], **When** [action], **Then** [expected outcome]".
  - Functional requirements as "**FR-001**: System MUST [specific capability…]".
  - Success criteria as "**SC-001**: [Measurable metric…]" (technology-agnostic and measurable).
  - Key entities, edge cases and assumptions.
  - Open points marked inline as `[NEEDS CLARIFICATION: …]`.
  - Source: [spec-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md)

**Kiro (AWS)**
- requirements.md (or bugfix.md for bugs) "Captures user stories, acceptance criteria, or bug analysis in structured notation". It sits next to design.md and tasks.md — [Kiro docs: Specs](https://kiro.dev/docs/specs/)
- EARS pattern: "WHEN [condition/event] THE SYSTEM SHALL [expected behavior]". Example: "WHEN a user submits a form with invalid data THE SYSTEM SHALL display validation errors next to the relevant fields" — [Kiro docs: Feature Specs](https://kiro.dev/docs/specs/feature-specs/)
- Bugfix specs record "current/expected/unchanged behavior" — [Kiro docs: Specs](https://kiro.dev/docs/specs/)
- The Kiro pages checked do **not** document a numbering or ID scheme, or task-to-requirement references — [Feature Specs](https://kiro.dev/docs/specs/feature-specs/). From memory, Kiro numbers requirements ("Requirement 1", criteria 1.1 …) and tasks cite them as `_Requirements: 1.2_` **[unverified]**.

**cc-sdd (open-source, Kiro-style)**
- Generates an EARS-format requirements.md — [gotalab/cc-sdd README](https://raw.githubusercontent.com/gotalab/cc-sdd/main/README.md)
- DeepWiki says strict numbering is required for traceability across Requirements → Design → Tasks → Implementation, with headings such as "Requirement 1: User Login" — [DeepWiki cc-sdd](https://deepwiki.com/gotalab/cc-sdd/4.4-requirements-format-and-standards)
- The EARS keywords (When/If/While/Where) stay in English as "structural anchors" — via the same search result **[secondary, not fetched]**

**BMAD Method**
- The repo page refers to "briefs, specifications, and architecture" and "tickets". It does not mention FR/NFR IDs or the acceptance-criteria format — [BMAD-METHOD repo](https://github.com/bmad-code-org/BMAD-METHOD)

**Spec Kit V-Model extension (leocamello/spec-kit-v-model)**
- A "self-documenting ID schema where traceability is encoded directly in the identifier". Formats:
  - Requirements: `REQ[-CAT]-NNN`
  - Acceptance: `ATP[-CAT]-NNN-X`, `SCN[-CAT]-NNN-X#`
  - System: `SYS-NNN`, `STP-NNN-X`, `STS-NNN-X#`
  - Architecture: `ARCH-NNN`, `ITP-…`, `ITS-…`
  - Module: `MOD-NNN`, `UTP-…`, `UTS-…`
  - Hazards: `HAZ-NNN`
  - Source: [spec-kit-v-model ID schema](https://leocamello.github.io/spec-kit-v-model/reference/id-schema/)

**reqstool**
- Requirements carry IDs such as `REQ_010` and lifecycle states `draft`, `effective`, `deprecated`, `obsolete` — [reqstool MCP docs](https://reqstool.github.io/reqstool-client/0.4.7/mcp.html)

**Practitioner guidance**
- Use requirement IDs such as `REQ-014` as the core identifier. Put them in test names (`test_req_014_password_reset`) and require `REQ-\d+` in PR titles or descriptions. Write EARS-style acceptance criteria — [dev.to, "Keeping Specs, Tests, And Code In Sync"](https://dev.to/rosgluk/keeping-specs-tests-and-code-in-sync-in-ai-development-jm4)

### Inferences
- For a tracing tool such as OpenFastTrace (OFT), OpenSpec's name-based identity is the main weak spot. A renamed requirement header has a new identity, and the format has no version number. Two workarounds look possible:
  - Embed OFT-style IDs (e.g. `req~theme-selection~1`) in the requirement body.
  - Use the YAML frontmatter now allowed in delta specs (v2.1.1).
  - Neither is a native feature. Both need a project convention plus a validation check.
- Spec Kit's FR-001 and SC-001 restart in each feature spec (they are template numbering). They are not unique across the project unless prefixed with the feature number. This is inferred from the template, not documented.
- EARS (Kiro, cc-sdd) is the most "RM-like" notation and the closest to classic requirement catalogs. OpenSpec's SHALL + WHEN/THEN scenario style is functionally similar and can be made EARS-conformant by convention.

### Gaps
- Kiro's exact numbering scheme and its `_Requirements: x.y_` task linking could not be confirmed from the current docs pages.
- No RENAMED delta section was found in the OpenSpec concepts doc or README. Third-party comparisons mention only ADDED/MODIFIED/REMOVED. Whether renames are supported as of 2.3.0 is unverified.
- BMAD's PRD requirement format (FR/NFR numbering) in v7 was not visible on the repo page.

---

## 2. Living "source of truth" spec vs. per-change specs: how are changes handled and archived?

### Takeaway
OpenSpec is the clearest "spec-anchored" tool. Live specs sit in `openspec/specs/`, changes are delta specs in `openspec/changes/<name>/`, and archiving merges the deltas and moves the change to a dated archive. Spec Kit and Kiro are essentially per-feature ("spec-first"); specs are not systematically maintained afterwards. Tessl was the only tool aiming for "spec-as-source" but has since repositioned. Practitioners report that keeping any living spec current "still requires discipline".

### Cited Findings
**OpenSpec**
- "Specs are the source of truth — they describe how your system currently behaves." Changes are folders with artifacts and delta specs — [concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
- Delta sections and archive behaviour:
  - `## ADDED Requirements` is appended to the main spec.
  - `## MODIFIED Requirements` replaces the existing requirement.
  - `## REMOVED Requirements` deletes the requirement. Removing the last one retires the capability only with `retire_capabilities: true`.
  - `## Purpose` seeds a new spec.
  - The change folder then moves to `changes/archive/` with a date prefix, and its artifacts are preserved.
  - Source: [concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
- Layout: `openspec/changes/<change-name>/` holds `proposal.md`, `specs/`, `design.md` and `tasks.md`. Done changes go to `openspec/changes/archive/<date>-<change-name>/` — [README](https://github.com/Fission-AI/OpenSpec)
- Default schema `spec-driven`: proposal → specs/design → tasks. "Dependencies are enablers, not gates" — [concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
- Workflow variants as of v2.x:
  - Default profile: `/openspec-explore`, `/openspec-propose`, `/openspec-apply-change`, `/openspec-archive-change`.
  - Expanded profile (set with `openspec config profile`): `new-change`, `continue-change`, `ff-change`, `verify-change`, `bulk-archive-change`, `onboard`.
  - "Stores" (planning in a separate repo) are in beta.
  - Source: [README](https://github.com/Fission-AI/OpenSpec)
- v2.0.0 (11 Nov 2026) moved skills to `.agents/skills/` and removed the `/opsx:*` slash commands; for example `/opsx:propose` became `/openspec-propose` — [releases](https://github.com/Fission-AI/OpenSpec/releases)
- v2.2.0 (24 Nov) added the `/openspec` skill router — [releases](https://github.com/Fission-AI/OpenSpec/releases)
- v2.3.0 (2 Dec 2026) added "Lifecycle Actions": actions in `openspec/config.yaml` run before or after creating, implementing or archiving a change, either `auto` or `suggest` — [releases](https://github.com/Fission-AI/OpenSpec/releases)
- Thoughtworks Radar (Trial, Nov 2026): OpenSpec centres on a spec-anchored workflow where changes are tracked against a persistent reference spec. "Spec files are Markdown that agents generate prolifically", and archiving helps, but "maintaining the persistent spec still requires discipline" — [Thoughtworks Radar: OpenSpec](https://www.thoughtworks.com/en-au/radar/tools/openspec)
- Stuart Leo calls OpenSpec "the clearest living-spec model … so the spec describes the system as it is now" — [Stuart Leo, 18 Nov 2026](https://stuartleo.com/articles/spec-driven-development-tools-compared)

**GitHub Spec Kit**
- "Create a constitution once per project and repeat the remaining steps for each feature." The README links to "evolving existing specs" docs and a third-party post, "Living Specs in SpecKit" — [Spec Kit README](https://github.com/github/spec-kit)
- Böckeler (Oct 2025): Spec Kit treats a spec as "a living artifact for the lifetime of a change request, not the lifetime of a feature". It creates a branch per spec and is "spec-first only" despite GitHub's spec-anchored aims — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- New `/speckit-converge` step. The article describes it as checking code against the artefacts until it reports "Converged" — [Spec Kit README](https://github.com/github/spec-kit); [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)
- v1.4.2 (17 Nov 2026): the tasks command "reports analyze drift" — [Spec Kit releases](https://github.com/github/spec-kit/releases)

**Kiro**
- Per-feature specs plus project-level steering files under `.kiro/steering/` — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)
- Böckeler: "mostly spec-first", with no clear guidance on maintaining specs across tasks — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- The Kiro docs pages checked do not describe keeping specs in sync with code after implementation — [Kiro Feature Specs](https://kiro.dev/docs/specs/feature-specs/)

**BMAD**
- A ticket tree (initiative → epic → story) plus a project-context block kept in AGENTS.md — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)

**Agent OS**
- Living mission, roadmap and tech-stack docs plus per-spec folders — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)

**Tessl**
- In Oct 2025 Tessl "explicitly aspires to a spec-anchored approach" and explored spec-as-source, marking generated code "GENERATED FROM SPEC - DO NOT EDIT" — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- The Dec 2026 homepage no longer uses spec-driven or spec-as-source language. Tessl now calls itself "the agent enablement platform" ("skills, loops, factory", "control plane for agent context") — [tessl.io](https://tessl.io/)

### Inferences
- For a requirements catalog that must hold at project end, OpenSpec's model fits best among SDD tools: live spec + dated, archived change records = an audit trail of requirement changes. The archived change folders can serve as change-request evidence toward the customer.
- OpenSpec's lifecycle actions (v2.3.0) are a natural hook for the planned stack. For example, run OFT tracing or a requirement-ID lint before archive, and fail or suggest if links are missing. This is inferred from the feature description and is not an advertised use case.
- Spec Kit would need an extra convention or extension to keep a consolidated, current requirement catalog. By default the per-feature specs pile up in `specs/NNN-*` folders. That folder layout comes from earlier versions and was not visible on the current README.

### Gaps
- No official Spec Kit documentation of "living specs" was fetched; only the README's link titles were seen.
- How the OpenSpec "verify" skill checks implementation against specs is not described: no mechanics are given in concepts.md.

---

## 3. Support for traceability to code and tests, acceptance-criteria verification, reports

### Takeaway
No mainstream SDD framework produces a deterministic requirement → code → test → result trace report. The capabilities found:
- **OpenSpec:** a `verify-change` skill (LLM-based) and scenario-based tasks.
- **Spec Kit:** `analyze` and `converge` checks (LLM-based), with traceability only via community extensions.
- **Kiro:** property-based tests derived from EARS requirements, with hover links to the requirement.
- **BMAD TEA:** an LLM-generated traceability matrix plus PASS/CONCERNS/FAIL/WAIVED gate that consumes test results.

Deterministic, ID-based tracing comes from add-ons: spec-kit-v-model (regex scripts, matrices A–D), SpecTrace.Tool (imports Spec Kit and OpenSpec), reqstool (MCP, JUnit XML), sphinx-needs + Pharaoh/ubTrace, StrictDoc. This supports the planned split: SDD tool for writing, OFT or a similar tool for tracing.

### Cited Findings
**OpenSpec**
- No formal links between requirements and code or tests. Scenarios "should be testable" and tasks should state how they are verified, but these are guidelines, not a trace mechanism — [concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
- `verify` is optional: "implementation matches specs", no mechanics given — [concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
- Expanded profile includes `openspec-verify-change` — [README](https://github.com/Fission-AI/OpenSpec)
- Jama (an RM vendor) says OpenSpec can sit alongside formal requirements management when repo-level planning needs governed traceability — [Jama blog: OpenSpec guide](https://www.jamasoftware.com/blog/openspec-guide/) **[secondary, via search summary; vendor perspective]**

**GitHub Spec Kit**
- Clarification, checklists and consistency analysis are covered in the SDD walkthrough — [README](https://github.com/github/spec-kit)
- v1.4.2 adds "Tasks command cites canonical field constraints and reports analyze drift" and a "Spec Status" extension — [releases](https://github.com/github/spec-kit/releases)
- The `spec-kit-trace` extension scans `REQ-XXX` tokens and generates a matrix. A stricter V-Model pack targets IEC 62304 and ISO 26262 teams — [dev.to, rosgluk](https://dev.to/rosgluk/keeping-specs-tests-and-code-in-sync-in-ai-development-jm4)
- **spec-kit-v-model**:
  - Matrix A: requirements ↔ acceptance tests.
  - Matrix B: system design ↔ system tests.
  - Matrix C: architecture ↔ integration tests.
  - Matrix D: module design ↔ unit tests.
  - Matrix H: hazard analysis (FMEA).
  - Validation uses deterministic regex scripts (e.g. `validate-requirement-coverage.sh`): "Running a validation script twice produces identical results". The scripts are tested by 364 BATS and 347 Pester tests.
  - MIT licence.
  - Source: [spec-kit-v-model](https://leocamello.github.io/spec-kit-v-model/reference/id-schema/)
- **SpecTrace.Tool** (.NET CLI, NuGet 0.10.2-preview.1) imports from Spec Kit and OpenSpec and produces a traceability report and test scaffolding. Test evidence counts only if the test's requirement-ID list includes the spec's ID — [NuGet: SpecTrace.Tool](https://www.nuget.org/packages/spectrace.tool) **[via search summary; not fetched]**

**Kiro**
- Correctness properties are extracted from EARS requirements and turned into property-based tests that run "hundreds or thousands of random test cases". PBTs are "optional by default" — [Kiro docs: Correctness](https://kiro.dev/docs/specs/correctness/)
- Hovering a property "reveals its connection to the original requirement and linked task". On failure Kiro surfaces the shrunk counterexample and offers fixes to spec, implementation or test. No report format is documented — [Kiro docs: Correctness](https://kiro.dev/docs/specs/correctness/)
- "Analyze Requirements" checks for "logical inconsistencies, ambiguities, conflicting constraints, and gaps" — [Kiro Feature Specs](https://kiro.dev/docs/specs/feature-specs/)
- When all tasks run, Kiro builds a dependency graph executed in waves — [Kiro docs: Specs](https://kiro.dev/docs/specs/)

**BMAD Method (Test Architect / TEA)**
- TEA "guides risk-based test strategy, framework setup, automation, test review, traceability, and release-gate decisions" — [BMAD repo](https://github.com/bmad-code-org/BMAD-METHOD)
- Trace workflow:
  - Phase 1 maps requirements to tests with coverage FULL/PARTIAL/NONE and writes `traceability-matrix.md`.
  - Phase 2 is a gate decision PASS/CONCERNS/FAIL/WAIVED, based on evidence (coverage %, quality scores, NFRs).
  - Phase 2 requires actual test execution results and is skipped without them.
  - Source: [TEA docs: Run Trace](https://bmad-code-org.github.io/bmad-method-test-architecture-enterprise/how-to/workflows/run-trace); [TEA overview](https://bmad-code-org.github.io/bmad-method-test-architecture-enterprise/explanation/tea-overview/)

**reqstool (open source, MIT)**
- An MCP server exposes requirements, SVCs (software verification cases: `automated-test`/`manual-test`/`review`), MVRs (manual verification results with pass/fail, date, comment) and traceability status.
- Tools include `get_requirement_status` and `get_requirements_status`.
- Builds regenerate `annotations.yml` and JUnit XML. `@Requirements` annotations are read from source code (Java, Python, TypeScript).
- Source: [reqstool MCP docs](https://reqstool.github.io/reqstool-client/0.4.7/mcp.html)

**sphinx-needs ecosystem**
- Pharaoh is an "AI assistant framework for sphinx-needs projects" (Claude Code and Copilot skills). Skills: trace, change impact via sphinx-codelinks, gap/MECE analysis, quality gate, link-completeness check, process audit. It "reads need types, link types, and ID settings from your existing sphinx-needs configuration".
- The repo is **archived**; its functions "are now part of the Pharaoh integration in ubCode and ubTrace". MCP integration is listed as a ubCode feature.
- Source: [Pharaoh repo](https://github.com/patdhlk/pharaoh)
- No official sphinx-needs MCP server was found in search — [search result set](https://github.com/patdhlk/pharaoh)

**StrictDoc**
- No official StrictDoc MCP server or AI integration found. A third-party Leanpub book, "Governing AI Coding Agents with StrictDoc & Tracey Stack", pairs StrictDoc with a tool called Tracey for requirement-to-code/test links — [Leanpub](https://leanpub.com/GoverningAICoding)

**Commercial RM MCP servers**
- Jama Connect MCP — [datasheet, May 2026](https://www.jamasoftware.com/media/2026/05/Jama-Connect-MCP-Datasheet.pdf)
- Spira MCP server ("AI can now work with Spira, not just read it") — [Inflectra](https://inflectra.com/Company/Article/announcing-next-generation-spira-mcp-server-2028.aspx)
- Visure MCP — [Visure](https://visuresolutions.com/ai-engineering/mcp-engineering-ai-agents)
- All three are via search results only and were not fetched.

**Practitioner advice**
- Hand-maintained trace tables "are themselves a form of drift risk"; generate them instead. Agent trace reports should be treated "the way you would treat a junior reviewer's pass" — [dev.to, rosgluk](https://dev.to/rosgluk/keeping-specs-tests-and-code-in-sync-in-ai-development-jm4)

### Inferences
- For customer-facing proof of fulfilment, the LLM-based checks are not reproducible evidence: OpenSpec verify, Spec Kit analyze/converge, BMAD TEA trace matrix. The deterministic options are OFT-style ID tracing, spec-kit-v-model scripts, reqstool, sphinx-needs and StrictDoc. This supports keeping OFT as the trace engine, with the SDD tool only as the authoring and change layer.
- BMAD TEA's gate (requirement → test mapping + test results → PASS/FAIL/WAIVED) is conceptually closest to the planned "self-built test-result check". However, the mapping is produced by an agent and is not ID-deterministic.
- reqstool is the only open-source tool found with requirement-status semantics (requirement → verification case → automated/manual result) exposed via MCP. It is relevant if manual verification results (non-software or hardware tests) must be recorded. It targets Java, Python and TypeScript code annotations, not C/embedded **[inference from listed plugins]**.
- spec-kit-v-model is the most complete "SDD + formal IDs + V-model + deterministic validation" package found. It is tied to Spec Kit, not OpenSpec.

### Gaps
- Whether spec-kit-v-model imports test results (it has a "Test Results" guide that was not fetched), and its version and activity.
- Whether OFT has been publicly combined with OpenSpec or Spec Kit: no source found.
- Current status and pricing of ubCode/ubTrace (useblocks) with Pharaoh and MCP were not researched.
- SpecTrace.Tool details are from a search summary only.

---

## 4. Tool neutrality: supported AI assistants, vendor account, licence, open source

### Takeaway
OpenSpec (MIT, 30+ tools via skills), Spec Kit (MIT, 40+ agents), BMAD (MIT, skills-capable agents), Agent OS (MIT) and cc-sdd (MIT) are vendor-neutral and need no vendor account of their own. Kiro is a commercial AWS product with sign-in and credits. It is no longer Claude-only but forbids third-party harnesses. Tessl is a commercial platform with a free tier. Task Master is MIT + Commons Clause and needs a model API key.

### Cited Findings
**OpenSpec**
- MIT; "we support 30+ tools and growing" — [README](https://github.com/Fission-AI/OpenSpec)
- The supported-tools doc lists about 40 targets, each with its own skill path, including:
  - Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, Kiro
  - Cline, Continue, OpenCode, Junie, Qwen Code, Zed, Devin Desktop/Windsurf
  - a shared `.agents` target
  - Source: [docs/supported-tools.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/supported-tools.md)
- v2.0.0 **dropped Amazon Q Developer** — [releases](https://github.com/Fission-AI/OpenSpec/releases). This conflicts with supported-tools.md, which still lists Amazon Q and `opsx-` command paths, so the doc looks stale relative to 2.x.
- Collects anonymous telemetry by default — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared). The opt-out mechanism was not verified.
- Since v2.1.1 skills install offline from the CLI package, so Git and network access are no longer needed — [releases](https://github.com/Fission-AI/OpenSpec/releases)
- Thoughtworks calls it "iterative and tool agnostic" and notes that it does not need vendor-specific IDE integrations — [Thoughtworks Radar](https://www.thoughtworks.com/en-au/radar/tools/openspec)
- OpenSpec's own comparison:
  - Spec Kit: "Thorough but heavyweight. Rigid phase gates, lots of Markdown, Python setup."
  - Kiro: "locked into their IDE and limited to Claude models."
  - Source: [README](https://github.com/Fission-AI/OpenSpec)
  - The Kiro claim is **outdated** per Kiro's pricing page (see below).

**GitHub Spec Kit**
- MIT; 40+ agents including Claude Code, Codex CLI, Cursor, Copilot, Gemini CLI and Kiro CLI — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared); [README](https://github.com/github/spec-kit)
- v1.4.0 maps reasoning effort and context size for Copilot, Codex and Claude Code — [releases](https://github.com/github/spec-kit/releases)
- Python-based CLI: OpenSpec's README cites "Python setup" — [README](https://github.com/Fission-AI/OpenSpec)

**Kiro**
- Plans and credits:

  | Plan | Price | Credits/month |
  |---|---|---|
  | Free | $0 | 50 |
  | Pro | $20/user/month | 1,000 |
  | Pro+ | $40/user/month | 2,000 |
  | Pro Max | $100/user/month | 5,000 |
  | Power | $200/user/month | 10,000 |
  | Teams | $20/seat/month | 500 included per seat |

  Source: [Kiro pricing](https://kiro.dev/pricing/)
- Sign-in uses social login or AWS Builder ID; Enterprise uses IAM Identity Center — [Kiro pricing](https://kiro.dev/pricing/)
- Models: "Auto" (a mix of frontier models) by default. Selectable models come from OpenAI, Anthropic, xAI and open-weight families (Kimi, DeepSeek, GLM, Qwen …) — [Kiro pricing](https://kiro.dev/pricing/)
- "Third-party automation harnesses that route requests outside Kiro's native interfaces are not permitted" — [Kiro pricing](https://kiro.dev/pricing/)
- Thoughtworks lists Kiro among tools that "require vendor-specific IDE integrations" — [Thoughtworks Radar](https://www.thoughtworks.com/en-au/radar/tools/openspec)
- cc-sdd claims Kiro spec compatibility and portability across 8 agents (Claude Code, Cursor, Gemini CLI, Codex, Copilot …), MIT — [cc-sdd (Utakata listing)](https://github.com/Utakata/cc-sdd); [gotalab README](https://raw.githubusercontent.com/gotalab/cc-sdd/main/README.md)

**BMAD**
- MIT. "You need an AI coding tool that supports skills (such as Claude Code, Codex, or Cursor)." Plugin marketplaces exist for Claude Code, Codex, Copilot CLI, Qwen Code, Cursor and Antigravity — [BMAD repo](https://github.com/bmad-code-org/BMAD-METHOD)

**Agent OS**
- MIT. "Works alongside Claude Code, Cursor, Antigravity, and other AI tools" — [Agent OS repo](https://github.com/buildermethods/agent-os)
- Paid Builder Methods Pro exists for community support — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)

**Tessl**
- Free tier of 1,000 credits a month on a single workspace. "Publishing and installing skills is always free." Agents listed: Claude Code, Cursor, Codex, Antigravity / Copilot, Gemini. The homepage gives two inconsistent lists — [tessl.io](https://tessl.io/)

**Task Master**
- MIT + Commons Clause. Needs a model provider key unless routed through Claude Code or Codex CLI — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)

**C²**
- CC BY-NC-SA 4.0. The article author built it — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)

### Inferences
- For "no AI vendor lock-in", OpenSpec, Spec Kit, BMAD, cc-sdd and Agent OS qualify, since all store plain Markdown in the repo. Kiro does not: it requires its own IDE/CLI and account, and forbids external harnesses, even though it now offers multiple model vendors. Kiro-format specs can still be produced vendor-neutrally with cc-sdd.
- OpenSpec's default telemetry may need disabling for customer projects with confidentiality requirements. Check the OpenSpec docs for the opt-out.
- C²'s non-commercial licence (CC BY-NC-SA) is a likely obstacle for a company using it in paid customer projects. Task Master's Commons Clause is less of an issue for internal use.

### Gaps
- OpenSpec's telemetry opt-out mechanism and what data is collected were not verified.
- Whether Kiro's free tier strictly requires sign-in (very likely, but not stated on the pricing page).

---

## 5. Maturity: release history, activity, adoption, backing; criticisms and limits

### Takeaway
As of Dec 2026, Spec Kit is the most adopted (about 154k stars, weekly releases). OpenSpec is the second most popular open framework (about 76k stars). It moved quickly through a major 2.0 break (Nov 2026) and reached Thoughtworks "Trial". BMAD (about 56k stars) is mid-transition to v7. Agent OS is small and standards-focused. Tessl has left the SDD-framework niche. Recurring criticisms are Markdown overhead and review burden, spec drift ("specification rot"), context bloat, and weak fit for small tasks. Evidence on productivity is anecdotal or vendor-benchmarked.

### Cited Findings
**Overview of adoption and versions (Dec 2026)**

| Tool | Stars / adoption | Latest version seen | Backing |
|---|---|---|---|
| OpenSpec | 76.4k stars, 5.2k forks, 1,087 commits | v2.3.0 (2 Dec 2026) | Fission AI |
| GitHub Spec Kit | 153.8k stars | 1.4.7 (2 Dec 2026) | GitHub |
| BMAD Method | 56.2k stars, 6.2k forks | v7 current per repo; conflicting reports | bmad-code-org community |
| Agent OS | 5.7k stars, 132 commits | v3.0 (20 Jan 2026) | Builder Methods |
| Kiro | commercial | changelog current to 16 Nov 2026 | AWS |
| Task Master | n/a | 0.43.1 (31 Mar 2026) | n/a |
| Tessl | commercial | n/a | Tessl (company) |

Sources: [OpenSpec repo](https://github.com/Fission-AI/OpenSpec), [OpenSpec releases](https://github.com/Fission-AI/OpenSpec/releases), [Spec Kit repo](https://github.com/github/spec-kit), [Spec Kit releases](https://github.com/github/spec-kit/releases), [BMAD repo](https://github.com/bmad-code-org/BMAD-METHOD), [Agent OS repo](https://github.com/buildermethods/agent-os), [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared).

**OpenSpec**
- Release cadence: 10 releases between 17 Oct and 2 Dec 2026, roughly weekly. Steps:
  - v1.14.3 (17 Oct)
  - v1.15.0 (24 Oct)
  - v1.16.0 (30 Oct, Node 22 floor)
  - v1.17.0 (9 Nov, "2.0 notice")
  - v2.0.0 (11 Nov, `/opsx` removed)
  - v2.1.0 (17 Nov, global skills)
  - v2.2.0 (24 Nov)
  - v2.3.0 (2 Dec)
  - Source: [releases](https://github.com/Fission-AI/OpenSpec/releases)
- A YC Launch page exists ("openspec, the spec framework for coding agents"), suggesting Y Combinator backing of Fission AI — [YC Launches](https://www.ycombinator.com/launches/Pdc-openspec-the-spec-framework-for-coding-agents) **[page not fetched; backing details unverified]**
- Thoughtworks Radar: Assess (Apr 2026) → **Trial** (Nov 2026). "Several of our teams have reported success with it." Teams report "more predictable agent output and fewer unintended changes compared to bare prompting" and it works on brownfield, "retrofitting specs onto existing code" — [Thoughtworks Radar: OpenSpec](https://www.thoughtworks.com/en-au/radar/tools/openspec)
- Criticisms:
  - Manual spec drift is the "dominant complaint". An HN practitioner reportedly said specs keep "drifting … until you have duplication and contradictions across specs" — [CodeMySpec](https://codemyspec.com/blog/codemyspec-vs-openspec) **[competitor source; original HN comment unverified]**
  - A small UI redesign experiment with OpenSpec (GPT-5.3 Codex, then Copilot + Haiku 4.5) took about 2 hours, and "the new front-end looked almost identical to the original". A plain Instructions.md was "faster, cheaper, and easier to iterate on" — [dev.to](https://dev.to/incomplete_developer/openspec-spec-driven-development-failed-my-experiment-instructionsmd-was-simpler-and-faster-3a5d) **[anecdotal, single project]**
  - OpenSpec generated about 250 lines of spec artifacts vs. about 800 for Spec Kit at the same stage — [CodeMySpec: OpenSpec vs Spec Kit](https://codemyspec.com/blog/openspec-vs-spec-kit) **[via search summary; competitor source]**

**GitHub Spec Kit**
- About 115k stars by June 2026 — [ssojet comparison](https://ssojet.com/blog/best-spec-driven-development-tools.md) **[via search summary]**
- About 154k by Dec 2026 — [repo](https://github.com/github/spec-kit)
- Releases 1.3.2 (6 Nov) to 1.4.7 (2 Dec 2026), with frequent extension and preset catalog growth. Examples: Azure DevOps lifecycle extension, Spec Kit for GitHub Projects, Spec Status — [releases](https://github.com/github/spec-kit/releases)
- Thoughtworks Radar (Assess, 15 Apr 2026): teams experiment "mostly in brownfield environments". Problems include instruction bloat leading to "context rot", unnecessary defensive checks and verbose markdown. "Ultimately, experienced engineers" get the most value — [Thoughtworks Radar: Spec Kit](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit). Volume number ambiguous on the page.
- An earlier Thoughtworks assessment says Spec Kit and Superpowers are "better suited to greenfield projects than brownfield ones" — [Thoughtworks Radar: OpenSpec](https://www.thoughtworks.com/en-au/radar/tools/openspec). This partly contradicts the Spec Kit blip's brownfield usage.

**Kiro**
- Böckeler: for a small bug it was "like using a sledgehammer to crack a nut" (4 user stories, 16 acceptance criteria) — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- A vendor benchmark of 50 Python tickets reports Kiro 82% vs Spec Kit 80% — [Uvik](https://uvik.net/blog/spec-driven-development-benchmark/) **[single vendor; indicative only]**

**BMAD**
- v7 introduces a `bmad` "Chief of Staff" agent and named specialist agents. Legacy v6.12 remains via `npx bmad-method@6 install` — [BMAD repo](https://github.com/bmad-code-org/BMAD-METHOD)
- Conflict: Stuart Leo (18 Nov 2026) calls stable v6.12.4 (14 Oct 2026) current and V7 "preview alpha" — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)
- "More process than the others" — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)
- A CRM dashboard benchmark reportedly took 5.5 h with BMAD vs 12 min with OpenSpec (Reenbit) — [search summary of 2026 comparisons](https://codemyspec.com/blog/best-spec-driven-development-tools) **[unverified secondary]**

**Agent OS**
- v3 "handed spec writing and orchestration back to the agent, keeping only standards" — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)
- Repo describes "injecting your codebase standards and writing better specs" (Discover/Deploy/Index Standards, Shape Spec) — [Agent OS repo](https://github.com/buildermethods/agent-os)

**Tessl**
- Spec Registry (open beta) and Framework (closed beta) launched Sept 2025; registry of 10,000+ library specs — [Tessl blog](https://tessl.io/blog/tessl-launches-spec-driven-framework-and-registry/) **[via search summary]**
- tessl-labs/spec-kit tile "archived … Feb 4, 2026 … Superseded by tessl-labs/intent-integrity-kit" — [Tessl registry](https://tessl.io/registry/tessl-labs/spec-kit/0.6.4) **[via search summary]**
- The current homepage is positioned on agent context, skills and "factory" — [tessl.io](https://tessl.io/)

**Task Master**
- The author sees "slower open-source activity this year" — [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared)

**General SDD criticisms**
- Thoughtworks "Spec-driven development" technique blip (Assess, 5 Nov 2025): workflows "remain elaborate and opinionated" — [Thoughtworks Radar SDD](https://www.thoughtworks.com/radar/techniques/spec-driven-development) **[via search summary]**
- Böckeler (15 Oct 2025):
  - Kiro and Spec Kit: "neither of them is suitable for the majority of real life coding problems".
  - "I'd rather review code than all these markdown files".
  - Large context "doesn't mean that AI will properly pick up on everything".
  - Risk of combining model-driven development's inflexibility with LLM non-determinism.
  - "Spec" is "semantically diffused".
  - Source: [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- "A spec that nobody re-checks against the running system is worse than no spec at all"; agents "will happily follow whatever the code actually does" — [dev.to, rosgluk](https://dev.to/rosgluk/keeping-specs-tests-and-code-in-sync-in-ai-development-jm4)
- A 2026 comparison recommends:
  - Spec Kit "for most people starting today"
  - OpenSpec for brownfield or a lighter process
  - Kiro for one-vendor integration
  - BMAD for a full delivery method
  - Agent OS for convention enforcement
  - Source: [Stuart Leo](https://stuartleo.com/articles/spec-driven-development-tools-compared) (the author builds C², a competing kit)

### Inferences
- OpenSpec's high release velocity and the breaking 2.0 change (command renames, removed tool support) mean upgrade churn. The repo-stored artifact format (specs/changes Markdown) appears stable across 1.x → 2.x; the changes were to skills and commands. A team should pin versions per customer project.
- Spec Kit has the larger ecosystem (extensions such as v-model, trace, Azure DevOps and GitHub Projects). This is relevant if a ready-made traceability extension is valued over OpenSpec's lighter living-spec model.
- SDD tools' main documented risk for the "proof" use case is spec drift. The proof chain must therefore not rely on the SDD tool alone. A deterministic trace check (OFT) and test-result evidence are needed, which matches the planned stack.

### Gaps
- No independent, non-vendor quantitative study of SDD effectiveness was found. All benchmarks are vendor-run or anecdotal.
- Fission AI's funding and team size, and Spec Kit's official GitHub support commitment, were not verified.
- No original Hacker News or Reddit threads were fetched. HN statements are second-hand.

---

## 6. Suitability beyond pure software (embedded, hardware, non-software customer projects)

### Takeaway
All mainstream SDD frameworks are built around a coding agent implementing tasks in a repo. Their requirement formats (Markdown + SHALL/EARS + scenarios) are domain-neutral, but nothing in OpenSpec, Kiro or Spec Kit core addresses hardware or non-software verification. The embedded- and safety-oriented options found are:
- spec-kit-v-model (V-model levels, hazard/FMEA, compliance pages for IEC 62304, ISO 26262 and DO-178C).
- The sphinx-needs ecosystem (Pharaoh/ubTrace, references to ISO 26262 and ASPICE).
- reqstool (manual verification results).

BMAD offers non-software modules, but for business and creative work, not engineering.

### Cited Findings
- spec-kit-v-model:
  - Levels: requirements ↔ acceptance, system ↔ system test, architecture ↔ integration, module ↔ unit, plus a hazard analysis (FMEA) validator.
  - Compliance pages for IEC 62304 (medical), ISO 26262 (automotive) and DO-178C (aerospace).
  - Cites IEEE 1016, IEEE 42010 and ISO 29119-4.
  - Source: [spec-kit-v-model](https://leocamello.github.io/spec-kit-v-model/reference/id-schema/)
- Pharaoh (sphinx-needs) skills reference "ISO 26262-8 §6, ASPICE 4.0, or ISO/SAE 21434" and include FMEA and architecture drafting. The project is archived and was folded into ubCode/ubTrace — [Pharaoh repo](https://github.com/patdhlk/pharaoh)
- reqstool verification cases can be `automated-test`, `manual-test` or `review`. Manual verification results record pass/fail with date and comment — [reqstool MCP docs](https://reqstool.github.io/reqstool-client/0.4.7/mcp.html)
- BMAD v7 optional modules: Founder (business side of a startup), Creative (talks, essays, scripts) and Game Dev Studio (v6.12 only) — [BMAD repo](https://github.com/bmad-code-org/BMAD-METHOD)
- BMAD TEA's gate also evaluates NFR compliance and risk areas without tests — [TEA docs](https://bmad-code-org.github.io/bmad-method-test-architecture-enterprise/how-to/workflows/run-trace)
- Kiro is an IDE/CLI/web product for software development. Its specs feed coding tasks and property-based tests — [Kiro docs](https://kiro.dev/docs/specs/); [Correctness](https://kiro.dev/docs/specs/correctness/)
- OpenSpec's default schema is proposal → specs → design → tasks, with tasks as a checklist. Custom schemas exist; the default is named `spec-driven` — [concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)

### Inferences
- **Embedded firmware:**
  - OpenSpec and Spec Kit are usable, since they are language-agnostic Markdown. They provide no linkage to C/C++ code or hardware-in-the-loop test results, so OFT (which supports C/C++ tags) or a similar tool must provide the link.
  - Kiro's property-based testing is less applicable to firmware on target hardware.
- **Non-software customer projects** (e.g. installations, documentation, consulting deliverables):
  - The "change → tasks → apply (agent writes code)" loop of SDD tools largely does not apply.
  - The useful part is the living requirement catalog with change archiving. OpenSpec's specs/changes/archive model could still serve as a plain Markdown catalog.
  - Verification would be manual (inspection, review, acceptance test protocol). An RM/trace tool with manual-result support (OFT with manual coverage artifacts, reqstool MVRs, sphinx-needs, StrictDoc) fits better there than an SDD framework.
- A uniform setup across all three project types plausibly combines:
  - One requirement syntax convention (EARS-style SHALL statements + scenarios).
  - Stable IDs added by convention (OFT-style).
  - OpenSpec (or Spec Kit) only for software and firmware change flow.
  - The tracer as the single source of the proof report.
  - This is an inference, not a documented pattern.

### Gaps
- No documented case of OpenSpec, Spec Kit or Kiro being used for hardware or non-software projects was found.
- Whether OpenSpec custom schemas can model non-code workflows (e.g. "verification protocol" artifacts instead of tasks) was not researched in depth.
- StrictDoc's own AI features (if any) as of Dec 2026 were not confirmed. No official StrictDoc MCP server was found.
