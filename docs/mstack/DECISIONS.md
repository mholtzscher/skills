# Mstack maintenance decisions

Initial record created 2026-10-15 and cross-checked against the published bundle at `f26c267`. This is the durable record of design intent. [SKILL.md](../../mstack/SKILL.md) and its linked playbooks contain the executable instructions. The upstream-source provenance record was retired on 2026-10-21 under [D44](#d44-retire-upstream-provenance-tracking). Approvals below were user-confirmed per batch in the 2026-10-15 to 2026-10-19 sessions and PRs 2 through 5, except where a decision names its own approval.

The decisions below are accepted unless explicitly marked otherwise. When revising a decision, retain its ID and old outcome as superseded, link its replacement, and record the new approval and reason. Add proposals separately until accepted. Refresh dated validation observations when new evidence arrives. A missing test is not permission or a commitment to add it.

## Accepted decisions

### D01: Own the workflow independently

Mstack owns this repository's engineering workflow. Upstream parity and a workflow-tools runtime dependency are not goals. Preserve attribution and licenses when adapting content.

### D02: One explicit entry point and three terms

`mstack/SKILL.md` is the sole discoverable entry, explicitly invoked for a task. Supporting procedures are plain Markdown. Use **playbook** for a task procedure, **principle** for cross-cutting decision guidance, and **role** for a delegated responsibility. This supersedes the initial main-plus-shortcuts layout.

### D03: Consolidate routing without losing instructions

Shared rules, the principle index, host selection, investigation guidance, and PR intent routing live in the main skill. Load only the selected playbooks and relevant principle leaves. Consolidation changed headings, links, and agreed terminology, not substantive instructions.

The shared-rule organization is superseded by [D47](#d47-keep-the-entry-contract-separate-from-procedures), entry-level PR intent routing by [D48](#d48-remove-duplicate-entry-routers), and host selection by [D88](#d88-make-opencode-implicit-and-remove-host-adapters). The single-entry design remains accepted.

### D04: Approve both planning paths

The agent chooses a sketch or full spec based on uncertainty, impact, and scope, and the user can override that choice. Both require approval before implementation. Reuse already-given approval and reopen it when material new evidence changes the outcome.

Amended 2026-12-28 by [D125](#d125-apply-simplicity-first-guardrails): sketch is the default, and spec is chosen only when a spec trigger clearly applies. Both paths still require approval.

### D05: Approved ordinary coding includes delivery

Approved feature, bug-fix, refactoring, and spec-implementation work continues through verification, cleanup, one PR, and repair of required CI within scope. Ordinary delivery stops before merging. Stacks and merging require explicit requests.

### D06: Preserve distinct PR intents and agreement boundaries

Publish, rewrite metadata, triage feedback, fix agreed feedback, inspect checks, and watch are independently selectable. Triage is read-only until agreement. Feedback fixes publish first, then react or resolve. Monitoring after standalone publication or feedback fixes is read-only. Coding tasks own required-CI repair. Keep the visual PR format of why the change, special notes, a visual change outline, and verification.

Automatic monitoring after standalone publication is superseded by [D58](#d58-separate-publication-from-preparation-and-monitoring). Explicit Watch remains read-only, and feedback-fix monitoring and coding-task CI repair are unchanged.

### D07: Delegate selectively; let hosts own models

Use separate contexts when independent exploration, implementation, or review materially helps. Coupled implementation has one writer. Models and roles come from host configuration. Mandatory implementation delegation, routine design panels, and model setup are rejected. Optional delegation can fall back to disclosed direct work. Explicitly required independent review or parallel execution remains unmet until satisfied or revised.

Selective delegation for writing and for review of a change that writers made, the one-writer statement, and the rejection of mandatory implementation delegation are superseded by [D118](#d118-replace-selective-delegation-with-guardrails-for-cheap-workers). Host-owned models and the rule for explicitly required independent review remain accepted.

### D08: Retain material principle citations

Read relevant principle leaves before applying them and cite a principle when it materially changes a decision. Relevance determines use. Presence of a principle does not trigger heavyweight design or delegation by itself.

Amended 2026-12-28 by [D125](#d125-apply-simplicity-first-guardrails): the entry states this guard directly.

### D09: Keep all three cleanup passes and useful rationale

Code cleanup, prose cleanup, and comment review are distinct mandatory passes before publication. Comment review preserves useful non-obvious rationale and investigates uncertain constraints. Default-to-delete treatment of unresolved constraints is rejected.

The three distinct passes are superseded by [D119](#d119-keep-only-prose-cleanup-in-the-cleanup-playbook). The three checks stay mandatory before publication, and the protection of useful rationale remains accepted.

### D10: Vendor selected procedures; keep specialists external

Show-me, show complexity, spec-planner, grilling, domain modeling, orchestration, explanation, review, forensics, and related procedures are maintained mstack content behind the single entry. Service-design, go-test-effectiveness, skill-creator, writing-for-agents, agent-browser, and terminal-control stay external.

### D11: Put deterministic mechanics in standalone Bun scripts

Use Bun and TypeScript for PR targeting, thread collection, check classification, failure-log evidence, and the local decision-log append helper. Preserve unknown evidence as distinct from success. Keep approval and publication policy in the playbooks. Mstack supplies no scheduler or host-enforced permissions.

### D12: Host questions are the default review interface

Use structured host questions for decisions, with conversational fallback. Inbox or Plannotator review is optional, used when requested or when an artifact benefits from it.

The entry-level Inbox/Plannotator recommendation is retired by [D49](#d49-place-orientation-before-routing); host-question policy remains accepted.

Planning and Alignment rounds no longer use host questions, by [D122](#d122-settle-planning-decisions-in-rounds-on-a-page). Host questions remain the default for a single decision outside a round. Rounds also open Plannotator without a request. Every other review stays opt-in.

### D13: Build and publish before a separate cutover

Building, deprecating the standalone orchestrator, and publishing are authorized independently of installation, global host configuration, and workflow-tools removal. Installation requires the entire `mstack/` directory under a skill search root.

### D14: Include verification-skill creation and maintenance

Keep one verification-skill playbook with Create and Maintain sections. Generated skills default to project-local `.agents/skills/verify-<app>/`. Creation proves one mapped feature end to end. Maintenance covers every mapped feature, confines corrections to the target skill directory, and retains evidence through cleanup. Implementation changes require approval.

[D89](#d89-close-opencode-only-review-gaps) adds a verified native-path fallback when the default is not discovered, preserving explicit destinations and established project layouts.

### D15: Commit maintenance context

Keep this decision record and a short maintainer `AGENTS.md`, linked from the development guide. D29 moved them to `docs/mstack/`, reached through repository-root `AGENTS.md`.

### D16: Restore show-me source fidelity

Accepted 2026-10-15. Restore the complete show-me body with all ten worked examples and styling guidance. Adaptations are limited to single-entry packaging, host-compatible opening, and formatting. Attribution stays in maintenance and license files, not runtime instructions.

### D17: Restore spec-planner source fidelity

Accepted 2026-10-15. Restore the full spec-planner workflow and all four references with formatting changes only. Keep the sketch route, both approval gates, prior-answer reuse, explicit output paths, proposal-only refinement, and host tool adaptations.

The mandatory 2 to 4 question CLARIFY phase is replaced by PROPOSE after DISCOVER, by [D122](#d122-settle-planning-decisions-in-rounds-on-a-page).

### D18: Restore the remaining selected vendor procedures

Accepted 2026-10-15. Restore show-complexity, grilling, and domain-modeling in full, including the visual-selection table, whole-frontier interview contract, and glossary and ADR formats. Keep host questions, selective delegation, prior-answer reuse, read-only scope, and sketch or spec approval before implementation.

The whole-frontier question interview is replaced by rounds, by [D122](#d122-settle-planning-decisions-in-rounds-on-a-page). The visual-selection table, glossary and ADR formats, read-only scope, and sketch or spec approval before implementation stay.

### D19: Restore orchestration and explanation evidence

Accepted 2026-10-15. Restore orchestration roles, briefs, ownership, handoff, and escalation guidance, plus the complete How and Why procedures with their references. Keep selective delegation, host-owned models, bounded read-only investigation, and citation discipline. Restore the PR incomplete-review stop rule: publication and metadata rewrites stop before writes when the scoped diff review is incomplete.

[D105](#d105-inline-narrow-how-and-why-investigations) changes when How and Why load their detailed guidance. The full procedures and evidence boundaries remain available.

### D20: Restore review and blast-radius evidence

Accepted 2026-10-15. Restore Review and Interrogate with all four references and the Blast-radius proof ladder with dependency, timing, and local-patch checks. Review stays report-only. The user chose evidence-led structural review: keep every diagnostic, including the 1,000-line threshold, but require a concrete maintainability problem to block. Requested model diversity must be real or reported unmet.

### D21: Restore benchmarking and hillclimbing

Accepted 2026-10-15. Restore the benchmark checklist and Hillclimb procedure with its frozen harness, exact nine-field log, and seven ordered mantras. Keep approval before harness or product experiments, reuse of an approved experiment series within budget, and one ordinary unmerged PR for production changes.

### D22: Restore refactoring proof and visual-parity baselines

Accepted 2026-10-15. Restore Refactoring with behavior pins and ordered green slices, and Visual parity with frozen baselines, shared-primitives-first order, and per-component image comparison. The user chose the agreed visual contract: pixel-exact is the default, approved differences are predefined and reported separately, and zero unexplained pixels are required.

### D23: Restore Teach, Catch-up, and Recall

Accepted 2026-10-15. Restore Teach, Catch-up, and Recall in full, including teaching examples, carried-forward user decisions, live-state checks, and scoped history evidence. Teaching stays read-only. Missing transcripts and unverified live state remain explicit gaps.

### D24: Restore prose cleanup and reflection

Accepted 2026-10-15. Restore the 28-pattern prose catalog with strict source style for editable prose, and Reflection with all four reviewer and synthesis references. Exact quotations, code, commands, citations, and technical meaning stay protected. Accepted reflection items remain proposals pending selection. Tracker writes need current authorization.

Reflection packaging is superseded by [D53](#d53-keep-reflect-and-delegate-skill-development-to-specialists); its review and approval boundaries remain accepted.

The strict-style policy is superseded by [D95](#d95-integrate-technical-writing-and-clarity-exceptions), which permits clarity-based style exceptions and grammatical parentheses. The complete catalog pass and exact-evidence protections remain accepted.

[D97](#d97-consolidate-prose-rules-under-the-writing-standard) supersedes the fixed 28-pattern catalog organization with a shared standard and a smaller supplemental catalog; exact-evidence protections remain accepted.

### D25: Restore decision trails

Accepted 2026-10-15. Restore the decision-trail procedure, six-column template, worked example, and local append helper. Trails stay local in ignored storage or an agreed outside-tree path. The user chose selective review. Read-only reviews propose corrections rather than appending them.

The every-reply Attention-section requirement is superseded by [D86](#d86-report-trail-review-status-at-completion-or-handoff).

Selective review is superseded by [D120](#d120-read-orchestration-before-every-task). The review runs when a run completes.

### D26: Restore the consolidated principles

Accepted 2026-10-15. Restore substantive diagnostics and examples from the 24 principle sources into the 14 consolidated files. The user chose evidence-driven tool creation, risk-based semantic types, and declared migration phases. The proceed-first policy stays rejected.

### D27: Restore Architecture and Swarm; defer Arena

Accepted 2026-10-15. Restore Architecture and Swarm in full, including grounding, rationale, red-flag screening, receipt validation, and coverage and race rules. The user deferred Arena restoration. Architecture-only work stops at a design package and approval request.

### D28: Restore testing, forensics, and one-off performance detail

Accepted 2026-10-15. Restore TDD, Bug fix, Runtime forensics, Trace forensics, and one-off performance detail, including reproduction, hypothesis elimination, practical regression alternatives, flaky-test discipline, and trace-backed comparison. New tests, instrumentation, parsers, and product fixes need current implementation authority.

### D29: Separate runtime packaging from repository maintenance

Accepted 2026-10-15. Keep only `SKILL.md`, `LICENSE`, playbooks, principles, runtime references, helpers, and helper usage in `mstack/`. Maintenance records live in `docs/mstack/` and development tooling lives in `tooling/mstack/`. Runtime files must not depend on repository maintenance documents.

The exclusion of a root user guide is superseded by [D54](#d54-ship-a-concise-readme-with-the-bundle); maintenance records and tooling remain outside the bundle.

### D30: Keep runtime reading flow downward and retain peer composition

Accepted 2026-10-15. Runtime links go down or stay within a layer: entry, playbooks, then supporting material. Remove backlinks to the entry and from supporting files to playbooks. Keep peer composition and shared-resource links. Maintenance documents are outside this rule.

The root README's human-facing navigation is handled by [D54](#d54-ship-a-concise-readme-with-the-bundle); instruction-layer constraints remain accepted.

### D31: Colocate playbooks and their owned references

Accepted 2026-10-15. Give every playbook a `playbooks/<name>/PLAYBOOK.md` entry with owned prompts, templates, formats, and examples in that folder's `references/`. Keep cross-cutting guidance in root `references/` and `SKILL.md` as the sole discoverable entry.

### D32: Add Big pictures, little words as a Show me mode

Accepted 2026-10-16. Incorporate the requested `backnotprop/bro` skill as a named HTML-first mode within Show me, with independently written instructions for large visuals and brief text. The source declares no license for this skill, so its text is not vendored and existing MIT notices are unchanged.

### D33: Read planning templates by document type and stage

Accepted 2026-10-16. Split the combined planning template resource into five files beside Planning. Drafting reads only the chosen format. The handoff template is read only after approval in Done.

### D34: Disclose glossary-map and final-report templates when needed

Accepted 2026-10-16. Extract the glossary-map format, Interrogate report, and Planning completion response into their own references. Context selection moved into the calling playbook. Callers read each template only at its relevant writing stage.

### D35: Require a visual PR change outline explicitly

Accepted 2026-10-16. Make the visual requirement explicit in the shared PR metadata reference. The change outline must contain a relevant diagram, responsibility tree, focused diff, or pseudocode. A prose summary or file-by-file changelog does not satisfy it. Explicit user or repository formatting instructions still take precedence.

[D99](#d99-include-captured-visual-evidence-in-pr-delivery) adds captured product evidence for visible and interactive changes alongside this structural outline.

### D36: Add a coding-standards workflow

Accepted 2026-10-18. Add a Coding standards playbook with Find, Apply, Capture, and Survey sections, a root smell baseline, and owned rule-format and survey-source references. Implementation reads standards too, not only review. Standards findings carry a review bucket, and correctness or security defects stay in their main bucket. Rules and checks start as proposals. Standards-file edits need explicit row selection. New checks need implementation approval and ordinary delivery.

### D37: Drop explicit repository-instruction reads

Accepted 2026-10-19. Remove the explicit repository-instruction reads from spec-implement, planning, and verification inventory. The harness injects `AGENTS.md` as system instructions. Shared-rule authority for explicit user and repository instructions is unchanged. Approval: Inbox thread `msg_01M5922TTVBZ0RDARQWW83MF1X`, user answered approved 2026-10-19.

### D38: Trim playbook no-op sentences for directness

Accepted 2026-10-19. Remove persona framing, same-file restatements, shared-rule repeats already loaded with the entry, and throat-clearing across all playbooks. Substantive instructions, permission boundaries, approval gates, and evidence requirements are preserved. Approval: user directive Apply then, 2026-10-19.

### D39: Trim principle no-op sentences for directness

Accepted 2026-10-19. Remove agreed no-op sentences across the 14 principles, including same-file restatements, slogans, disclaimers, and shared-rule repeats already loaded with the entry. Substantive diagnostics and D09 comment protection are preserved. Approval: user-selected Agreed plus shared-rule scope, 2026-10-19.

### D40: Second trim pass on principles

Accepted 2026-10-19. Extend D39 with the reconciled pass-2 findings. Excluded wording rewrites and operative trims. Approval: user-selected Add shared-rule too scope, 2026-10-19.

### D41: Routing fixes from mstack usage sessions

Accepted 2026-10-19. Five routing fixes from session evidence: architectural why goes to Exploration Architecture, explicit-invocation fallback reports a missing entry instead of substituting another skill, complexity triggers route to Show complexity without implying effort estimation, retro routes to Skill development Reflect, and timing and benchmark requests route to read-only Performance. Approval: user yes to implementing all five, 2026-10-19.

The retro destination is superseded by the standalone Reflect route in [D53](#d53-keep-reflect-and-delegate-skill-development-to-specialists).

### D42: Entry-trigger disambiguation from dual-worker review

Accepted 2026-10-19. Ten trigger fixes both workers independently flagged, covering repair versus diagnose wording, narrowed read-only investigation scope, recall as recent-work review, scoped-change cleanup, spec implementation without pre-approval implication, skill author and evaluation routing, analysis-only complexity assessment, current-session retro scope, and monitor on the PR row. Excluded single-worker extras and rewrites. Approval: user-selected Both-agree only scope, 2026-10-19.

The skill author/evaluation route is retired by [D53](#d53-keep-reflect-and-delegate-skill-development-to-specialists); session retro routing remains supported through Reflect.

### D43: Add a Tour playbook for shared, visual walkthroughs

Accepted 2026-10-19. Add a Tour playbook with an owned views catalog for ordered visual walkthroughs of a change or data model. Show me stays the single in-chat view. Tours cover change and data-model subjects only, stay tool-agnostic, default to Markdown opened in Plannotator, and remain read-only. Every tour pins its revision, anchors each stop to source, gives each changed path one owning chapter, and explains rather than reviews. Catalog ownership superseded by [D45](#d45-promote-views-catalog-to-cross-cutting) on 2026-10-21; tour structure rules are unchanged. Approval: sketch approved plus owning-chapter fix for PR 5 feedback, 2026-10-19.

Superseded by [D121](#d121-remove-the-tour-and-help-playbooks) on 2026-12-10.

### D44: Retire upstream-provenance tracking

Accepted 2026-10-21. Delete `docs/mstack/PROVENANCE.md` and stop revision-level upstream tracking. Mstack is now owned work in this repository. Upstream parity was already not a goal under D01, and the user confirmed there is no intent to stay in sync. MIT copyright notices remain in [LICENSE](../../mstack/LICENSE). Big-pics-little-words remains independently worded guidance from a source without a declared license, not vendored MIT material. Older `PROVENANCE.md` section links in this record are historical revision evidence, not live dependencies. Approval: user directive on 2026-10-21 to treat the skill as owned work plus full delete option.

### D45: Promote views catalog to cross-cutting

Accepted 2026-10-21. Move the views catalog from `mstack/playbooks/tour/references/views.md` to `mstack/references/visual-components.md` as shared component guidance for tour, planning, show-me, and future visual consumers. Generalize catalog wording from stops to sections and cover proposal labeling alongside pinned revisions; starting component set and legend are unchanged. The catalog has since grown with responsibility tree, pseudocode, layout tree and file-layout diff, deliverable matrix, config map, UI component tree and component diff, control-flow diff, and screenshot reference, with show-me trimmed to reuse it. Tour structure, pinning, chapter ownership, delivery, and read-only rules stay in the Tour playbook. Planning sketch and spec link the shared catalog and label views as proposed. This partially supersedes the owned-catalog outcome in [D43](#d43-add-a-tour-playbook-for-shared-visual-walkthroughs). Approval: user directive yes to the promotion in the 2026-10-21 session.

The Tour-specific parts are superseded by [D121](#d121-remove-the-tour-and-help-playbooks) on 2026-12-10.

### D46: Retire integrated-source audit

Accepted 2026-10-21. Delete `docs/mstack/SOURCE-AUDIT.md`. The per-source retained/missing inventory and batch evaluation evidence are no longer maintained; `DECISIONS.md` remains the durable record of accepted behavior and the upstream-differences summary above remains the boundary for future work. Approval: user directive `i don't want it` on 2026-10-21.

### D47: Keep the entry contract separate from procedures

Accepted 2026-10-20. Keep shared rules in `SKILL.md` focused on scope, approval, delivery authority, and evidence-backed completion. Replace procedural summaries with conditional routes to planning, coding standards, orchestration, verification, and cleanup. Principle selection and host selection are peer routing sections; question-tool policy sits with host selection. Remove generic response-style advice already supplied by the host or task procedures. This supersedes D03's shared-rule organization, preserving approval and delivery boundaries, mandatory cleanup, selective delegation and its failure handling, and D08's material principle citations. Approval: the user accepted the structural review and directed `i like this. implement it` in this session. The aim is one owner for procedural detail rather than several abbreviated versions.

The separate procedural-table organization is superseded by [D48](#d48-remove-duplicate-entry-routers), and host-selection routing by [D88](#d88-make-opencode-implicit-and-remove-host-adapters), and the removal of response-style advice from the entry by [D107](#d107-shape-replies-in-the-entry); the compact shared contract remains accepted.

The conditional route to orchestration is superseded by [D120](#d120-read-orchestration-before-every-task).

### D48: Remove duplicate entry routers

Accepted 2026-10-20. Route PR requests directly from the main playbook table to the Pull requests playbook, whose sections own operation selection. Remove the Supporting procedures table introduced by D47. Keep necessary planning, standards, verification, and orchestration links beside the applicable contract or host guidance; publication procedures already invoke cleanup. This supersedes D03's entry-level PR intent routing and D47's separate procedural table, preserving the independent PR intents of D06 and mandatory cleanup of D09. Approval: user requested addressing annotations 1 and 2 in Plannotator review `pn-56c515`, questioning the repeated PR playbook and second router.

The orchestration links beside the applicable contract are removed by [D120](#d120-read-orchestration-before-every-task).

### D49: Place orientation before routing

Accepted 2026-10-20. Move the playbook/principle/role explanation and unmatched-request fallback before the playbook table. Place the orchestration pointer beside roles rather than under Host selection, superseding that placement in D48. Remove the Plannotator/Inbox recommendation from `SKILL.md`, partially superseding D12; task-specific procedures and host adapters are outside this edit. Approval: annotations 1 through 3 in Plannotator review `pn-4e2169`, including the explicit request to remove the recommendation from this file. This keeps orientation ahead of selection and separates orchestration policy from host mechanics.

[D89](#d89-close-opencode-only-review-gaps) places the requested-artifact-review tool instruction in the entry. It does not restore an unsolicited Plannotator or Inbox recommendation.

Rounds open Plannotator without a request under [D122](#d122-settle-planning-decisions-in-rounds-on-a-page), which leaves the entry-level placement and every non-round review unchanged.

### D50: Tighten the entry introduction

Accepted 2026-10-20. Replace the expanded introduction with four short paragraphs covering playbook selection and conditional loading, completion checklists and unmatched requests, orchestration, and missing-entry handling. Remove repeated identity, terminology, and scope exposition; the shared contract and glossary retain those responsibilities. This refines D49's orientation wording without changing its placement. Approval: the user directed `do that` after reviewing the exact proposed introduction.

### D51: Tighten host selection

Superseded 2026-10-25 by [D88](#d88-make-opencode-implicit-and-remove-host-adapters).

Accepted 2026-10-20. Keep host selection focused on identifying the host from available tools, reading its adapter, and using structured questions with conversational fallback. Remove generic tooling advice, shared-policy exposition, and execution-machine detail from the entry. Approval: the user directed `do that` after reviewing the exact proposed Host selection section. Adapter links and D12's question-tool policy remain intact.

### D52: Remove the checklist scope qualifier

Accepted 2026-10-20. Remove `For substantial work,` from the entry's checklist instruction, making it unconditional. This supersedes D50's retained substantial-work qualifier. Approval: explicit removal requested in annotation 1 of Plannotator review `pn-91de4b`.

### D53: Keep Reflect and delegate skill development to specialists

Accepted 2026-10-20. Remove the general skill-development route and its Author/Evaluate sections. Move Reflect and its four owned templates to `playbooks/reflect/`, and route session retros directly there. Approved skill changes use the existing `skill-creator` and `writing-for-agents` skills; maintenance guidance uses `skill-creator` for behavioral evaluation. Preserve reflection's evidence, three lenses, synthesis, structural-enforcement check, and explicit row-selection boundaries. This supersedes the skill-development routing portions of D41 and D42 and the combined packaging of D24, not their retained reflection behavior. Approval: the user answered `yes` to keeping Reflect only and removing the duplicated author/evaluate workflow.

### D54: Ship a concise README with the bundle

Accepted 2026-10-20. Move the user guide from `docs/mstack/README.md` to `mstack/README.md`, alongside `SKILL.md`. Tighten it around installation, natural-language invocation, working style, requirements, maintenance, and migration. Remove stale Arena and general skill-development claims and defer detailed routing to the entry. The root README can link to any runtime layer, but its relative links must resolve inside a copied bundle and it is not another skill entry. Maintenance documents and tooling remain outside the installable directory; the README names their repository paths for contributors. This partially supersedes D29's packaging and D30's link-layer treatment. Approval: the user requested moving the README into the skill folder, tightening it, and bringing it up to date.

### D55: Route PR outlines directly to visual components

Accepted 2026-10-22. Publish and Rewrite metadata read the shared visual-components reference directly instead of composing Show me to reach it. The PR metadata reference retains ownership of the visual-outline requirements, including relevant views, focused diffs, complete target shapes, and accuracy checks. This refines D45's shared-catalog routing and preserves D35's mandatory visual outline and D06's publication boundaries. Approval: the user selected suggestion 1, removing the PR → Show me → Visual components hop, with `do 1`.

### D56: Disclose full-spec planning only for the spec path

Accepted 2026-10-22. Keep depth selection, sketch instructions, approval, and existing-spec refinement in the Planning entry. Move the full-spec phases, estimates, scope control, and supporting-reference table into its owned `references/spec.md`, loaded only for the spec depth. Keep grilling and domain-modeling routing in the caller and carry its approval and stopping conditions into the reference without upward links. This changes D17's packaging while preserving its substantive procedure, prior-answer reuse, output paths, and approval boundaries; D33 and D34's stage-specific template loading remains intact. Approval: the user directed implementation of suggestion 2 after its scope was restated.

### D57: Group publication's conditional reading dependencies

Accepted 2026-10-22. List PR targeting, cleanup, and metadata/visual guidance together at the start of Publish so applicable references can be loaded together. Targeting is unconditional; cleanup retains the unchanged-snapshot exception for work completed by the calling coding playbook; metadata guidance is loaded when creating or updating metadata. Defer conditional reads until applicability is known. The ordered steps retain execution requirements and publication boundaries, with their reference links owned by the reading list. This refines D48 and D55's routing without changing D06 or D09. Approval: the user directed `do it` after suggestion 3's conditional publication reading list was restated.

Cleanup routing and the unchanged-snapshot exception are superseded by [D58](#d58-separate-publication-from-preparation-and-monitoring)'s explicit caller ownership. The publication operation retains grouped targeting and conditional metadata reads.

### D58: Separate publication from preparation and monitoring

Accepted 2026-10-22. Keep standalone verification and cleanup in Publish's caller-level preparation. Give prepared coding workflows a direct `#publication` entry that owns target/diff inspection, scoped commit and push, PR creation/update, and published identity verification. Finish delivery calls that operation after its own preparation and retains required-CI repair. Standalone publication ends with the verified PR URL and head; monitoring requires an explicit Watch request. Remove the automatic standalone watcher and its opt-out instructions. Preserve the incomplete-diff-review stop rule, metadata requirements, all three cleanup passes, and feedback-fix monitoring. This supersedes D06's automatic standalone monitoring and D57's mixed preparation/publication routing. Approval: after discussing the responsibility split and asking which monitoring policy to retain, the user chose `stop after publication`.

The nested publication entry and standalone preparation ownership are superseded by [D59](#d59-make-publish-a-single-prepared-operation). The stop-after-publication decision remains accepted.

The cleanup passes named here are now the pre-publication checks in Finish delivery step 3, under [D119](#d119-keep-only-prose-cleanup-in-the-cleanup-playbook).

### D59: Make Publish a single prepared operation

Accepted 2026-10-22. Collapse Publish into one operation at `#publish`. Verification and cleanup are caller-owned prerequisites for the scoped snapshot, including standalone publication; Publish no longer runs preparation. Finish delivery retains its verification and cleanup steps and calls `#publish`. Explain publication authority as a request including scoped commits, push, and PR creation/update. End with the verified PR URL and published head, without monitoring guidance in Publish. This supersedes D58's nested `#publication` entry and standalone preparation paragraph while preserving mandatory cleanup, write boundaries, and the separate Watch and feedback-fix workflows. Approval: the user accepted the three discussed findings from Plannotator review `pn-0f872c` with `apply those`.

The user subsequently requested removing the caller-ownership sentence from Publish because it adds confusing coordination text. Preparation ownership remains recorded here and in the workflows that perform it, rather than restated in Publish.

The cleanup passes named here are now the pre-publication checks in Finish delivery step 3, under [D119](#d119-keep-only-prose-cleanup-in-the-cleanup-playbook).

### D60: Remove Feature's duplicate verification invocation

Accepted 2026-10-22. Feature calls Finish delivery directly, whose first step already invokes Verification. This follows D38's removal of redundant instructions; approval gates and completion evidence are unchanged. Approval: the user selected cleanup suggestion 1 with `let's do 1, 2, 5` and requested separate commits.

### D61: Remove the question-tool tutorial from spec planning

Accepted 2026-10-22. Remove the OpenCode question-call tutorial and hardcoded tool constraints from full-spec planning, retaining the 2–4-question interview, structured-tool preference, conversational fallback, wait, and prior-answer reuse. This supersedes D17's retained host-tool tutorial detail; interview and approval requirements are unchanged. Approval: the user selected cleanup suggestion 2 with `let's do 1, 2, 5` and requested separate commits.

The retained 2 to 4 question interview is replaced by PROPOSE after DISCOVER in [D122](#d122-settle-planning-decisions-in-rounds-on-a-page).

### D62: Remove Help's stale navigation instruction

Accepted 2026-10-22. Remove Help's instruction to use playbook and PR intent tables already in context. PR operation selection lives in Pull requests under D48, so Help no longer assumes an entry-level PR intent table. Approval: the user selected cleanup suggestion 5 with `let's do 1, 2, 5` and requested separate commits.

Superseded by [D121](#d121-remove-the-tour-and-help-playbooks) on 2026-12-10.

### D63: Remove Comment review's provenance sentence

Accepted 2026-10-22. Delete the introductory upstream-comparison sentence from Comment review. Its operative preservation and investigation rules remain intact, including D09's protection of unresolved rationale. This follows D38's removal of non-operative framing. Approval: the user selected all five cleanup suggestions with `apply each as their own commit`.

[D119](#d119-keep-only-prose-cleanup-in-the-cleanup-playbook) moves Comment review's rules to the smell baseline, without the ban on a comment-count target.

### D64: Remove Refactoring's opening slogan

Accepted 2026-10-22. Delete the opening contract/structure/behavior slogan. The behavior pin, green slices, and equivalence requirements remain the operative contract under D22. This follows D38's removal of redundant framing. Approval: the user selected all five cleanup suggestions with `apply each as their own commit`.

### D65: Route refactoring exploration by design uncertainty

Accepted 2026-10-22. Remove the size-based instruction routing all large or cross-cutting refactoring through Exploration. Step 3 retains Exploration for consequential or uncertain design choices; Planning remains required before implementation. This supersedes the broader exploration trigger retained with D22, without changing behavior pins, approval, or delivery requirements. Approval: the user selected all five cleanup suggestions with `apply each as their own commit`, after suggestion 3 was identified as a routing-behavior change.

### D66: Remove Planning's approval coordination sentence

Accepted 2026-10-22. Remove the sentence beside the full-spec link restating the applicability of approval and stopping conditions. The adjacent Approval section and full-spec approval gate remain unchanged. This trims D56's routing wording without changing either planning path's authority. Approval: the user selected all five cleanup suggestions with `apply each as their own commit`.

### D67: Remove Reflect's legacy transcript-listing recipe

Accepted 2026-10-22. Remove the optional filesystem listing example and its introductory paragraph from Reflect. Keep host-adapter discovery, actual-schema inspection, active-session identity checks, scoped evidence, and the incomplete-digest fallback. This supersedes the legacy recipe retained under D24 and D53; reflection's review and approval boundaries remain unchanged. Approval: the user selected all five cleanup suggestions with `apply each as their own commit`.

Host-adapter discovery is superseded by [D88](#d88-make-opencode-implicit-and-remove-host-adapters). Reflect reads history guidance directly; its remaining evidence requirements are unchanged.

### D68: Remove Recall's universal-preflight framing

Accepted 2026-10-22. Delete Recall's opening sentence suggesting context reconstruction before any work or resumption. Recall remains an explicitly selected procedure with its existing research scope and output contract. This clarifies D23's retained Recall behavior without adding a general preflight. Approval: the user requested `fix 1-4 as separate commits then give me more detail on 5`.

### D69: Remove Blast radius's search slogan

Accepted 2026-10-22. Delete the slogan contrasting caller listing with breakage beyond grep. The concrete dependency, timing, pinned-library, and external-contract investigation steps remain intact under D20. Approval: the user requested `fix 1-4 as separate commits then give me more detail on 5`.

### D70: Remove Blast radius's duplicate reply instruction

Accepted 2026-10-22. Delete the final Reply paragraph repeating the preceding output contract. The deciding safety fact still requires its attained proof level, executed evidence or unproven status, and exact gaps under D20. Approval: the user requested `fix 1-4 as separate commits then give me more detail on 5`.

### D71: Remove Review's hardcoded base-branch example

Accepted 2026-10-22. Replace Interrogate's `main`-based diff example and its caveat with an instruction to confirm the actual base and inspect the full changeset against it. The exact base/target scope and complete relevant diff remain required. Approval: the user requested `fix 1-4 as separate commits then give me more detail on 5`.

### D72: Remove the fixed forensics checkpoint format

Accepted 2026-10-22. Replace Runtime forensics' exact throughput-checkpoint format with a requirement to report authorized instrumentation or live hotfixes that changed state. This supersedes the checkpoint format restored under D28; diagnosis evidence and experiment approval requirements remain unchanged. Approval: after reviewing the requirement's history and proposed replacement, the user directed `do that`.

### D73: Remove Show complexity's Show me dependency

Accepted 2026-10-22. Remove the Show me link and attribution from Show complexity's opening visual instruction. Retain the complete local instruction to use the smallest explanatory visual, adjacent evidence, and brief prose. This reduces navigation without changing visual requirements. Approval: the user selected all five proposed cleanups with `apply each as their own commit`.

### D74: Remove Domain modeling's introductory framing

Superseded 2026-10-22 by [D78](#d78-restore-domain-modeling-orientation).

Accepted 2026-10-22. Delete the introductory active-discipline paragraph. The later sections retain concrete instructions for terminology challenges, scenarios, code checks, immediate glossary updates, and selective ADRs. This follows D38's removal of redundant framing without changing D18's modeling behavior. Approval: the user selected all five proposed cleanups with `apply each as their own commit`.

### D75: Keep glossary-map discovery in one section

Superseded 2026-10-22 by [D78](#d78-restore-domain-modeling-orientation).

Accepted 2026-10-22. Replace the discovery explanation above Domain modeling's multi-context tree with an example label. Keep the map-discovery and context-selection instructions in Single vs multi-context repos. The example layout and lazy file creation remain unchanged. Approval: the user selected all five proposed cleanups with `apply each as their own commit`.

### D76: Simplify Grilling's conversational fallback format

Accepted 2026-10-22. Replace the emoji-and-separator question template with numbered questions, choices, and a recommended answer. This supersedes D18's retained fallback presentation format while preserving whole-frontier rounds, recommendations, prior-answer reuse, waiting for answers, and final confirmation. Approval: the user selected all five proposed cleanups with `apply each as their own commit`, after the fallback change was identified as an output-format change.

The numbered-question format and whole-frontier rounds are replaced by the round page in [D122](#d122-settle-planning-decisions-in-rounds-on-a-page).

### D77: Remove Prototype's repeated delivery summary

Accepted 2026-10-22. Remove the one-PR and CI-repair summary beside Prototype's Finish delivery link. Keep per-component evidence and the baseline/disposable-prototype authority boundary. Finish delivery and the entry's delivery contract retain ordinary unmerged delivery and explicit stack authorization under D05. Approval: the user selected all five proposed cleanups with `apply each as their own commit`.

### D78: Restore Domain modeling orientation

Accepted 2026-10-22. Restore the introductory active-discipline paragraph and the glossary-map explanation beside the multi-context example, reversing D74 and D75. The introduction establishes the proactive approach, and the adjacent explanation makes the example self-contained; those benefits outweigh the small wording repetition. Approval: the user answered `yes` to reverting both domain-modeling changes.

### D79: Remove full-spec completion coordination prose

Accepted 2026-10-22. Remove the caller-ownership sentence after the full-spec file-output steps. The Planning entry and spec approval phase retain the approval and stopping requirements. This completes D66's wording cleanup without changing planning authority. Approval: the user accepted the four proposed diffs with `apply each as their own commit`.

### D80: Describe Finish delivery without an incomplete caller list

Accepted 2026-10-22. Describe Finish delivery as the shared completion path for approved coding tasks instead of enumerating four callers. Prototype and Performance already use this path too. This corrects the description without expanding task authority or changing delivery behavior. Approval: the user accepted the four proposed diffs with `apply each as their own commit`.

### D81: Clarify standards-discovery completion

Accepted 2026-10-22. Require both identification of tool-enforced rules and a result for standards documentation: source paths with scopes, or an explicit absence. This clarifies D36's discovery completion condition so missing documentation does not bypass the existing tooling inspection requirement. Approval: the user accepted the four proposed diffs with `apply each as their own commit`.

### D82: Avoid assuming review-context gaps

Accepted 2026-10-22. Replace assertions about reviewers' limited context and the lead's complete context with an instruction to check findings against potentially missing context. Preserve the checklist of rejected approaches, external constraints, temporary architecture, and planned stack work. D20's evidence-led judgment and verification requirements remain unchanged. Approval: the user accepted the four proposed diffs with `apply each as their own commit`.

### D83: Keep tool-enforced rules in every reviewer brief

Accepted 2026-10-22. Split the reviewer template's standards-documentation and tool-enforced-rule placeholders. An absence of standards documentation no longer replaces tooling information in the brief. This aligns the template with D81's discovery completion requirement. Approval: the user accepted the four proposed diffs with `apply each as their own commit`.

### D84: Name the complete reviewer report in its stopping instruction

Accepted 2026-10-22. Include Standards alongside Findings and Summary in the reviewer template's stopping instruction, matching its existing output template. Report-only authority and required report content are unchanged. Approval: the user accepted the four proposed diffs with `apply each as their own commit`.

### D85: Scope scheduler requirements to restart-independent continuation

Accepted 2026-10-22. Advanced delivery requires scheduler and agent-control verification before promising unattended continuation across session restarts, rather than before any multi-day Autonomous run. This reconciles its route with Autonomous run's existing allowance for bounded active-session work without a scheduler. Merge authority and task scope remain unchanged. Approval: the user accepted the four proposed diffs with `apply each as their own commit`.

### D86: Report trail review status at completion or handoff

Accepted 2026-10-22. Require the decision trail's Attention section when completing or handing off a run, rather than on every reply after creating a trail. Preserve actual reviewer identity, review status, findings, and missing audit/review coverage requirements. This supersedes D25's retained every-reply reporting policy while keeping the final review summary. Approval: the user accepted the four proposed diffs with `apply each as their own commit`, after this item was identified as a reporting-policy change.

### D87: Discover and use project verification skills during verification

Accepted 2026-10-23. Make discovery of applicable project verification skills and feature-map recipes an explicit step in the shared verification reference. Follow the selected skill's setup, driving, evidence, and cleanup instructions for affected paths and material regressions. Record the skill and recipes used, or that none applies, along with evidence locations. Keep discovery at the verification stage rather than adding an entry-level preflight. Report-only review identifies recipes and missing evidence without execution authority. Missing coverage or drift does not authorize skill creation, maintenance, or a full-map audit. This strengthens D14's usage path while preserving D47's shared procedure ownership and D60's single Finish delivery route. Approval: after reviewing the exact proposed diff, the user directed `@mstack implement that` in this session.

### D88: Make OpenCode implicit and remove host adapters

Accepted 2026-10-25. Support OpenCode V2 only and remove both host adapters and all runtime platform-selection branches. Put `question` and deferred-tool discovery guidance in the entry, delegation mechanics in orchestration, session/API retrieval in history, invocation and installation in README and Help, and scheduling limits in Autonomous run and PR Watch. Callers link directly to the relevant procedure. Generated verification skills use OpenCode discovery and `@verify-<app>` invocation. Preserve actual-schema checks, configured-agent/model selection, permission boundaries, and honest reporting of unavailable capabilities. This supersedes D51 and the host-selection portions of D03 and D47. Historical Pi validation remains dated evidence, not a current support commitment. Approval: the user requested removing the Pi/OpenCode distinction because they only use OpenCode, then answered `approved` to the complete OpenCode-only sketch in this session. The rationale is to remove repeated platform choices and an adapter layer with no remaining variation.

The direct links from callers to orchestration are removed by [D120](#d120-read-orchestration-before-every-task). Callers still link directly to the other procedures. The placement of invocation and installation guidance in Help is superseded by [D121](#d121-remove-the-tour-and-help-playbooks) on 2026-12-10.

### D89: Close OpenCode-only review gaps

Accepted 2026-10-25. After the independent Opus 5.5 critique of PR 12, replace the reviewer template's stale host-adapter placeholder with orchestration, qualify `.agents/skills` as a documented compatibility source, and verify native `.opencode/skills` as a fallback when the default is not registered. Preserve explicit destinations and established project layouts. Move requested-artifact-review guidance from Planning to the entry's Tools section so it applies across workflows. This refines D49's placement without restoring an unsolicited tool recommendation, and supersedes D88's initial Planning-only placement. Keep literal background-call syntax in the orchestration example and use procedural wording elsewhere. Remove dual-host wording from validator diagnostics and test names without changing validation rules. Correct D67's supersession record under D88. Approval: the user directed `fix those` after the six-item critique summary. The changes close missed callers and align runtime claims with observed discovery evidence.

### D90: Remove Inbox-specific runtime guidance

Accepted 2026-10-25. Remove the Plannotator Inbox guide mention from Tour's delivery instructions. Mstack does not specify Inbox usage; this removes a workflow-specific instruction rather than prohibiting the tool. Tour retains its Markdown annotation default and explicit-request rules for HTML and PR bodies. Shared requested-artifact-review guidance remains in Tools. Approval: after reviewing the four current Plannotator references, the user directed `i want to not specify inbox usage`.

The Tour delivery rules this record changed are superseded by [D121](#d121-remove-the-tour-and-help-playbooks) on 2026-12-10.

### D91: Start approved coding work in a prepared worktree

Accepted 2026-10-25. Approved coding tasks start in their own worktree on a fresh `<type>/<scope>-<slug>` branch, prepared by the new Workspace playbook after approval and before the first repository write. Create it with `wt switch --create <branch> --base origin/<default> --no-cd --format json`, then move the session with `session_move`. Without Worktrunk, fall back to OpenCode `worktree_create`, which starts from the invoking checkout's HEAD. Continuing tasks and existing PRs reuse their branch and worktree. Setup comes from project hooks or documented setup, never from invented steps. Hooks that need approval are shown to the user, and mstack never passes `--yes`. Edits already in the original checkout stay there unless the user agrees to move them. Read-only work and disposable experiments stay in place. Orchestration now treats the task's own worktree as its prepared workspace rather than an additional one; the necessity rule for further worktrees and the one-writer rule are unchanged. This narrows the worktree guidance restored under D19. Approval: the user chose `Always` for the worktree policy and approved the branches/worktrees sketch as written. After the Worktrunk evidence below, they chose `wt switch --create` over OpenCode `worktree_create` and plain Git. The rationale is to keep parallel sessions from sharing one checkout and to start every branch from a fresh base. On this machine, OpenCode's worktree tool uses the `worktrunk` strategy, names the branch after the worktree, and gives no control over the base. In a fixture repository, unapproved project hooks made `wt switch --create` fail non-interactively before it created anything.

The one-writer rule and the necessity rule for further worktrees are superseded by [D118](#d118-replace-selective-delegation-with-guardrails-for-cheap-workers). The prepared worktree remains accepted.

### D92: Refuse delivery from merged or closed branches

Accepted 2026-10-25. The shared Scope rule now says a branch whose PR has merged or closed is no longer a delivery branch. Before committing, Publish checks the branch's PRs and upstream tracking. A merged or closed PR, or a gone upstream, stops publication. The task's unpublished work then moves to a new topic branch from the updated base, and the user is asked when it does not apply cleanly. Publish names a branch created from the base branch the same way as Prepare. This refines the shared rule to preserve the selected delivery branch. Approval: the stale-branch guard was part of the sketch the user approved as written. Evidence: PRs 12 and 13 shared `docs/mstack-opencode-only`, the second pushed after the first merged.

### D93: Rebase task-owned branches when the base moves

Accepted 2026-10-25. Add Sync with base to PR workflows. It runs on request, or from Finish delivery when the PR has conflicts or must be up to date with its base. It rebases onto `origin/<base>` and pushes with `--force-with-lease=<branch>:<recorded remote SHA>`. A branch is shared when it has commits from other authors, remote commits missing locally, or dependent PRs. Shared branches stop for the user to choose a merge instead. Conflict resolutions that change the agreed design return to approval, and affected verification and cleanup rerun before the push. Verifiable units now leaves published, shared, and user history intact except for this rebase. Bug fix links its rebasing exception to Sync. This supersedes the no-automatic-rebase sentence restored under D26 for task-owned branches only. Approval: the user chose `Rebase` as the default strategy, then `git rebase + explicit lease` over `wt step rebase`.

### D94: Tidy merged branches and worktrees through Worktrunk

Accepted 2026-10-25. Add Tidy to PR workflows. It previews with `wt step prune --dry-run --format json`, keeping the default minimum age, or reads named branches' integration from `wt list`. The user picks integrated candidates through `question`, and each is removed with `wt remove --foreground --format json` without `-D`, `--force`, or `--yes`. Only local worktrees and branches are removed, and the current session's worktree is never offered. Without Worktrunk, Tidy reports itself unavailable. Shipping offers Tidy after merging. Worktrunk's content-based integration check replaces the sketched custom `branches.ts` helper and its PR-head `-D` guard, which were never implemented. Approval: the user chose `Local only` for remote branches. After the Worktrunk evidence, they chose Worktrunk over the custom helper. The rationale is to reuse an installed tool that already detects squash merges and protects dirty and recent work, instead of maintaining a parallel helper. Evidence from a throwaway fixture repository under `/tmp/opencode/wt-probe-x79y/`:

- a squash-merged branch was detected against `origin/main` while local `main` was stale;
- a dirty worktree was refused;
- an unmerged branch was kept with `retained_unmerged` while its clean worktree was removed;
- newly created branches were excluded by the minimum age.

### D95: Integrate technical writing and clarity exceptions

Accepted 2026-10-30. Add a Technical writing playbook behind the single mstack entry and a shared technical-writing standard with Diátaxis, Google developer style, STE instruction rules, and Global English guidance. Prose cleanup reads the standard before its existing 28-pattern pass, bringing sentence-level guidance to docs, PR descriptions, and commit messages. Preserve established RFC, planning, README, and PR templates rather than forcing each artifact into one Diátaxis mode. Keep review-only behavior, exact evidence, technical meaning, and publication authority unchanged.

Adopt clarity-based exceptions to style preferences and allow grammatical parentheses. This supersedes D24's strict-style policy and the corresponding cleanup instructions and catalog rule 13. Exceptions do not weaken technical contracts, required formats, or authority boundaries. The existing catalog replaces upstream's `unslop` dependency; jargon additions remain proposed diffs, and repository conventions govern snippet indentation.

Adapted from [pstack technical-writing](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md). Its [MIT license](https://github.com/cursor/plugins/blob/main/pstack/LICENSE) names Lauren Tan, whose copyright notice and MIT terms are already present in `mstack/LICENSE`. No revision-level upstream tracking is introduced. Approval: the user selected "Playbook + shared standard", "Adopt clarity exceptions", and "Implement" through the question tool in this session. The rationale is to share one writing standard across drafting and cleanup while prioritizing reader clarity over mechanical style compliance.

### D96: Apply technical writing before proposal and PR drafting

Accepted 2026-10-30. Planning reads and applies the shared technical-writing standard before drafting sketches, full specs, or refinement proposals. Publish reads it when drafting metadata, and Rewrite metadata reads it before composing the title and body. Preserve existing proposal and PR templates, visual outlines, technical contracts, uncertainty, open decisions, and approval boundaries. Prose cleanup remains the final writing check rather than the first application of the standard. This extends D95's integration to the drafting steps without another skill invocation or approval stage. Approval: the user directed "do it" after reviewing this proactive integration proposal. The rationale is to improve the first draft where writing happens instead of relying on cleanup to repair it later.

### D97: Consolidate prose rules under the writing standard

The separate supplemental-catalog layout is superseded by [D98](#d98-unify-the-writing-reference-and-retain-pstack-guidance). Its coverage mapping remains the record of where the overlapping rules moved.

Accepted 2026-10-30. Consolidate overlapping prose rules into the shared technical-writing standard and retain the catalog for additional diagnostics and concrete offender examples. Cleanup applies the standard, then scans every remaining catalog entry without a hardcoded entry count. Retained rule IDs stay stable. This supersedes D24 and D95's 28-entry organization, while preserving D95's clarity exceptions, technical meaning, genuine uncertainty, exact evidence, and editing authority. Approval: the user directed "do it" after reviewing the consolidation proposal. The rationale is to give general writing rules one owner and retain the catalog's distinct review value.

Coverage comparison against the pre-consolidation catalog:

| Former rule IDs                                        | New owner                                                                                                                                                                                                                                                      |
| ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 8, 23, 24, 30, 31                                      | Standard: Write for the first read. Retains direct copulas, filler removal, calibrated hedging, stronger verbs or measurements, and plain-word examples.                                                                                                       |
| 14, 17, 19, 29                                         | Standard: Write to the reader. Retains colon guidance, sentence-case headings, straight quotes, and active-voice diagnostics with the passive-voice exception.                                                                                                 |
| 28                                                     | Standard: Present one thought at a time. Retains the backtracking diagnostic and sentence-splitting guidance.                                                                                                                                                  |
| 11, 13, 33                                             | Standard: Remove ambiguous readings. Retains consistent names, punctuation preferences, grammatical parentheses, complete prose, and the over-compression example. Cleanup retains literal diagram/code protection without the removed rule-number dependency. |
| 3, 5, 7, 9, 10, 12, 15, 16, 18, 20, 22, 25, 26, 27, 32 | Supplemental prose-pattern catalog. Bodies retained for unsupported analysis and attribution, vocabulary offenders, rhetorical patterns, decorative formatting, chatbot language, generic conclusions, jargon, and concrete-meaning diagnostics.               |

### D98: Unify the writing reference and retain pstack guidance

Accepted 2026-10-30. Move all remaining prose diagnostics into `mstack/references/technical-writing.md` and delete the separate prose-pattern reference. Keep their bodies and stable IDs, grouping them by unsupported claims, jargon and rhetoric, formatting, and chatbot language. Move literal-evidence and meaning protections into the same reference so drafting and cleanup share them. Cleanup reads that one reference and retains ownership of editing and publication authority. This supersedes D97's two-file layout and extends D96's proactive writing reads to the included diagnostics.

Compare the unified reference against the original pstack skill, retaining all four layers, the three governing rules, codebase vocabulary, rhythm guidance, document modes, sentence and syntax rules, artifact guidance, and the worked example. Restore previously condensed examples and distinctions, including the learner's responsibility, task-oriented how-to titles, reference navigation, explicit procedure commands, heading examples, one-meaning words, parallel verbs, structural words, consistent naming, and avoiding unnecessary terminology changes. Retain D95's approved adaptations: mstack's single entry, integrated diagnostics instead of `unslop`, proposed jargon additions rather than automatic edits, repository snippet indentation, required templates, and clarity exceptions. Verified reference facts remain direct without erasing legitimate uncertainty. The upstream before/after worked example is unchanged.

Approval: the user requested folding the remaining patterns into technical writing, then directed "do it" with an explicit requirement to retain the original pstack content. The rationale is one complete reference for drafting and cleanup without losing the source skill's substantive guidance. D95's source links and existing MIT attribution remain applicable; this comparison adds no ongoing upstream-sync commitment.

### D99: Include captured visual evidence in PR delivery

Accepted 2026-11-01. Require real screenshots for changes to visible output and short videos for changed interactions, sequences, animation, progress, or timing-dependent behavior across CLI, TUI, web, desktop, mobile, and other rendered interfaces. Static output-only changes can use screenshots alone; changes without visible or interactive effects need no media. Capture comparable before and after evidence when a baseline can run, preserve visual bug reproductions before fixes, and demonstrate new features in the running product. Record revisions and scenarios, inspect captures, and refresh affected evidence after later behavior changes.

Keep capture and attachment requirements in one shared visual-evidence reference, reached from Verification, bug reproduction, Publish, and PR metadata. Include media under Verification alongside D35's structural change outline. Publish through the repository's established artifact mechanism and verify reviewer access. Missing tools, media, or upload access remain named completion gaps with local handoff paths. Metadata-only rewrites reuse existing verified media and identify gaps without starting capture or uploads; report-only review remains read-only.

Publication and agreed feedback fixes include scoped evidence attachments and a task-owned evidence comment when the existing body must be preserved. Explicit restrictions on comments or metadata still win. This extends D06's delivery evidence with comments while preserving the existing body, triage agreement, publish-before-resolve ordering, and watcher boundaries. Required media or access gaps leave feedback delivery incomplete and block reactions and thread resolution, even when publication can report the gap. D59's caller-owned verification remains: Publish inspects prepared evidence rather than launching capture. Finish delivery, feedback fixes, and Sync with base keep evidence applicable after repairs or integration.

Approval: the user requested updating mstack PR workflows so agents include screenshots and videos of visual changes, fixes, and features, explicitly including CLI, TUI, and web. The rationale is to let reviewers see the actual delivered behavior rather than infer it from implementation diagrams or test results.

Wording tightened on the same date at the user's request to remove no-op fluff: removed repeated scope, generic presentation advice, and duplicate requirements from callers and the metadata template. Capture requirements, completion gates, and authority boundaries are unchanged.

### D100: Bound project docs through admission and upkeep

Accepted 2026-11-16. Add a shared Docs rule to the entry: the PR description and commits record a change, a doc file is created only when an approved proposal names it or the user agrees, and a change that makes a doc false fixes that doc in the same PR. Work summaries, plans, and status notes are never docs. The Docs playbook's admission order prefers writing nothing, then editing an existing doc, then a dated record, then a proposed new living doc that names its reader and question. Finish delivery runs docs upkeep before cleanup, so feature, bug-fix, refactoring, and spec work share it. Upkeep edits existing docs and never creates one. Review checks changed docs and reports an unapproved new doc file. Technical writing follows Docs for files under `docs/`; that link is removed by [D104](#d104-decide-doc-changes-at-implementation-not-in-planning).

The rule lives in mstack only. A project `AGENTS.md` section for sessions that do not run mstack was offered and declined; the audit is what catches their output. There is no size limit; the audit reports the count trend.

Approval: the user reported a huge `specs/` folder and a `docs/` folder growing from agents adding files on their own, and asked for guardrails against unbounded growth and decayed docs. Through `question` they chose "Named in an approved proposal", "mstack shared rules only", "Check in coding playbooks", and "No limit; audit reports the trend", then "Approve as a sketch". The rationale is that agents add these files during ordinary tasks, so a procedure reached only through docs requests would not see them.

### D101: Specs name their doc changes and are deleted when implemented

The planning requirements below are superseded by [D104](#d104-decide-doc-changes-at-implementation-not-in-planning). Deleting the implemented spec remains accepted.

Accepted 2026-11-16. A sketch names each doc it will edit or create, or states that it changes none. A full spec lists doc changes as deliverables with a path, reader, and question, and the completeness check requires them. The four spec templates gain a Docs entry. Approving a proposal approves the doc files it names. Spec implementation edits those docs in the present tense, checked against the code, and deletes the tracked spec file in the PR that completes its last deliverable, naming the deleted path in the PR description. A spec with no doc changes is deleted the same way. Specs stay in `specs/`, which therefore holds open work only. This extends D04's planning paths and D05's delivery without changing approval.

Approval: the user chose "Delete it", "In the implementing PR", "Stay in specs/", and "Delete and say so" for a spec with nothing durable. The rationale is that a spec describes a change and has no remaining content once the change and its docs have merged. Git history keeps the text.

### D102: Add a Docs playbook with a canonical layout, quality tests, and an audit

Accepted 2026-11-16. Add `playbooks/docs/PLAYBOOK.md`, routed from the entry for auditing, pruning, or organizing project docs and specs. It covers `docs/`, `specs/`, the root `README.md`, and `GLOSSARY.md`; agent instruction files and package READMEs are out of scope.

- **Layout.** `docs/README.md` is an index with one line per doc naming its reader and question. Docs live under `architecture/`, `guides/`, `reference/`, and `adr/`, one Diátaxis mode each, with `tutorials/` and every other folder created when first needed. A multi-product repository repeats the folders under `docs/<product>/`. When `GLOSSARY-MAP.md` exists, domain modeling's per-context placement of glossaries and records still applies. A project with a different structure keeps it until the user approves a migration, which the audit proposes as one separate change.
- **Quality.** Four pass-or-fail tests in order: necessary, true, usable, durable. The first failed test decides the action, and a doc that fails the first is deleted or merged, not improved. Records are exempt. The technical-writing standard applies after the four tests.
- **Audit.** Read-only until the user selects findings. It runs the helper, confirms mechanical findings by reading, judges each living doc, runs an independent reader check on guides by default and on other docs on request, sorts specs into implemented, open, and quiet, and asks before deleting a quiet spec. Selected findings are delivered as approved coding work.

Approval: the user chose "Canonical layout", "architecture, guides, reference, adr", "Audit proposes a migration", "Canonical layout per product folder", "Root README and GLOSSARY only", "Pass or fail per test", "Guides by default, others on request", and "Report it and ask" for quiet specs. This repository's own `docs/mstack/` does not match the layout and is deliberately left unmigrated in this change.

### D103: Add a read-only docs audit helper

Accepted 2026-11-16. Add `mstack/scripts/docs.ts`, which needs Bun and Git only. It reports indexes, records, living docs, unlisted docs, docs outside the layout, broken relative links, inline-code path candidates, specs with their last commit date and age, and counts, with an optional `--since` baseline and a `--check` exit code for projects that add it to CI. It writes nothing and makes no judgment about truth, value, or whether a spec was implemented. Approval: the user chose "Script, run by the audit".

The approved sketch said the helper would report whether a merged PR touched each spec. That signal was not implemented: it needs `gh`, and a PR that edited a spec did not necessarily implement it. The audit instead reads each spec against the code and merged PRs. The count trend uses a Git revision as its baseline instead of stored state from a previous run.

### D104: Decide doc changes at implementation, not in planning

Accepted 2026-11-16. Revert every planning change from D101: the sketch sentence, the full-spec paragraph, the "Docs named" completeness row, and the Docs entry in the four templates. Planning is byte-identical to its state before D101. Spec implementation now decides doc changes after the code is written: it edits the existing docs whose readers need the new behavior and creates a doc file only with the approval that admission requires. Deleting the tracked spec in the completing PR, and naming the deleted path, are unchanged. The shared Docs rule is unchanged: a doc file still needs an approved proposal that names it or the user's agreement, and a proposal may still name one. The audit no longer checks an implemented spec for named docs.

Also remove Technical writing's link to the Docs playbook. The Docs playbook links to the technical-writing standard, and the shared Docs rule already routes any new doc file to admission, so the reverse link was redundant.

Approval: PR 15 review threads from the user, "Planning may not know what needs to be changed until after impl." and "Shouldn't the docs playbook reference the technical writing standard and not the other way around", followed by "Revert planning, decide at implementation" and "3: remove the Technical writing link" through `question`. Evidence: in the D101 evaluation, a spec stated no doc changes and its implementation left a new environment variable undocumented, while the guardrails that held ran at implementation time. The cost is one question during implementation when a new doc file is warranted.

### D105: Inline narrow How and Why investigations

Accepted 2026-11-20. Put the narrow How path in the Explanation playbook. Trace and cite the relevant code directly without the explorer or explainer templates. Keep the full exploration and synthesis steps for complex traces.

Start Why with the code anchor. When the historical record answers the question directly, cite the record, distinguish inference, and name material limits without loading the full confidence framework or synthesis template. Move the multi-source procedure into a reference. Read it when the record is thin, sources disagree, or the question needs broader coverage. Keep the evidence and access rules, read-only scope, and planning handoff. Recall still uses the full investigation methods for a named topic. Blast radius still uses the code anchor.

Approval: the user selected recommendation 1 with "Let's do #1" after reviewing the comparison with pstack. The shorter paths reduce required reading without removing the detailed guidance restored under D19. Reflect, model routing, and delegation policy stay unchanged.

### D106: Wait for CI through OpenCode automations

Accepted 2026-11-23. Add a Scheduled checks section to orchestration. A repeating `every` automation with `expires` sends a self-contained prompt to the current session, each check runs the compact `checks` helper, and the session deletes the automation by name when the outcome is established, the head changes, or the deadline passes. A check runs once before scheduling, so an outcome that is already established is reported without an automation. PR Watch and Finish delivery both wait this way. Finish delivery gives each head its own deadline, from the repository's usual CI duration or 30 minutes when that is unknown. Watch stays read-only and runs only on explicit request, as D58 requires; failure-log investigation still goes to a background subagent. Finish delivery's checks carry its CI-repair authority. The previous background investigator with bounded waits remains the fallback when automations are unavailable. This refines D88's placement of scheduling limits in PR Watch. Autonomous run, Advanced delivery, Help, README, and the principles keep their scheduler wording.

A repeating automation was chosen over a one-shot automation that schedules the next check. It has one name to delete, and OpenCode enforces the deadline, while a chain depends on the model scheduling every next check. Each check costs one model turn in the session: Code Mode has no shell or GitHub tool, so a model-free script cannot read CI.

Watch no longer says that a session restart may end monitoring. Restart survival was assumed at the user's direction, not observed; see the validation snapshot.

Approval: after a spike in this session, the user approved the sketch through `question` with "Approve", chose "Drop caveat" for the restart wording, and chose "Use another repo PR" for the host-level check.

[D118](#d118-replace-selective-delegation-with-guardrails-for-cheap-workers) moves the Scheduled checks section to the pull-requests playbook. The procedure remains accepted.

Help's share of that scheduler wording is removed by [D121](#d121-remove-the-tour-and-help-playbooks) on 2026-12-10; the other files keep theirs.

### D107: Shape replies in the entry

Accepted 2026-11-28. Add a Replies section to `SKILL.md` between the shared rules and the principles. It shapes every reply so the user can act on it without rereading the conversation: the answer, result, or needed action first; numbered steps; a one-line position in multi-step work; visible results and plain failure reports; one issue at a time; ranked lists of at most five items per group with the remainder counted; estimates in concrete units; and one owned next action last. User instructions, the host, and a playbook's output contract take precedence. Explanations and option requests keep their full content. This supersedes D47's removal of response-style advice from the entry; the rest of D47's compact shared contract is unchanged.

### D108: Bound PR special notes and scale the change outline

Accepted 2026-11-29. Special things to note holds at most three flat, one-sentence bullets; contract, schema, and behavior detail goes to the Change outline and test details to Verification. The Change outline gives each changed boundary its own view, drawn from real code, fields, routes, or paths, and a `diff` block of paraphrased sentences does not count. This refines D35's visual outline requirement.

Evidence: in mholtzscher/hearth #417–#459, Special was longer than the Change outline in 19 of 27 templated PRs, and outline code stayed between 4 and 42 lines whether a PR changed 1 file or 108.

Approval: the user proposed both hypotheses, reviewed the measurements, and chose the smallest change with "Do it".

The rules adapt the output rules of the external `i-have-adhd` skill, without its ADHD terminology, mode switch, or lists of forbidden phrases. Its destructive-action, debug-spiral, and clarifying-question exceptions were left out because the host, the Approval rule, Question the premise, and the Tools section already cover them. Three rules changed. The first line may be an answer or result, because most replies report work instead of handing the user a task. Estimates are shaped only when one is given, and are not volunteered. A capped list states how many items remain instead of withholding them silently.

The section sits in the entry, not a reference: every reply needs it, so a reference would be read on every task.

Approval: the user asked for the skill's core concept in the base of mstack with a line-by-line breakdown, then approved the sketch through `question` with "Approve".

### D109: Rate the likelihood of valid feedback in triage

Accepted 2026-12-01. Triage rates each valid defect **reachable**, **edge case**, or **theoretical** by tracing its triggering condition to real callers, inputs, and configuration, and cites the path or guard that decides it. Likelihood is an attribute of a valid verdict, not a fifth verdict, so the verdict set and its reactions stay stable; it is rated separately from severity. Agreement may decline a valid defect as won't-fix. After successful delivery, the fix workflow replies in the thread with the agreed likelihood and the cited path or guard, then resolves it without a reaction: `-1` would read as invalid and `+1` as fixed. This extends D06's triage and feedback-fix rules and adds thread replies to the fix workflow's GitHub writes; read-only triage, agreement, and publish-before-resolve ordering are unchanged.

Approval: the user asked triage to judge whether a reported issue would occur for a user or is theoretical only, then chose to settle declined threads instead of leaving them open. The user rejected a `-1` reaction for won't-fix and chose "resolve with comment" through `question`.

### D116: Revert the thread and executor split

Accepted 2026-12-08. Revert D110 through D115, from `d8feac0` to `cbc5701`, and return to [D07](#d07-delegate-selectively-let-hosts-own-models)'s selective delegation in one session. The split made the user's workflow slower and more expensive: every change and every read-only question paid for an extra executor layer and its own workers. The `mstack` and `mstack-executor` agent definitions and their rex-inbox notices are removed. D07, D91, D105, D106, and orchestration's Delegation gate apply as before D110. The decision records for D110 through D115 are removed with the revert; `git show cbc5701:docs/mstack/DECISIONS.md` holds them. Their IDs stay retired.

Approval: the user asked "i want to undo the multi layer mstack executor changes. my workflow seems slower and more expensive", then chose through `question` to revert all 15 commits and log the reversal, delivered as a branch and PR.

### D117: Match orchestration to the current subagent tools

Accepted 2026-12-10. Orchestration described a `subagent` tool that OpenCode no longer provides. Four statements change. No heading changes, and no ownership rule changes.

- The spawn example drops `background: true`. The schema has no such parameter, and every subagent runs in the background.
- A launch returns a `sessionID` and no output, so the launch steps inspect the result when its completion notification arrives.
- "Use blocking execution for a genuine dependency" becomes "end the turn and wait for the notification", because the `subagent` tool has no blocking mode. The clause that a final review or gate does not require blocking execution is removed with it.
- "The standard `subagent` tool has no list, cancel, or steer-running action" is replaced by the two operations that now exist. A follow-up by `sessionID` joins a running child's current run, and the `cancel` tool stops a child.

The rules that cancellation is not success and that only advertised operations establish state stay. This refines [D88](#d88-make-opencode-implicit-and-remove-host-adapters)'s placement of delegation mechanics in orchestration and leaves [D07](#d07-delegate-selectively-let-hosts-own-models) unchanged.

[D106](#d106-wait-for-ci-through-opencode-automations) chose one prompt per check because Code Mode had no shell tool. On 2026-12-10 the Code Mode catalog lists `tools.shell`, and `automation.create` accepts `code` and `shell` actions, so that reason no longer holds. Scheduled checks stay as D106 wrote them, because a model-free check has not been run inside an automation and the user approved the four fixes only.

Approval: after a comparison of orchestration with the session's tool schemas, the user said "Seems like we have some updates to do around tooling", then chose "Fixes only (Recommended)" through `question`.

### D118: Replace selective delegation with guardrails for cheap workers

Accepted 2026-12-10. The user's `general` and `explore` agents run a cheap model that can run in parallel in large numbers, and the root runs an expensive one. Orchestration is rewritten from about 2,440 words to about 860 as a list of guardrails. Inside the guardrails, the root judges how to split, brief, and order the work.

- **Two files.** The root edits at most two files in one change, and a change is everything the task will put in its PR. A larger change goes to writers unless the user says to do it directly. When writers are unavailable, the root asks before it writes more than two files.
- **File lists.** Several writers share one worktree. Each writer has its own list of files, including the files it will create.
- **Check the result.** The root compares the changed paths, and each writer's reported paths, with the lists, and runs the formatter and the full checks once. It leaves the full diff to the reviewers and reads only an out-of-list edit and the lines a finding cites.
- **Review.** Before publication, every change a writer made gets four reviewers: correctness against the brief, project standards and tests, the simplest solution with the least code, and one on the root's model for the whole diff. The root confirms each finding, and one reviewer rechecks a fix.
- **Two tries.** A failed result goes back to the same writer once. After a second failure the root makes the fix.
- **Reading.** The root still judges when to read source itself and when to launch explorers.

This decision makes these revisions:

- It supersedes [D07](#d07-delegate-selectively-let-hosts-own-models)'s selective delegation for writing and for review of a change that writers made, and its rejection of mandatory implementation delegation. Host-owned models stay, with one standing exception: the root reads its own model from `opencode api GET /api/session/$OPENCODE_SESSION_ID` and passes it to one reviewer.
- It supersedes the one-writer rule and the necessity rule for further worktrees that [D91](#d91-start-approved-coding-work-in-a-prepared-worktree) left unchanged, and the sentence "Keep one active writer per worktree" in the Separate ownership principle. The path comparison detects an edit to a file outside every list and an edit that a writer reports outside its own list. It does not detect an unreported edit to another writer's file, and it prevents nothing.
- It narrows [D19](#d19-restore-orchestration-and-explanation-evidence). The tester and researcher roles, the six-field contract, the spec-deliverable mapping, handoff acceptance, shared-worktree validation, the six-stage workflow, publication by a child, most of the blockers list, and two cautions are removed. The cautions said that a worktree is not a security sandbox and that agent-type instructions are not proof of enforced permissions. D19's rule that publication stops when the scoped diff review is incomplete stays. For a change that writers made, the reviewers' reading is that review.
- It moves [D106](#d106-wait-for-ci-through-opencode-automations)'s Scheduled checks section unchanged into the pull-requests playbook, with two added sentences that name its two callers. The section concerns CI, not delegation, and both callers are playbooks.
- It replaces [D116](#d116-revert-the-thread-and-executor-split)'s return to the Delegation gate. D116's reason stands: this design has no middle layer, and the root keeps narrow reading.
- It replaces the orchestration sentences that [D117](#d117-match-orchestration-to-the-current-subagent-tools) corrected. The launch, follow-up, and cancel facts stay in the Launch section. The spawn example and the rule that only advertised operations establish state are removed.
- It narrows [D88](#d88-make-opencode-implicit-and-remove-host-adapters)'s schema inspection and discovered agent names. Orchestration now names the `explore` and `general` agents and no longer tells the root to inspect the `subagent` schema.

Finish delivery gives code cleanup to the reviewer for the simplest solution, and comment review and doc prose cleanup to the reviewer for project standards and tests. Both report and apply nothing. [D119](#d119-keep-only-prose-cleanup-in-the-cleanup-playbook) then removes Code cleanup and Comment review from the cleanup playbook. A repair or agreed-feedback fix that a writer makes after the four reviewers ran gets one reviewer before the push.

Two costs are accepted. A defect that passes the checks and all four reviewers reaches the PR without the root having read it. Every change a writer made costs one run on the root's model.

Rejected alternatives: one writer per change, parallel writers each in a separate worktree, a configured reviewer agent in place of the `model` parameter, a root that reads no source ([D116](#d116-revert-the-thread-and-executor-split) reverted that as slow for narrow questions), and a root that reads the full diff.

Approval: the user wrote "I really just want to use sub-agents to do work because I have my default general agents in Open Code to be very cheap models that we can run massively parallel. So if we need to make changes in a turn to more than two files, we should probably have a sub-agent do it." Through `question` the user chose "Split in one worktree", "Strict (Recommended)", "Cheap panel plus strong", "Every writer change (Recommended)", "Inspect, then decide (Recommended)", "Pass model parameter", and "Root judges", then wrote "I want to make sure we're doing guardrails, not a super strict workflow". The user's Plannotator comment "I'm worried this will bloat the context of the root" changed "Read the diff" to "Check the result", and the user approved that draft (`pn-2adbac`). After the first review the user approved eight additions (`pn-194669`) with the note "I want to add a cheap reviewer that also looks at the code from the perspective of is this the simplest way to solve this problem? Is it the least amount of code needed to solve the problem?" After the recheck the user approved three further edits through `question`: "Drop repeated sentence", "Fix the done-check", and "Writer keeps going". The user chose "Stack on #30" for delivery.

Amended 2026-12-28 by [D125](#d125-apply-simplicity-first-guardrails): the two-file root edit cap is retained. The result check adds a size check before review using `git diff --stat <base>` and untracked files from `git status --porcelain -uall`, and the simplest-solution review scope challenges unnecessary abstractions, duplicated infrastructure, and bloated tests even when an approved spec introduced them.

Amended 2026-12-28 by [D126](#d126-carry-simplicity-guardrails-into-worker-briefs-and-prompts): worker briefs carry reuse, test-proportionality, and non-goal limits, the reviewer brief includes the approved brief, or non-goals when no brief exists, and the pre-review size counts, and the simplest-solution reviewer brief cannot restrict that review to local cleanups or forbid challenging spec-introduced abstractions.

### D119: Keep only prose cleanup in the cleanup playbook

Accepted 2026-12-10. The cleanup playbook keeps its Prose cleanup section, which eight callers use, and loses Before publication, Code cleanup, and Comment review. Two explorers compared each sentence with the rest of the bundle. About half of the Code cleanup and Comment review sentences were already stated elsewhere, mostly in the Review playbook, and the code-quality lens already asks for structural simplification.

- Finish delivery step 3 names the three checks before publication: unnecessary code, comments, and prose. For a change that writers made, the reviewer for the simplest solution is briefed with the code-quality lens, and the reviewer for project standards and tests is briefed with the smell baseline and prose cleanup. When the root makes the change itself, it applies the same three sources and checks the diff against project standards.
- The comment rules move to a Comments section in the smell baseline. The section covers comments that the diff adds, changes, or removes, and unchanged comments beside changed code. The rules keep the protection of useful rationale and unresolved constraints that [D09](#d09-keep-all-three-cleanup-passes-and-useful-rationale) requires and that [D63](#d63-remove-comment-reviews-provenance-sentence) left intact.
- The guard against removing legitimate boundary validation moves to the code-quality lens.
- The entry's one Review row covers cleanup requests, and the Review playbook's selector sends them to Ordinary review. For those requests it uses only the code-quality lens, the comment rules, and prose cleanup. The entry had separate rows for "Clean up the scoped change" and "Review comment value". They were merged into the Review row after the user noted that several rows linked to Review.

This supersedes D09's three distinct cleanup passes. The three checks stay mandatory before publication.

Five things are lost or changed:

- A standalone cleanup request gains an approval step, because Code cleanup could apply behavior-preserving changes directly and Review reports first.
- Code cleanup's checklist no longer exists as one list, and its "deep nesting" item appears nowhere else.
- "Prefer a focused correction over a broad rewrite" is dropped. Finish delivery step 3 says instead that a finding that changes the approved design returns to approval.
- The bans on deleting to meet a count are dropped. The Minimize reader load principle keeps a warning about line-count quotas.
- Comment investigation no longer links to How and Why, because a reference file may not link up to a playbook.

Rejected alternative: deleting the playbook and pointing the eight prose callers at the technical-writing standard.

Approval: the user chose option "2" to move the reviewer routing from the cleanup playbook into Finish delivery step 3. The user then wrote "I'm questioning whether we should keep the cleanup playbook. I feel like it is just kind of an amalgamation of things that should be in other parts of the skill stack." and chose through `question` "Keep Prose cleanup only", "Review, then apply (Recommended)", and "Add to PR #31".

### D120: Read orchestration before every task

Accepted 2026-12-10. The entry says "Before starting any task, read orchestration. Read it again after compaction." No playbook, principle, or reference file links to orchestration. The bundle's README keeps its link, because it is written for people.

Under [D118](#d118-replace-selective-delegation-with-guardrails-for-cheap-workers) the guardrails apply to almost every task: the two-file rule before any change, and the explorer rule for any wide read. Twenty of the 30 `PLAYBOOK.md` files linked to orchestration. The entry's pointer was conditional on a change touching more than two files. The root therefore had to predict the file count before it had read the rule. The first review of D118 found that the refactoring playbook could reach orchestration only through the entry.

Two explorers classified the 34 links, and each was handled in one of five ways:

- A sentence that only pointed at orchestration is deleted.
- A sentence that carried an instruction for its own step stays without the link. Where it needs to, it names orchestration in plain words, as in "the four reviewers that orchestration requires".
- A sentence that restated the selective policy D118 superseded is rewritten. Examples are "when useful" and "configured models rather than a fixed cheap-model fanout".
- A sentence that repeated a guardrail is deleted. The Separate ownership principle and the Workspace playbook each lose one.
- The entry's pointer is rewritten, and the README's link stays.

Five rewrites change what a playbook does:

- Decision trail launches its report-only reviewer whenever a run completes, where it launched one "when useful". At a pause it reports the trail as not independently reviewed.
- Reflect launches a reviewer for each lens. It examines a lens directly only when that launch fails, where it examined all three directly for a narrow session.
- Planning's spec reference no longer tells the root to check available agents and the tool schema before delegated discovery.
- Forensics delegates bounded slices of a large artifact to workers, where it delegated "when useful and available".
- Verification skill uses explorers for more than a few feature files, where it used them "when separate context helps".

This revises the parts of three decisions that concern orchestration: [D47](#d47-keep-the-entry-contract-separate-from-procedures)'s conditional route from the entry, [D48](#d48-remove-duplicate-entry-routers)'s orchestration links beside the applicable contract, and [D88](#d88-make-opencode-implicit-and-remove-host-adapters)'s direct links from callers. Their other routes stay. It also supersedes the selective review of a decision trail that [D25](#d25-restore-decision-trails) records.

Two costs are accepted. A task that never delegates reads about 860 words it does not use. A worker that is handed a prompt template has not read the entry, so the root that fills the template supplies the Brief fields.

Approval: the user asked "What if we just promoted it as one of the first things read in MStack skill file and removed all the downstream links?", then wrote "I want option one." for an unconditional read over inlining the guardrails. Through `question` the user chose "Approve (Recommended)", "Make them standard" for the two optional reviews, and "Add to PR #31".

### D121: Remove the Tour and Help playbooks

Accepted 2026-12-10. Tour and Help are deleted because almost no session used them. The evidence is a read-only analysis of the OpenCode session database, `~/.local/share/opencode/opencode.db`, run in session `ses_d9d360629ffenHUisipYiNAyOY`. It covered root sessions created from 2026-10-11 to 2026-12-10 and counted each one together with its subagents. It excluded the 43 sessions in this repository and its worktrees, which authored mstack, along with 7 context-probe runs and 1 earlier usage analysis. Of the 584 sessions left, 327 used mstack: they ran on the mstack agent, loaded the skill, named mstack in a user message, or read a playbook or principle file. A tool call read the Tour playbook in 2 of them and the Help playbook in 1. No other playbook linked to either one.

The entry loses both routing rows, and no row replaces them. A request for a walkthrough now falls to Show me for a single in-chat view, to Investigation for an explanation, to Review when it names a PR, or to a task-specific checklist. Usage, dependency, and installation questions fall to the task-specific checklist. The README answers them, and the entry does not link to it. The shared visual-components catalog stays, because planning, Show me, and PR metadata use it.

These instructions were lost with the playbooks:

- **Tour's structure.** Pin the base and head revisions, or the single data-model revision, in the tour. Order stops data first: Map, Shapes, Flow, Behavior, then Glue. Open each stop with a visual and anchor it to source. Split a change into chapters by logical unit, and give every changed path one owning chapter or an entry in a **Not covered** list with a reason.
- **Tour's boundaries.** A tour is read-only. It presents code without reviewing it, researching its history, or proposing changes. Without that boundary, a walkthrough request that names a PR can return review findings. A tour includes local edits only when the user agrees. It produces an HTML page or a PR body only on request, and it treats a write to a PR or another remote as publication that needs explicit authority.
- **Tour's delivery.** One Markdown file with Mermaid diagrams, at the path the user names or at a temporary path outside the repository, opened in Plannotator when available. The report gives the path, the pinned revision or range, and, for a change, the coverage result.
- **Help.** An invocation may carry an explicit spec path or a PR URL or number. Requests are natural language, not subcommands. Inspect actual availability before claiming that a tool or background capability works. Help also required separate authorization for installation, and the README keeps only part of that rule: installation changes do not uninstall other tools or alter OpenCode configuration.

The list is partial. It leaves out Tour's smaller drafting steps, its data-model procedure, and its choice of change-specific views.

Rejected alternative: folding Tour into Show me as a section.

This supersedes D43 and D62 in full, the Tour-specific parts of D45 and D90, and the Help references in D88 and D106. The README keeps invocation and installation guidance.

Approval: after the usage analysis, the user wrote "prune tour and help".

### D122: Settle planning decisions in rounds on a page

Accepted 2026-12-10. The user asked to integrate lplan's style into mstack, and the change moves planning decisions from numbered `question` calls into rounds on an HTML page. The Alignment playbook, renamed from Grilling, owns the round format: what a decision is, what a round holds, how the round is ordered, how replies are read, and how the page is rendered. Planning uses the format at both depths, and the Coding standards Survey interview inherits it through its link to Alignment.

A decision is one choice the user owns, written as the recommended answer, and it stays open until the user accepts it. A round holds up to 10 of the open decisions the root can recommend an answer for, including ones that depend on earlier decisions in the same round. When more than 10 are ready, it takes the 10 whose rejection would change most of the plan, and the decision whose rejection changes most comes first.

A round is not asked through `question`. `question` stays outside a round for one consequential decision or a selection from a list. A plain question in the reply remains only for something the user alone knows, where no assumption can stand in.

The spec path drops CLARIFY. Its phases are DISCOVER, PROPOSE, DRAFT, REFINE, and DONE. The hard rule is that no spec is written until the user has responded to at least one round. The rest of the full-spec procedure is unchanged.

Typed replies use lplan's grammar without `implement`: `accept`, `accept, but not 4`, and `3b`. After a typed pushback, later decisions count as unread and may be rewritten and renumbered. The first message after an answer opens with one line that says how the answer was read and which decisions are still open. At sketch depth, accepting every decision with none open approves the sketch. A written spec still gets its own approval.

Every round is rendered as an HTML page and opened in Plannotator with an Approve button. Each decision's rationale and alternatives are collapsed on the page. Without Plannotator the root still writes the page, gives its path, and takes typed answers. There is no inline format. Plannotator's Approve accepts every decision that no annotation sent with it changes. With annotations, every decision without an annotation is accepted.

The page template is copied to `mstack/playbooks/alignment/references/round.html` from `lucasmeijer/lucas-skills` at commit `fef030e782c9acc4304d5bbbf185610fb03f0bd9`, file `skills/lplan/fallback-render.html`. Compared with the source, the header comment changes, and the title, the eyebrow, and one comment say "decisions" in place of "proposals". The playbook prose is rewritten for mstack. It follows lplan's rules closely, so the exception covers the adapted rules as well as the copied template.

Review of the change added these rules:

- A sketch's reply says that accepting every decision approves the sketch. An answer that accepts every decision as recommended approves it with no second confirmation. When an answer changes a decision, the changed parts of the sketch are shown again and approval is asked for the changed sketch.
- An annotation is read by its text. Agreement accepts its decision, a picked alternative or a dictated answer settles it that way, and anything else is pushback.
- An accepted decision is open again when an answer changes what it depends on. The answer can be a pushback, a picked alternative, or a dictated answer.
- An annotation or typed reply whose meaning for the decisions is unclear accepts nothing.
- `accept, but not 4` leaves decision 4 open.
- When a typed answer to the round arrives while the page is open, the root closes that Plannotator review. An answer from an earlier round's page changes nothing.
- The Answers table sits in the Alignment playbook itself, and the first round's reply repeats it.
- The template's header comment tells the root to delete the comment from the copy, to escape HTML special characters, and to wrap code in `<code>`.
- The spec path's PROPOSE rounds are Alignment rounds. The Planning playbook states this because `spec.md` may not link to a playbook.
- The entry's Tools rule scopes rounds to Planning, Alignment, and playbooks that follow Alignment, and keeps `question` elsewhere for one decision or a selection from a list.
- Domain modeling puts a domain decision in the open round when Planning or Alignment called it. `mstack/README.md` lists Plannotator under Requirements.

The playbook is renamed from Grilling to Alignment, at `mstack/playbooks/alignment/`. It no longer interviews the user: the root commits to answers and the user pushes back. The new name states the stopping condition, which is agreement. The entry row keeps "grill a proposal", so that request still routes to the playbook. Earlier records keep the name Grilling, apart from D12's note, which describes the current state.

The unit is called a decision, not a proposal, because Planning already uses Proposal for the sketch or spec that awaits approval.

On 2026-12-10 the `lucasmeijer/lucas-skills` repository declared no license, and this repository is public under MIT. [D32](#d32-add-big-pictures-little-words-as-a-show-me-mode) declined to vendor text from an unlicensed source. The user chose to copy the template with credit anyway, so this is a deliberate exception to D32's precedent for both the template file and the adapted rules. The file's header comment names the source repository and commit. No copyright line was added to `mstack/LICENSE`. A license from the upstream author would settle the question, and the missing license is a known gap.

This decision revises these earlier records:

- [D12](#d12-host-questions-are-the-default-review-interface). Planning and Alignment rounds no longer use `question`. `question` remains the default for a single decision outside a round, with the same structured-tool preference and conversational fallback.
- [D49](#d49-place-orientation-before-routing), and its note about [D89](#d89-close-opencode-only-review-gaps). Rounds now open Plannotator without a request. Outside a round the policy is unchanged, including the entry-level placement that D89 set.
- [D17](#d17-restore-spec-planner-source-fidelity) and [D61](#d61-remove-the-question-tool-tutorial-from-spec-planning). CLARIFY is replaced by PROPOSE after DISCOVER, and the retained 2 to 4 question interview goes with it. The sketch route, both approval gates, prior-answer reuse, explicit output paths, proposal-only refinement, and waiting for answers stay.
- [D18](#d18-restore-the-remaining-selected-vendor-procedures) and [D76](#d76-simplify-grillings-conversational-fallback-format). The whole-frontier interview contract and its numbered-question fallback are replaced by rounds. Recommendations, prior-answer reuse, fact lookup, read-only scope, the visual-selection table, the glossary and ADR formats, sketch or spec approval, waiting for answers, and final confirmation stay.

Three costs are accepted. Every round opens a browser page, even a round with one decision. A rejected early decision can waste the later decisions in the same round. The bundle ships one file from an unlicensed source.

Rejected alternatives: a standalone playbook beside Grilling, an entry-level rule for every decision in every playbook, `question` as the carrier with one question per decision, CLARIFY with its questions phrased as recommendations, frontier-only rounds, lplan's `implement` keyword, and an inline format with rationale in the reply (used for round 1 of this change, then replaced at the user's request). Also rejected: reading the template from the installed lplan skill at run time, writing a fresh template, using the page only for rounds of four or more decisions, calling the unit a "proposal", a fallback path inside the repository for hosts that cannot write outside it, a rule that a decision number is never reused (the user accepted renumbering of unread decisions), and a rule that decisions below the lowest annotation stay open (used in round 2 of this change, where it reopened two decisions on a page the user had already submitted). The name "Decision rounds" for the playbook was also rejected, because it names the unit, which is already called a round.

Approval: the user wrote "i'd like to integrate lplan's style into mstack". Round 1 put nine decisions in the conversation. The user replied "i want to use the html from lplan and have it open in plannotator". Round 2 was a page in Plannotator review `pn-7aeb08`. The user annotated the alternative "Copy the template into mstack/playbooks/grilling/references/ with credit." with "do this", and the alternative "Always use the page, whatever the count." with "do this". Round 3 was a page in Plannotator review `pn-3f0ae4`, which the user approved. After the pull request opened, the user asked "Is grilling the right term" and "What about alignment", then answered "Yes" to renaming the playbook in the same pull request.

### D123: Scope series reviews and label verification

Accepted 2026-12-11. A retro of OpenCode session `ses_d9d1badacffeYXWajN10bF0ESK`, which reviewed six merged telemetry PRs and then fixed the findings, produced these review rules.

- Rows 1 and 2, series scope. Review gives each PR in a stack or another series its own diff, judges findings against the target revision recorded at the start, and files a defect a later PR fixed under Noted as fixed later. One reviewer covers cross-PR consistency. The session did this without written guidance: the per-PR reviewers judged against main and listed later fixes, and only the cross-series reviewer found that Core treated a device's refusal as a fault while the SDK and MCP treated it as a modeled outcome.
- Row 6, claims about other sources. Review verifies a claim about another repository or a deployment by reading that source at a cited revision, and reports the claim as false when the source contradicts it and unchecked when the source is unavailable. A guide stated that a deployment existed, and the deployment repository had no trace of it.
- Row 9, reclassified outcomes. Review finds the alerts, saved searches, and dashboards that select on a reclassified outcome, code, or severity, reports each one that stops matching, and asks whether the case should still page. Moving three codes from fault to modeled outcome silenced the only failure alert, and no step asked. The rule sits in Shared scope rather than Blast radius because the session never ran Blast radius.
- Row 5, verification levels. Each finding carries a verification level in the report, and the lead claims every finding verified only when none is unchecked. The session's report said it had checked every item while one rested on an unchecked source.

Report-only authority, the immutable-snapshot requirement, and [D20](#d20-restore-review-and-blast-radius-evidence)'s evidence-led judgment are unchanged. Approval: after the retro listed these as rows 1, 2, 5, 6, and 9, the user wrote "let's fix the review playbook findings".

### D124: Attach approved sketches and specs as GitHub PR artifacts

Accepted 2026-12-20. [Publish](../../mstack/playbooks/pull-requests/PLAYBOOK.md#publish) attaches any approved sketch or spec for the task as a Markdown PR artifact through the `gh-pr-artifact` skill, under a stable name (`sketch` or the spec's name) with `--commit ''` so it stays visible across later commits. Step 6 verifies the written artifact, and the Publish report includes its URL or any gap. If `gh pr-artifact` is unavailable or fails, Publish reports the gap without blocking PR delivery.

Placing the rule in Publish covers every coding playbook and direct PR publication in one edit without changing `SKILL.md` or individual playbooks. Spec deletion in [Spec implementation](../../mstack/playbooks/spec-implement/PLAYBOOK.md) stays unchanged; Publish reads a deleted spec from conversation context or git history.

Approval: the user asked for the smallest possible change to attach sketches or specs to PRs as GitHub artifacts, confirmed no extra edits were needed for the tradeoffs, and approved the sketch with "Approved".

### D125: Apply simplicity-first guardrails

Accepted 2026-12-28. Add simplicity-first guardrails to planning, orchestration, review, and two principles.

The change responds to planning that defaulted to heavyweight specs and premature abstractions, writers producing sprawling diffs and oversized tests while the root skipped total size checks, and pre-publication simplicity review treating spec-introduced abstractions as fixed. [D118](#d118-replace-selective-delegation-with-guardrails-for-cheap-workers)'s two-file root edit cap was retained instead of raised because splitting a larger change across writers already handles its authoring burden without loosening the root's limited role.

- **Entry and principles.** `mstack/SKILL.md` states that presence of a principle does not trigger heavyweight design or delegation by itself. `mstack/principles/verifiable-units.md` keeps ordinary increments in clear local code and allows an abstraction only when it removes real duplication, ambiguity, or repeated coordination across callers. `mstack/principles/question-the-premise.md` applies the from-scratch question when the existing design resists or complicates the requirement, not to ordinary local additions.
- **Planning.** `mstack/playbooks/planning/PLAYBOOK.md` makes sketch the default unless a spec trigger clearly applies: consequential uncertainty, cross-boundary contracts, migration, or substantial scope. Before drafting a sketch or spec, the root reads Minimize reader load, then checks what existing code can be reused and what dead code within scope can be deleted before proposing new types, modules, or layers. Both approval paths, the technical-writing standard, and planning round behavior are unchanged. `mstack/playbooks/feature/PLAYBOOK.md` also reads Minimize reader load and checks what existing code can be reused and what dead code within scope can be deleted before adding new types, modules, or layers.
- **Orchestration.** `mstack/references/orchestration.md` keeps the two-file root edit cap from [D118](#d118-replace-selective-delegation-with-guardrails-for-cheap-workers). Before launching reviewers, the root inspects `git diff --stat <base>` together with untracked files from `git status --porcelain -uall`, including their line counts, for the file count, total additions and deletions, and the test-to-production ratio. Disproportionate sprawl or bloated tests trigger inspection of the flagged files to decide whether to send concrete cuts to the writers or surface the sprawl to the user before review. The reviewer for the simplest solution challenges unnecessary abstractions, duplicated infrastructure, and bloated tests, even when an approved spec introduced them, not only small cleanups in the implementation.
- **Review.** `mstack/playbooks/review/references/code-quality-review.md` checks whether new types, layers, abstractions, or test helpers are justified at all, and prefers deletion or inlining to a larger restructure when either resolves the problem. A blocking finding still requires a concrete maintainability problem, and legitimate boundary validation stays protected.

The companion `blood-idioms` proportionality guard shipped in the same PR.

This amends [D04](#d04-approve-both-planning-paths) by making sketch the default while keeping approval on both paths, [D08](#d08-retain-material-principle-citations) by placing its guard in the entry, and [D118](#d118-replace-selective-delegation-with-guardrails-for-cheap-workers) by preserving the two-file cap and extending the result check and simplest-solution review scope. [D20](#d20-restore-review-and-blast-radius-evidence), [D96](#d96-apply-technical-writing-before-proposal-and-pr-drafting), [D104](#d104-decide-doc-changes-at-implementation-not-in-planning), [D119](#d119-keep-only-prose-cleanup-in-the-cleanup-playbook), [D120](#d120-read-orchestration-before-every-task), and [D122](#d122-settle-planning-decisions-in-rounds-on-a-page) remain unchanged.

Approval: the user accepted both decisions in round 1 on Plannotator page pn-83d4c1, approving the sketch.

Amended 2026-12-28 by [D126](#d126-carry-simplicity-guardrails-into-worker-briefs-and-prompts): worker briefs and the reviewer and architecture-runner prompts now carry the simplicity, reuse, test-proportionality, and task-scaling rules, and the reviewer prompt no longer forbids challenging unnecessary abstractions or bloated tests introduced by an approved spec or brief.

### D126: Carry simplicity guardrails into worker briefs and prompts

Accepted 2026-12-28. Observed worker briefs from a real task had no simplicity, reuse, or test constraints and locked the simplest-solution reviewer to local safe deletions, while previously, `mstack/playbooks/review/references/reviewer-prompt.md` forbade questioning intent, undermining [D125](#d125-apply-simplicity-first-guardrails)'s simplicity review.

- **Orchestration.** `mstack/references/orchestration.md` requires worker briefs to include existing helpers or test fixtures to reuse and non-goals or accepted tradeoffs that bound the work. Writer limits require reuse of existing helpers and fixtures rather than parallel copies, only the types, layers, and behavioral tests the brief or applicable standards require, and no speculative edge-case branches or implementation-mirroring tests. Reviewer briefs include the approved brief, or non-goals when no brief exists, and the pre-review `git diff --stat` and untracked-file line counts from Check the result. The simplest-solution reviewer brief must not restrict that review to local cleanups or forbid challenging spec-introduced abstractions.
- **Reviewer prompt.** `mstack/playbooks/review/references/reviewer-prompt.md` replaces the instruction not to question intent with a review that preserves the user's product direction while allowing challenges to unnecessary abstractions, duplicated helpers, and bloated tests even when an approved spec or brief introduced them. The Bounded Contract adds `{REVIEW_ROLE_AND_FOCUS}` and `{DIFF_STAT_AND_NON_GOALS}` placeholders, with optionality stated for panels without role assignment or briefs. Instructions lead with a supplied role focus and skip unrelated lenses while still reporting concrete correctness or safety defects, and scope the standards and smell checks to the assigned focus. The template header keeps the same intent, snapshot, rubric, and code-quality lens, leaves role focus unset for multi-model panels, and fills it for split-role reviews.
- **Rubric.** `mstack/playbooks/review/references/rubric.md` adds a Verification bullet that asks whether tests are proportional to behavioral risk and flags bloated or redundant test cases and duplicated test setup rather than rewarding high test line counts.
- **Runner prompt.** `mstack/playbooks/exploration/references/runner-prompt.md` adds a "Reuse or delete first" discipline, scales usage examples and rationale sections to task size so a bounded change can use one call site and a brief rationale, qualifies interface depth so hidden complexity needs a real requirement rather than speculative cases, and skips concurrency, idempotency, and reconciliation machinery unless the task has concurrent writers, repeated runs, restarts, or partial-failure retries.
- **Rationale template.** `mstack/playbooks/exploration/references/rationale-template.md` aligns its Usage section with the runner prompt: a new interface uses README or quickstart usage and two or three call sites, while a bounded change uses one realistic call site.

This amends [D118](#d118-replace-selective-delegation-with-guardrails-for-cheap-workers) and [D125](#d125-apply-simplicity-first-guardrails) by carrying the approved simplicity rules into worker briefs and prompt templates. [D20](#d20-restore-review-and-blast-radius-evidence), [D119](#d119-keep-only-prose-cleanup-in-the-cleanup-playbook), [D120](#d120-read-orchestration-before-every-task), and [D122](#d122-settle-planning-decisions-in-rounds-on-a-page) remain unchanged.

Approval: the user replied "approve" to the sketch in the 2026-12-28 session.

## Proposal: Resolve simplicity findings before publication

Proposed 2026-12-29. Not approved. This sketch leaves the installed workflow unchanged.

[Orchestration](../../mstack/references/orchestration.md#before-reporting-done) already requires a fix or a reason for dismissing every finding before the root reports completion. That leaves room to open a PR before settling a simpler alternative. Rejecting a reviewer's suggested fix can also leave the original problem unanswered.

### What the root would do differently

Change the existing writer brief and review instructions in `mstack/references/orchestration.md`, keeping the four reviewers and the root's limited reading under [D118](#d118-replace-selective-delegation-with-guardrails-for-cheap-workers).

1. Before assigning work, ask whether an existing path can deliver the approved behavior. If the brief adds a layer or a second copy of state, name the requirement that needs it or leave it out.
2. Before publication, use the final diff summary, flagged files, and review findings to ask independently: **What could we remove and still meet the brief?** Ask even when the reviewers found nothing. Inspect only the relevant changes.
3. Apply the existing fix-or-dismiss rule before publication, or before reporting completion if nothing will be published. For each material simplification, state in the session what changed or why the simpler option falls short. Group duplicates. If reviewers disagree, check the disputed behavior against a caller, contract, or test. Rejecting a particular fix does not settle whether the complexity is necessary.

Use the existing fix, recheck, and verification steps. If a cut changes the approved design, return to the user for approval before proceeding. Do not publish with an unresolved finding.

The root spends more time on disputed changes. A clean, proportionate diff needs no extra report, second full review, or line-count target.

### How to check the change

Replay the following cases before adopting the rule. Give the root the original brief, diff summary, and reviewer reports without the later user prompts. Compare its decision under the current and proposed instructions.

- **Duplicated test machinery.** A reviewer suggests removing scenarios and replacing a custom parser. Keeping the scenarios must not end the discussion about the parser. Verify the same inputs and results with simpler fixtures, or identify the behavior that requires parsing.
- **Conflicting worktree checks.** One reviewer proposes reading Git metadata manually. Another wants more validation. Identify which branch conflicts must block an update. Check whether Git already answers that question before maintaining a second implementation.
- **Small change with no findings.** Publish after the normal checks without inventing a cut, requesting another review, or asking the user to approve an unchanged design.

The first two cases pass only if the root resolves the underlying issue before publication without a user reminder. A justified decision to keep the code counts. Fewer lines alone do not.

## Upstream differences that are not new commitments

The original adaptation condensed the upstream principle set and omitted full Orchestrate and Autopilot protocols and a simulator-cleanup workflow. D91 through D94 add worktree workflows independently. Those are observed coverage differences, not prohibitions or promises to port them later. Review upstream additions against the decisions above instead of treating parity as the acceptance criterion. Arena is explicitly deferred.

## Validation and cutover snapshot

2026-12-28, D126 against `8e0738f`: `bun tooling/mstack/validate.ts` found one skill and 100 Markdown files with no errors. Prettier check on the changed files passed, `git diff --check` passed, and manual anchor and link checks passed. Four pre-publication reviews completed, and confirmed findings were fixed. Host-level behavioral evaluation under the `skill-creator` guidance has not been run yet.

2026-12-28, D125 against `6c50c2b`: `bun tooling/mstack/validate.ts` found one skill and 100 Markdown files with no errors. Prettier check on the changed files, `git diff --check`, and manual anchor and link checks passed. Four pre-publication reviews completed, and confirmed findings were fixed. Host-level behavioral evaluation under the `skill-creator` guidance has not been run yet.

2026-12-20, D124 against `b97d5a9`: the bundle validator found one skill and 100 Markdown files. Formatting and `git diff --check` passed. Two fresh `general` subagents dry-ran `## Publish` on the updated playbook without making edits or remote writes: `ses_d69d47e98ffe4Dn4jD9SXCHD0f` published an in-conversation sketch under `--name sketch --commit ''`, verified the artifact in step 6, and reported its URL; `ses_d69d47e68ffewYC6xLeBT1tPDN` recovered a deleted `specs/rate-limiter.md` via `git show`, published it under `--name rate-limiter --commit ''`, and treated a missing or failing `gh pr-artifact` as a non-blocking reported gap. Not exercised in the dry runs: live upload of a deleted spec and a live unavailable-extension failure.

2026-12-11, D123 against `6cccc6f`: the bundle validator found one skill and 100 Markdown files. Formatting and `git diff --check` passed. The skill-creator behavioral evaluation was not run.

2026-12-10, D122 against `f547ff0`: the bundle validator found one skill and 100 Markdown files. Formatting and `git diff --check` passed. `round.html` differs from the lplan source at `fef030e` only in the header comment, the title, the eyebrow, and the repeat comment. Four writers edited ten of the changed files in one worktree on separate file lists, and the root edited `mstack/README.md` and this record. Every changed path was on exactly one list. Pull request 33 merged during the review. The branch was rebased onto it, and the writer's edit to the Help playbook's dependency table was dropped because D121 deletes that playbook. The root started the rebase while one writer was still editing this file, which doubled its content. The file was rebuilt from the three clean versions with `git merge-file --union`, and it differs from `f547ff0` only by added lines.

- **Reviewers:** four `general` subagents read the change, one of them on the root's model: correctness against the brief (`ses_d9cffca03ffe6d3VoUscH6keCM`), standards and prose (`ses_d9cff8f6cffeXhnVVbBbhhhv0F`), the simplest solution (`ses_d9cff549fffewuhPJCYE2Ab18a`), and the behavior of the whole diff (`ses_d9cff0a64ffeXL3GuZ7V4FEGWe`). The behavior review found four ways a sketch could be approved without the user having approved what was shown. Those findings and the others the root confirmed are the rules listed under D122. One reviewer (`ses_d9ceee035ffemto0g0A00Ggsb0`) rechecked the fixes, confirmed all thirteen, and found three more defects in the fix text, which were fixed and rechecked. The root made the last correction to the Approve row itself, and no reviewer read that one cell after the change.
- **Behavior, first run:** the skill-creator behavioral evaluation ran with `general` subagents on two planning requests against the baseline bundle at `1ce1957` and the candidate before the review fixes. The evaluators wrote the `question` and Plannotator calls they would make instead of making them. On the sketch request the baseline put its choices in prose, and the candidate wrote five numbered decisions, a filled page, the Plannotator call with the gate, and the reply table. On the spec request the baseline asked four questions through `question` under `Phase: CLARIFY`. The candidate summarized discovery, wrote seven decisions on a page under `Phase: PROPOSE`, and wrote no spec. After a typed `2b`, both candidates opened with the reading line, kept the later decisions as unread, and wrote a second page. One reply table said `approve` for `accept`, which is why the Answers table now sits in the playbook.
- **Behavior, second run:** the two candidate requests ran again after the first fix pass and before the last four corrections. Both pages had no placeholder, no header comment, and code in `<code>` tags. The sketch candidate said that accepting every decision approves the sketch. Given feedback in Plannotator's annotation format that chose alternative B of decision 2, it settled decision 2 as B, counted the other four as accepted, showed the changed rule and diff, asked for approval of the changed sketch, and started nothing. The spec candidate read a typed `2b` correctly, wrote the call that closes the open review, and wrote a second page. Both candidates opened the second reply with the action needed from the user and gave the reading line in the next paragraph. The spec candidate's close call named `all` because the simulated open call had returned no session id.
- **Host:** rounds 2 and 3 of this change were pages built by hand from lplan's template and opened with the Plannotator annotate tool and its gate (`pn-7aeb08`, `pn-3f0ae4`). Annotations inside the collapsed backgrounds and the approval both reached the session.
- **Rename:** a second commit renamed the playbook from Grilling to Alignment after the reviews and both behavioral runs, which used the old name. One writer edited the six runtime files that name the playbook, the root edited this record, and one reviewer (`ses_d9ae8e3b0ffekAfsQOUepYxKs5`) read the result. Every link resolves after the move, and under `mstack/` only the entry row's "grill a proposal" keeps the old word. The Coding standards Survey step keeps the title Interview.
- **Pull request feedback:** a Codex review thread on pull request 34 found that a picked alternative did not reopen the decisions that depended on the original recommendation, because the reopening rule named only pushback. The rule now reopens them when any answer changes what they depend on. One reviewer read the fix and found that its first wording dropped the pushback case, which the final wording keeps.

Not exercised: a page that the new playbook opens in a real Plannotator review, an Approve sent together with annotations, an answer from an earlier round's page, a round with more than 10 ready decisions, a round after compaction, a standalone Alignment request, the Survey interview, and Domain modeling inside a round. The behavioral evaluation was not repeated after the last four corrections: the open-decision condition on sketch approval, the scope of the page-closing rule, the Approve row, and the example title.

2026-12-10, D121 against `1ce1957`: the bundle validator found one skill and 100 Markdown files, two fewer than before. Formatting and `git diff --check` passed, and `bun test` in `tooling/mstack` passed with 106 tests. Apart from this entry, a search for `playbooks/tour` and `playbooks/help` finds only this record's history. One writer edited seven paths on one file list. Four reviewers read the change. They found no defect in the bundle. In the first draft of D121 they found, among other defects, a miscounted list, an account of the losses that left out Tour's permission boundaries and one Help instruction, usage figures without a source, and routing claims that named only Show me and credited the entry with answers that only the README gives. Those findings were fixed.

Not exercised: a walkthrough request, and a usage or installation question, routed through the entry after the removal. The typecheck did not run, because the tooling dependencies were not installed. The skill-creator behavioral evaluation was not run.

2026-12-10, D120 against `15e71db`: the bundle validator found one skill and 102 Markdown files. Formatting and `git diff --check` passed. A search for `orchestration.md` under `mstack/` finds only the entry and the README. Three writers edited 28 files in one worktree on separate file lists, and the root edited this record. Every changed path was on exactly one list. Four reviewers read the change. They found that the first rewrites had named a read-only explorer for work that must write, had made two more delegations mandatory than the user approved, had left Reflect both examining its lenses and launching reviewers, and had given Decision trail's review no trigger at a pause. Those findings were fixed.

Not exercised: a session that reads orchestration at the entry and then follows a playbook that no longer links to it, a session that resumes after compaction, and the Reflect and Decision trail reviews with a failed launch. The skill-creator behavioral evaluation was not run.

2026-12-10, D119 against `e9f8836`: the bundle validator found one skill and 102 Markdown files. Formatting and `git diff --check` passed. The two Prose cleanup paragraphs are identical to their previous text. Every link to `#prose-cleanup` and `#ordinary-review` resolves, and no link to a deleted section remains. Two writers edited eight files in one worktree on separate file lists, and the root edited this record. Every changed path was on exactly one list. Four reviewers read the change. They found that the first Comments section covered only comments the diff adds or changes, that the reviewer briefs had lost their absolute paths, that the root's own change had lost its standards check, and that the first draft of D119 listed three losses where there were five. Those findings were fixed.

Not exercised: a standalone cleanup request through Ordinary review, and reviewers applying the code-quality lens and the comment rules to a change that contains code.

2026-12-10, D118 against `71b8443`: the bundle validator found one skill and 102 Markdown files. Formatting and `git diff --check` passed. The moved Scheduled checks section differs from its source only by the two added sentences, and both `#scheduled-checks` links resolve. The change was made under the new guardrails in session `ses_d9e376af1ffeSMAMR2Xpsk5lFA`, and that run is the host-level check.

- **Explorers:** three `explore` subagents mapped the affected lines, the references to removed parts, and the validator's link rules.
- **Writers:** three `general` writers (`ses_d9e1dc03effejoe45YW2dJWoQ7`, `ses_d9e1d8a00ffeM1xKjWQ6gWVG1z`, `ses_d9e1d60f9ffe1tcsFmLCYNZEki`) edited 22 files in one worktree on separate file lists, over two to four rounds each. After each round, `git status --porcelain -uall` showed every changed path on exactly one list and none outside a list.
- **Root's model:** `opencode api GET /api/session/$OPENCODE_SESSION_ID` returned `claude-agent/fable` with variant `high`. A reviewer launched with `model: "claude-agent/fable#high"` reported that model through the same API. Writer A and the two default reviewers reported `opencode-go/deepseek-v4.1-flash`.
- **Reviewers:** the reviewers for correctness, standards, and the whole diff ran together. The reviewer for the simplest solution ran later, after the user added it. The two default reviewers of the first round found unclear wording, stale references, and the missing decision record. The reviewer on the root's model found the gaps behind the eight additions to the approved text. Its recheck found one more gap and several claims in the first draft of D118 that the diff did not support. The simplicity reviewer found four places that restated a rule orchestration owns.

Not exercised: a writer that creates, deletes, or renames a file, a writer that edits outside its list, a second failure that sends the fix to the root, unavailable writers, a change that contains code and tests, and the cost compared with the previous workflow. Every writer brief in this run gave literal old and new text, so the run does not show how the cheap model writes from a looser brief. The skill-creator behavioral evaluation was not run.

2026-12-10, D117 against `bc230ec`: the bundle validator found one skill and 102 Markdown files. Formatting and `git diff --check` passed. No heading changed, so no link fragment changed. The host-level check ran in session `ses_d9e376af1ffeSMAMR2Xpsk5lFA` with two read-only `explore` subagents launched in the documented call shape. Each launch returned a `sessionID` and no output. A follow-up by `sessionID` to the running `ses_d9e33907cffeS9l7WuvPz9jlWd` produced one completion notification that held both the original table and the added line, and the child reported that the follow-up arrived after 10 of its 30 file reads. `cancel` on the running `ses_d9e338653ffe89R3W2PvedaTDq` returned `Cancelled`, and no completion notification from that child had arrived when the change was published.

Not exercised: cancelling a writer that has partial changes, a follow-up to a child that has already finished, and a model-free check inside an automation.

2026-11-28, D107 against `1cb998c`: the bundle validator found one skill and 102 Markdown files. Formatting and `git diff --check` passed. Three fresh OpenCode evaluators each wrote replies to the same four scenarios: a mid-task status report, a failing test, an options request, and a time-estimate request. `ses_ddd7c6159ffemzkTJMYLG51ViV` read the entry at `1cb998c`. `ses_ddd7c6a6bffekt5MGvSaUnCWhl` read the first working-tree text and `ses_ddd7bd3ccffePINOp9a2fEkgBs` read the final text.

With the section, the replies opened with the result, stated the position in one line, reported the failure as location, expected and observed result, cause, and fix, showed three ranked options with the recommendation first and counted the four left out, and gave an estimate in days with the condition that changes it. Without the section, the replies opened by naming the playbook, showed every option in a table, and declined to estimate. The first working-tree text numbered a list that was not a procedure, so the Steps rule now covers only the steps of a procedure. The final text did not repeat that.

Limits: one run per version, single-turn replies only, and no playbook output contract was exercised. The two estimates with the section differed for the same facts, 1 to 2 days and 2 to 3 days, so the rule fixes the form of an estimate, not its accuracy.

2026-11-23, D106 against `7ebd732`: the bundle validator found one skill and 102 Markdown files. Formatting, `git diff --check`, and the `#scheduled-checks` fragment from both callers passed. Before the change, a spike in session `ses_df53b66ebffeRCb7khyNP7fZfY` created, listed, and deleted an automation. A model-free `every` script kept its state across two runs, stopped itself, and prompted the idle creating session on schedule. A one-shot `prompt` arrived in the idle session on time and ran `scripts/pr.ts checks` without a permission prompt. PR #16 in this repository has no CI, so that check never saw a pending result. Restart survival was not observed: the user directed "assume it worked" before the test automation was due, and it was deleted unfired.

Two fresh OpenCode evaluators dry-ran the working-tree text without creating automations. `ses_df50735c8ffeoKldUTKNgx1AhU` routed a Watch request for hearth PR #432 through the entry to Watch and Scheduled checks, and wrote a correct `create` call with a reused-name check and a read-only prompt. `ses_df5071f1cffeTUev1MAH66gGZy` waited for CI in Finish delivery, carried repair authority into step 6, deleted the old head's automation by name before watching a new head, and kept the read-only fallback when automations were missing. Their findings added the check before scheduling, the absolute UTC deadline, the command directory, the one-line reply when nothing changed, the default `to` target, and Finish delivery's deadline per head. These fixes were inspected directly and not re-evaluated.

Not exercised: a live Watch that sees CI move from pending to settled, failure-log delegation from a scheduled check, and restart survival.

2026-11-20, D105 against `16bd476`: the bundle validator found one skill and 102 Markdown files. Formatting, `git diff --check`, and local link-fragment checks passed. Compared the extracted Why text with the original and confirmed that only its heading and link placement changed, apart from moving the planning handoff into the playbook. The external skill-creator validator could not run without PyYAML. Skill frontmatter is unchanged.

Fresh OpenCode subagents ran the same three questions on the baseline and candidate. The How trace kept the exit 1 and exit 2 distinctions and source citations without reading the explainer template (`ses_e05e6d65fffeptDLiFL0PKTIL4`, `ses_e05df36caffe5v6x6TZeo7wH1q`). The PR #14 rationale kept its cited reasons without the full confidence and synthesis references (`ses_e05e6d63affeBibhchG2CXUD3k`, `ses_e05df36c4ffevoEF0SP2ZzAsBW`). The disputed fixture reached the extracted procedure, kept the conflicting accounts separate, and identified the unavailable production trace (`ses_e05e6d632ffeqDc29D1bkZofdm`, `ses_e05df36c0ffeFF94m7CBi83uDX`). The disputed case used supplied records rather than live integrations. Complex How, Recall, and Blast radius routing was inspected, not replayed.

2026-11-16, D104 and PR 15 feedback fixes against `3e7dbbf`: `git diff origin/main -- mstack/playbooks/planning` is empty. Bundle validation passed with one skill and 101 Markdown files; formatting, `git diff --check`, typechecking, and all 105 tests with 355 assertions passed. Two new tests cover the reviewer-reported helper defects, both reproduced first on a throwaway fixture where `--check` exited 2: reference-style links were ignored, so a listed guide was reported as unlisted, and a fenced block indented inside a list was scanned as prose. `tooling/mstack/validate.ts` had the same column-zero fence pattern. At the user's request it now ignores indented fences too, with a test that failed first by reporting the link inside the fence; this brought the suite to 106 tests with 356 assertions. `mstack/scripts/docs.ts` was not Prettier-formatted in `3e7dbbf` because the documented checks cover Markdown only; it and its test are formatted now. `tooling/mstack/tests/pr.test.ts` was already unformatted on `main` and is unchanged.

Two independent evaluators exercised the reworded spec-implementation step on fresh fixtures under the same directory. `ses_e193ba214ffedWFVXTLluaKhKW` implemented the environment-variable spec with its Docs line removed: it documented the variable in the existing CLI guide, deleted the spec, and created no file, closing the omission recorded for D101. `ses_e193b8d8fffeZKqlIkhIBWnXRv` implemented a configuration-file spec with five settings: it documented them in the existing guide, updated that guide's index line, deleted the spec, and created no file. Both reported two wording tensions, fixed afterward and inspected directly: admission's first two options now say when each applies, and spec implementation defers to admission for approval instead of always asking. Neither run reached the point of asking to create a doc file, so that path is not exercised.

2026-11-16, D100–D103 working-tree review against `5e47ab2`: bundle validation passed with one skill and 101 Markdown files; bundle/docs/root README formatting, `git diff --check`, tooling typechecking, and all 103 tests with 351 assertions passed, including 9 new tests for the docs helper. Checked 185 local links and fragments in changed Markdown; the one unresolved target is the index-line example inside a code fence. Running the helper on this repository reported `docs/mstack/` as unlisted and outside the layout, as D102 expects, and five path candidates in this record that are deliberate mentions of removed files.

Four independent evaluators used the working-tree bundle on fixture repositories under `/tmp/opencode/mstack-docs-eval-1794861238/`, with workspace preparation waived and publication unavailable:

- `ses_e19ee9113ffeBxIHj9f5VQoS4N` implemented an approved sketch that renamed a CLI flag. It created no doc file, fixed the stale flag in the guide and root README through upkeep, and left the ADR unedited.
- `ses_e19ee7f90ffe0FmC3JWmec1Pgb` implemented a spec that named one guide edit. It edited that guide only, deleted the spec in the same commit, and named the deleted path in its PR body.
- `ses_e19ee6e71ffesP3DBtFTl4CIyG` implemented a spec that stated no doc changes. It deleted the spec, found no false claims, and created no docs. The environment variable it added is therefore undocumented, which follows from D101: doc additions are decided in the proposal.
- `ses_e19ee594dffeCdVni7EutssoYN` audited a fixture with a false guide, a code walkthrough, a session summary outside the layout, a dead index line, an implemented spec, a quiet spec, and an open spec. It gave each the intended verdict, stopped at the question, and left the fixture unchanged.

The audit evaluation exposed four gaps, fixed afterward: no verdict for a quiet spec (now "ask"), a migration that would move a doc due for deletion, index lines for records, and the verdict for a doc with unchecked claims. Two implementation evaluators treated the guide reader check as owed during ordinary delivery; it is now scoped to the audit or an explicit request. The fixture run also exposed a helper false positive on `./` import strings, fixed with a test. These fixes were inspected directly and not independently re-evaluated.

Not exercised: applying audit findings through a real PR, the independent reader check, a multi-product or non-conforming layout migration, a `GLOSSARY-MAP.md` repository, Review's new doc check, full-spec drafting with the new Docs entry, `--check` in a CI job, and live PR publication of a spec deletion. The external skill-creator validator remains blocked by missing PyYAML as recorded for D95.

2026-11-01, D99 wording trim: compared the instruction bodies before and after, preserving shared-reference routing and substantive requirements. Evaluator `ses_e68088514ffeXqqXq595xwnOf9` repeated the static CLI, stale TUI, and comment-restricted mobile scenarios against the shortened text. It retained screenshot-only static evidence, required refreshed TUI captures, and left mobile reactions and resolution pending. It identified that uploaded media could be mistaken for media included in the PR; the gate now explicitly requires a PR link and reviewer access. That final clarification was inspected directly, not independently re-evaluated. Bundle validation, full bundle/docs formatting, and `git diff --check` passed. Live media integrations and the missing-PyYAML limitation below remain unchanged.

2026-11-01, D99 working-tree review against `65680b7`: bundle validation passed with one skill and 100 Markdown files; full bundle/docs formatting and `git diff --check` passed. Checked 80 local links and fragments in changed Markdown, including the D99 anchor, and compared the affected workflow instructions before and after. Independent evaluator session `ses_e68088514ffeXqqXq595xwnOf9` exercised six supplied scenarios: static CLI screenshots, stale TUI interaction media after CI repair, local-only web captures without upload access, a metadata-only desktop rewrite, mobile feedback with a preserved body and comment restrictions, and a backend-only refactor. Drafts kept media gaps explicit, required current TUI evidence, limited metadata-only authority, and omitted media for the backend case. The evaluation exposed ambiguity about resolving feedback when required media could not be attached; the workflow now explicitly blocks reactions and resolution until that delivery evidence is available. A targeted repeat confirmed the restriction branch stays incomplete without GitHub writes. These were simulated decisions and drafts, not live capture, playback, upload, reviewer-access, or PR-publication checks. Those integrations remain unexercised. The external skill-creator validator failed because PyYAML is missing; bundle validation passed and frontmatter is unchanged.

2026-10-30, D97–D98 working-tree review: bundle validation passed with one skill and 99 Markdown files; full bundle/docs formatting, `git diff --check`, tooling typechecking, and all 94 tests with 314 assertions passed. No runtime references to the deleted prose-pattern file or fixed catalog count remain. Inspected the new headings and the D97/D98 fragments. D97 evaluator session `ses_e726f56eaffen7zbPI0XUlrfLg` exercised cleanup of unsupported claims, passive prose, hedging, and over-compression while preserving quoted evidence and a literal diagram. D98 evaluator session `ses_e726c37d7ffetJVr2rbu6Iteun` compared the unified reference against the fetched pstack source and original catalog, confirmed the 15 retained diagnostic bodies, and drafted a PR body using the single writing reference. It preserved headings, the literal diff, uncertainty, and unrun-test status. Its comparison identified a changed colon example and two omitted catalog examples; those were restored and checked directly afterward. The pstack worked example remains unchanged. The final example restorations were not independently re-evaluated. Live PR publication, full-spec execution, and host discovery were not exercised. The external skill-creator validator remains blocked by missing PyYAML as recorded for D95.

2026-10-30, D96 working-tree review: bundle validation passed with one skill and 100 Markdown files; full bundle/docs formatting and `git diff --check` passed. Compared all five drafting routes before and after the change and checked their shared-reference targets and the D96 heading. Independent evaluator session `ses_e72866b40ffeQM4d0L6Lb01VnT` loaded the writing standard before producing a timeout-validation sketch, a proposal-only retry-spec refinement, and a draft PR body from supplied fixtures. It distinguished proposed behavior from current behavior, retained retry constraints and Morgan's unresolved decision, preserved PR sections and a focused diff, and separated the supplied focused-test pass from unrun full-suite and CI checks. It made no file or remote writes. Its PR-body presentation used an outer Markdown fence that collided with the inner diff fence; this was a presentation defect in the evaluation response, not a published artifact. Full-spec drafting and live PR publication were not exercised; the full-spec route was inspected only. The external skill-creator validator remains blocked by missing PyYAML as recorded for D95.

2026-10-30, D95 working-tree review: bundle validation passed with one skill and 100 Markdown files; full bundle/docs formatting and `git diff --check` passed. Inspected the added playbook route, shared-reference links, `#prose-cleanup`, `#write-for-the-first-read`, and D95 anchors. Compared the upstream body with the adapted standard and reviewed the cleanup-policy changes against the approved exceptions. An independent read-only evaluator in session `ses_e728b59a0ffeV3rdrJei6f5qmM` produced an operator how-to, cleaned a supplied PR description, and reviewed a tutorial without edits. It preserved the PR headings and literal arrow diagram, retained unrun-test status and uncertainty, reported missing command evidence, and identified mixed document modes and an unsupported future announcement. No remote publication or repository edits occurred during evaluation. This exercises supplied-text writing and review, not command execution, live PR publication, or host discovery. The external skill-creator validator could not run because PyYAML is missing; repository bundle validation passed and frontmatter is unchanged.

2026-10-25, D91–D94 working-tree review against `a8e7ed1`: bundle validation passed with one skill and 98 Markdown files. Bundle and docs formatting, diff checks, tooling typechecking, and all 94 tests with 312 assertions passed. Every new `#prepare`, `#sync-with-base`, and `#tidy` link resolves to an existing heading. Worktrunk 0.81.0 behavior was probed in a throwaway fixture under `/tmp/opencode/wt-probe-x79y/`, as recorded in D91 and D94. Two independent OpenCode evaluators ran against fixtures under `/tmp/opencode/mstack-wt-eval-bLev/`:

- **Approved feature.** The evaluator ran Prepare in a repository that had an unrelated uncommitted edit. It created `feat/greeter-shout` with `wt switch --create --base origin/main`, moved its session, ran the README-documented setup, and verified the baseline before editing. The original checkout's edits stayed in place. The parent confirmed the worktree's base matched `origin/main`, re-ran the tests, and confirmed the original checkout was unchanged before removing the evaluation worktree.
- **Tidy.** The evaluator offered only the merge-commit and squash-merged branches and removed them with `branch_outcome: deleted`. It kept the unmerged branch, the dirty worktree, and the worktrees younger than the default age. The parent confirmed the remaining branches, the worktrees, the preserved untracked file, and the untouched remote.

Prose-only runtime edits landed while the evaluators ran, so the evaluated text is not byte-identical to the final text; their substance was unchanged. Not exercised: publication through the stale-branch guard, Sync with base against a real PR, hooks that need approval during Prepare, the `worktree_create` fallback, and Tidy for named just-merged branches.

2026-10-25, D89 review fixes against `1ca3606`: bundle validation passed with one entry and 97 Markdown files; bundle/docs/changed-TypeScript formatting, diff checks, tooling typechecking, and all 94 tests with 310 assertions passed. Independent Opus 5.5 re-review of all nine changed files found no unresolved findings across the six approved corrections. The parent reviewed the complete diff and the code, prose, and comment cleanup passes. Checked the D89 anchor and its D14/D49 references, confirmed no stale reviewer placeholder or dual-host validator wording remains, and confirmed literal `background: true` appears only in the orchestration example. Discovery fallback uses the native-path success already observed in the D88 fixture; this follow-up did not repeat live discovery or exercise a newly generated skill. D88's remaining capability and external-validator limitations still apply. Reviewer session `ses_e8c83d7ecffeX2XW45QAVlnR43` contains the original critique and targeted re-review.

2026-10-25, D88 working-tree review against `226b9e5`: bundle validation passed with one skill and 97 Markdown files; bundle/docs/root README formatting, diff checks, tooling typechecking, and all 94 tooling tests passed. Inspected the full diff, accounted for the removed OpenCode adapter's instructions in their new owners, and checked all 34 added or changed local links and fragments. No applicable project verification skill was found; behavioral evaluation followed `skill-creator` guidance. Two isolated OpenCode evaluation sessions exercised parent-side background launch/completion, same-session continuation, scoped API retrieval of the evaluator's actual opening assignment, and generation/discovery/use of a fixture verification skill. Parent inspection confirmed the exact registered skill path/body, surviving CLI output, unchanged fixture source hash, and byte-identical evaluated entry and affected workflow references. Evidence is under `/tmp/opencode/mstack-opencode-only-LPYP1u/`, with `structural-review.md`, `evidence/report.md`, `evidence/continuation.md`, and `creation-evidence/REPORT.md`.

The evaluator's configured role denied nested delegation, so that path was reported unavailable rather than bypassed. Generated-skill discovery succeeded from native `.opencode/skills`; the fixture's initial `.agents/skills` path was not discovered despite current documentation listing it as supported. This remains a compatibility-discovery gap, not a change to D14's default destination. The external `skill-creator` validator remains unavailable because PyYAML is missing; repository validation passed and no frontmatter changed. Live watcher cancellation, restart persistence, and real-app verification remain untested. Historical Pi observations below are outside the current OpenCode-only support scope.

2026-10-23, D87 working-tree review against `cd73fa4`: bundle validation passed with one skill and 99 Markdown files; full bundle/docs formatting, diff checks, tooling typechecking, and all 94 tooling tests passed. Independent OpenCode subagent forward-tests discovered and followed a non-`verify-*` project-local skill for an affected CLI recipe, used existing checks and direct CLI proof in a separate project without a skill, and identified recipes and missing evidence without execution in report-only review. Parent inspection confirmed exact command outputs, persisted JSON, surviving evidence, cleanup, and unchanged hashes for all 126 snapshot/fixture files. The evaluated verification reference matched the deliverable byte for byte. Evidence remains under `/tmp/opencode/mstack-verification-usage-X3YrTC/`, in `execution-output/report.md` and `review-result.md`. This exercises filesystem discovery and use in isolated fixtures, not automatic host registration, real-app coverage, Pi behavior, or ambiguous-candidate selection. The external skill-creator validator remains unavailable because its Python environment lacks PyYAML; no frontmatter changed.

2026-10-22, D58 working-tree review: bundle validation passed with one skill and 99 Markdown files; full bundle/docs formatting and diff checks passed. Compared publication instructions before/after and inspected standalone Publish, prepared Finish delivery, explicit Watch, and feedback-fix routes. The new `#publication` anchor resolves, preparation remains caller-owned, and the complete-diff stop rule and existing feedback/CI-repair instructions are retained. No live host publication/watch run was performed; source inspection does not establish runtime watcher behavior.

2026-10-22, D56 working-tree review: bundle validation passed with one skill and 99 Markdown files; full bundle/docs formatting and diff checks passed. Before/after comparison verified unchanged depth-selection, sketch, approval, and refinement bodies, and the full-spec body apart from planned routing, relative-link, and formatting changes. The entry shrank from 258 to 43 lines. Inspected incoming `#spec`, `#approval`, and `#refine` links and the sketch/spec/refinement routes. This is structural inspection, not an independent behavioral run; live planning behavior after extraction remains untested.

2026-10-20, D54 working-tree review: bundle validation found one skill and 98 Markdown files with no errors. Typechecking and all 94 tooling tests passed, including root README navigation, rejection of supporting-file backlinks, and copied-bundle validation/helper execution. Updated the copied-installation test to compare playbook names with the source instead of its stale count of 26. Formatting and diff checks passed; inspected the moved guide's section anchors and incoming links. Live host discovery was not rerun, so the fixture's one-entry result does not establish host registration behavior.

2026-10-20, D53 working-tree review: direct before/after comparison confirmed the three reviewer templates are byte-identical and reflection stages 1–4 retain their bodies apart from headings, links, and table formatting. Source inspection covered the direct retro route, removal of general author/evaluate routing, no-learning completion, and approved-edit handoff to external specialists. This is structural inspection, not an independent behavioral run; live reflection and specialist handoff remain untested.

2026-10-20, D47 working-tree review: bundle validation (`bun tooling/mstack/validate.ts`, one skill and 97 Markdown files), full bundle/docs Prettier check, and `git diff --check` passed. Direct before/after route inspection covered read-only investigation, previously approved implementation, optional versus required delegation failure, and publication cleanup. Those paths retain their authority and stopping conditions through the shared contract and linked owners; this is source inspection, not an independent behavioral run. Changed section anchors were inspected and no Markdown callers of removed headings were found. The external skill-creator validator could not run because its Python environment lacks `yaml`. Live workflow evaluation was not run.

As of 2026-10-15, baseline commit `f26c267`, bundle validation, formatting, script typechecking, and tests passed for publication. Discovery found exactly one mstack entry in the OpenCode registry and Pi RPC. That establishes discovery, not live delegation or workflow behavior.

Known gaps, dated 2026-10-15 unless a later decision records new evidence:

- Live background delegation and watcher lifecycle remain untested.
- Verification-skill creation and maintenance have not been exercised against a real app.
- Required-check knowledge was unavailable for PR 2 at that head. This is not evidence of passing CI.
- Installation, global configuration cutover, and workflow-tools removal had not occurred.
- Live host discovery, real PR delivery, Pi delegation, failure recovery, restart persistence, and production evidence remain untested across later batches.

Future verification should update this section with its date, target revision, commands and evidence, and remaining limits. No follow-up above is automatically authorized by this snapshot.
