# Orchestration

The user's explicit instructions and repository rules govern the task. The selected playbook determines its permissions and stopping point; this reference does not start a new delivery workflow.

The root (lead) owns intent, the goal, architecture, task decomposition, integration, verification, and the final report. Subagents provide evidence and bounded execution; they do not own the overall direction.

## Thread and executor

When OpenCode advertises the `mstack-executor` agent, work splits across the **thread**, the root session the user talks to; the **executor**, an `mstack-executor` subagent of that root; and **workers**, the leaf agents the executor starts. Without that agent, and in any session that is itself a subagent, one session does the whole task under the rest of this reference.

### When to dispatch

The thread moves the work out so that its own context stays clean. The user's explicit choice wins, such as "do it here". Dispatch only from the root, because the executor's workers use the remaining subagent depth.

- **Every change goes to the executor.** An approved or agreed change to files, Git state, or a pull request is an executor contract, whatever its size and whichever playbook it comes from, alone or inside an Autonomous run. That includes implementation, cleanup, docs, standards, and skill edits, rebases, writing Arena or Swarm runs, publication, merging, stacks, and tidying. Whatever approval or agreement the playbook already requires stays in the thread. Evidence that needs new code, derived analysis files, or a stateful experiment is a contract too: the executor produces it in the approved or isolated target, reports, and stops.
- **The thread writes only** its checkpoint, notes, explanatory artifacts for the user, and any decision trail outside a dispatched run, all outside tracked files. The one exception is the proposal that planning is drafting or refining, which it leaves uncommitted.
- **Read-only digging goes to the executor too,** as a read-only contract, one dispatch per question: investigation, How, Why, exploration, forensics, performance measurement, standalone review, Interrogate, Blast radius, PR feedback triage, Inspect checks, Watch, and Recall. The executor reads directly when the question is narrow and starts its own workers when it is wide, and returns one reduced report with source pointers. The thread keeps that report. It reads mstack's instructions, its own records, the proposal it is drafting, the executor's reports, and Git and pull-request state. It reads no code, logs, or diffs itself, writes a proposal or an explanatory artifact from those reports, and sends a finding it doubts back to the same executor. Reviews stay report-only, and a multi-model panel still needs distinct models, named in the brief. A standalone Watch waits inside the executor's turn, in place of [scheduled checks](#scheduled-checks).

This section takes precedence over the [Delegation gate](#delegation-gate) and over any direction in the entry or a playbook to implement, write, publish, investigate, or read code, logs, or diffs directly. It makes the thread's dispatch required, and the executor's use of a writer for changes to tracked files required, whatever their size. The gate's root-only class does not apply to either. Under a read-only contract the executor applies the gate itself: it reads directly where the gate keeps work root-only and starts workers where separate context materially helps. Where the rest of this reference keeps implementation with the root or continues directly after a failed launch, a dispatched executor still hands the change to a writer, or asks the thread when it cannot start one.

### Ownership

| Thread                                                        | Executor                                                                                                        |
| ------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Intake, grilling, planning, and approval or agreement         | Each dispatched contract: a change from approval or agreement to completion, a read-only question to its report |
| Writing each brief and keeping the executor's reduced reports | Its own explorers, writers, testers, reviewers, and researchers                                                 |
| Explanation, every question and reply to the user, relaying   | Questions and one report to the thread                                                                          |
| The task checkpoint                                           | The contract's targets, decision trail, and run record                                                          |

During a dispatched run the executor is the lead that this reference calls the root, though it hands implementation to a writer; user dialogue and the approval gate stay with the thread. For a bug, the thread gets the diagnosis through a read-only contract and then gets the fix approved.

### Handoff brief

The executor starts without the conversation. Include:

- **Contract:** the playbook, the approved sketch or spec in full or as an absolute path, and the user's approval in their words; where the playbook needs no proposal, the request or agreed selection in their words. For PR feedback, the contract is the agreed verdicts with their evidence, thread and comment IDs, and PR identity; this brief, quoting the agreement, is the confirmed handoff that the fix procedure requires.
- **Target:** the repository's absolute path, base branch and revision, and any existing branch, worktree, and PR to continue; for files outside a repository, their paths. For a change contract, also this thread's own session ID (`OPENCODE_SESSION_ID` in the thread's shell), which the executor uses to move the thread into the worktree.
- **Acceptance:** done criteria and the exact check commands.
- **Authority:** yes or no for each of commit, push, PR, required-CI repair, review-thread writes, branch or worktree removal, and merge, plus the user's restrictions.
- **Context:** settled decisions, findings with source pointers (including any reproduction or measurement commands, revisions, and artifact paths), what is out of scope, and any models or review panel the user asked for.
- **Settled in advance:** whatever would otherwise stop the run, as far as a read-only report established it from the project's hook configuration and setup instructions: hooks needing approval, ignored files to copy, uncommitted files to carry into the worktree, and new doc files. The executor finds the rest and returns it as a question. For an uncommitted spec, say whether the executor commits its copy; that copy then becomes the progress record.
- **Long runs:** budget or deadline, and absolute paths for the run record and any decision trail.

A **read-only contract** is a shorter brief: the question and the decision it informs, the playbook when one applies, the target and revision (for a pull request, its identity and head; for a Watch, also the deadline), the words "no writes", and any context, models, or review panel. It carries no approval and no authority list, because read-only work needs no approval and permits no writes.

### Executor run

The executor treats the brief as its approved assignment and reuses that approval. A missing contract, approval, or authority is a question for the thread. A read-only contract needs no approval, so none is missing.

- Work in the prepared worktree or other approved target by absolute path and command working directory. This replaces the session move in workspace preparation for the executor's own session: it makes no move call for itself.
- Under a change contract, right after workspace preparation creates or reuses a worktree, move the thread into it with OpenCode `session.move`, passing the brief's thread session ID and the worktree's absolute path. Always pass the session ID: omitting it moves the executor instead of the thread. OpenCode moves the thread's sessions in the same directory along with it, the executor included, each at its next step boundary, so later workers start in the worktree. Keep absolute paths and command working directories anyway, and run nothing that depends on the new directory in the `execute` call that makes the move. Skip the move when the contract prepares no worktree or the brief carries no thread session ID. If the move fails, keep working by absolute path and quote the error in the report or question; the run does not stop for it.
- Under a read-only contract, skip workspace preparation, move no session, and read the target in place at the brief's revision. Change no tracked file, Git state, pull request, or external system. Existing checks, a reproduction, or a measurement may run when they change none of these. Read directly when the question is narrow. When it is wide, start workers and reconcile their findings into one report. When the answer needs new code, derived analysis files, or a stateful experiment, end with a question, because that evidence is a change contract. Where the procedure ends by asking the user for agreement or a selection, such as triage, put the findings in the report; the thread asks.
- Start workers as the executor's agent definition describes, in place of `subagent`. If a contract needs workers and they are unavailable, ask the thread; do not continue alone.
- Wait for required CI, and run any Watch the playbook starts or the brief asks for, inside the current turn, with a bounded shell loop over the `checks` helper, in place of [scheduled checks](#scheduled-checks). Run the loop inside a long-timeout `execute`. An automation needs the turn to end, which hands control back to the thread early.
- Merge, through Advanced delivery, and remove branches or worktrees only on the brief's authority. Return cleanup offers to the thread.
- Wherever a procedure asks the user, end the turn with a question.

End the turn only with a message whose first line is `complete`, `incomplete`, or `question`:

- A **report** (`complete` or `incomplete`) carries what the playbook requires, the worktree, branch, base, and head, whether the thread was moved and to which directory (or the move's error), anything still uncommitted or running, and the decision trail's Attention section when there is a trail.
- A **read-only report** carries the answer, the reduced findings with source pointers (paths and lines, commands with their results, revisions), what could not be checked, and the target and revision in place of the worktree and branch.
- A **question** states the decision, ranked options with a recommendation and what each changes, what is already done, and the worktree, branch, and head with whether the thread was moved and to which directory (or the move's error), or the target and revision under a read-only contract.

### Thread during a run

- Record the executor's `sessionID` in the task checkpoint when there is one, and always preserve it in compaction summaries.
- Leave the executor's worktree, branch, run record, and decision trail to the executor; checking Git and pull-request state is fine. Wait for its completion notification. A notification that starts with none of the three first-line words above means the run is still going: keep waiting.
- **Follow the worktree:** under a change contract the executor moves this session into its worktree, and its report or question says so. Confirm the working directory before running anything that depends on it, and keep absolute paths in the checkpoint and in every brief. If the report says the move failed, move yourself with `session.move`. Before dispatching Tidy or any contract whose authority includes removing that worktree, such as a merge's cleanup, move back to the main checkout with `session.move`: a session must not sit in a worktree that is removed, and Tidy never offers the current session's worktree. Your own move applies at your next step boundary, so confirm the directory in a later tool call, not in the `execute` that makes the move. Your executors in that directory move back with you. If the move back fails, do not authorise the removal, and report the error to the user.
- **Question:** answer from the conversation when the user already decided it; otherwise ask through `question`. A materially changed outcome goes through approval again. Send the answer to the same `sessionID`. The executor keeps its context; its earlier workers are closed.
- **Report:** confirm any claimed published head and required-check state read-only before relaying it. Send unmet criteria, and any finding you doubt, back to the same `sessionID`; do not check the source yourself.
- **Steer:** send a follow-up to the running `sessionID`. It arrives between the executor's tool calls, so it can wait for the current stage to finish.
- **Pause:** send a pause follow-up; the executor stops launching work and reports `incomplete`, with the state Pause lists in the report and in the run record when there is one. To stop it at once, use `tools.opencode.session.interrupt` when advertised. An interrupted run sends no report, so check the worktree's Git state and treat unfinished state as unknown.
- **Resume:** check the worktree and head, then continue the recorded `sessionID`. A replacement executor needs the full brief plus prior evidence, after the previous writer is confirmed stopped.
- **Later work** on a branch an executor owns, such as agreed feedback or a merge, preferably continues that executor with a new contract and authority.

### Records

- **Checkpoint (thread):** contract, approval when the contract needs one, executor `sessionID`, record paths, open question and answer, and last reported state.
- **Run record (executor, long runs):** playbook, completion checklist, worktree, branch, base and head, verification evidence, worker state, and next action. A read-only contract has one only on a long run, with its target and revision in place of the worktree and branch.
- **Decision trail:** the executor is its only writer from dispatch until it reports, and owns the audit and review. The thread passes the user's decisions in follow-ups for the executor to log.

For an Autonomous run, the thread settles the goal, completion predicate, budget, delivery target, decisions reserved for the user, and approval. The executor iterates within them and ends with a report or question.

## Delegation gate

Before substantive repository work, classify the task as root-only or delegated. Keep small, localized work root-only when separate context would not materially help; simply locating or reading a file does not require delegation.

Use selective delegation when separate context materially helps, including:

- there are two or more independent workstreams
- substantial repository exploration benefits from separate context
- implementation and verification benefit from separate context
- cross-component debugging or inspection has a bounded question that benefits from separate context
- external or version-specific facts need verification
- independent post-change review is materially useful
- the user explicitly asks for delegation, parallelism, agents, or subagents

For tightly coupled changes, keep the root as the active implementation writer and delegate independent review or verification after integration when useful. Multiple files alone do not justify splitting implementation. A separate context can be useful even when work is sequential. Before assigning a worker, identify useful independent work for the parent; if none exists, keep implementation with the root or yield immediately until the dependency is ready.

## Spawn policy

For delegated tasks, launch a real subagent before doing its assigned work. Describing delegation is not a substitute for launching an agent. Do not create agents solely to satisfy this rule for root-only tasks. If optional delegation is unavailable, use the disclosed fallback in [Blockers and failures](#blockers-and-failures).

Inspect the current `subagent` schema and advertised agents. Current tool schemas take precedence over examples. Models and actual agent names come from OpenCode configuration; mstack requires no model setup. A requested multi-model review needs real model diversity; if unavailable, report it rather than relabeling same-model roles as diverse.

```js
subagent({
  agent: "general",
  description: "Review cancellation behavior",
  prompt: "Bounded contract with absolute cwd, scope, evidence and constraints",
  background: true,
});
```

Use an available explorer for read-only discovery when suitable. Omit `model` to use the configured default. Use an exact discovered model ID only when the user requests a model or explicitly authorizes a diverse-model panel. Do not create configuration to make a missing role appear.

For each launch:

1. Choose an available configured agent matching the role below.
2. Prepare the role and bounded delegation contract as the child brief; do not assume the agent has the whole conversation.
3. Include the worktree's absolute path and base revision in the brief.
4. Launch with `subagent`; compose multi-step or parallel work as described below.
5. Retain the returned `sessionID` and output and inspect the result before integrating it or starting dependent work.

Keep one writer per cwd/worktree; give concurrent writers separate worktrees or genuinely isolated output targets. An approved coding task's own worktree is its prepared workspace, not an additional one. Do not create or switch to additional worktrees unless isolation is necessary; explain that need first. Do not assign competing fixes unless the root explicitly requests alternative approaches. Read-only reviewers may inspect the same immutable snapshot. Do not dispatch a replacement writer until the previous writer's state is known.

Use the available worktree tools or Git for isolated writers. A worktree is filesystem isolation, not a remote machine or a security sandbox.

The root owns publication unless a child is explicitly assigned delivery within the approved task. That child reports its exact branch/PR/head; other children do not independently publish duplicates. Both sketch and spec require approval before implementation; reuse already-given approval rather than restarting the interview. A child receives the bounded assignment, not a fresh top-level delivery workflow.

## Role selection

Logical roles belong in the child brief; choose actual agent names from the advertised agents rather than assuming the role names are installed.

| Logical role | Scope and constraints                                                                                                |
| ------------ | -------------------------------------------------------------------------------------------------------------------- |
| explorer     | Read-only mapping, tracing, and inspection. No file creation, edits, tests, or state-changing commands.              |
| worker       | Bounded implementation and fixes within assigned file ownership.                                                     |
| tester       | Reproduction, validation, and test-gap analysis; add or edit tests only when authorized by the contract.             |
| reviewer     | Independent diff review for validated correctness, security, regression, project-rule, and maintainability findings. |
| researcher   | Verify external facts and compatibility using available tools and authoritative sources; report access limitations.  |

Give reviewers the diff or comparison baseline. They report findings only: no edits, builds, dependency installation, commits, or posted comments. Expect their `Findings` and `Summary` report; missing tests or speculative risks alone are not bugs. Reviewers report validated defects with location, triggering condition, consequence, and correction; they do not silently expand the review.

Choose a suitable discovered agent for design advice beyond the reviewer's validated-diff scope. Agent-type instructions are not proof of enforced tool permissions. Check actual permissions before describing review as technically enforced read-only execution.

## Delegation contract

Give each agent a narrow task with:

- **Objective:** one concrete outcome
- **Scope:** exact files, module, subsystem, or question; use absolute paths, an absolute cwd, a base revision, and explicit owned paths
- **Context:** only the information needed to succeed, including necessary source pointers and agreed decisions
- **Constraints:** what must not change, including file ownership, read-only limits, and stopping conditions
- **Deliverable:** what to return or implement, with expected evidence and a concise handoff format
- **Acceptance criteria:** how success will be checked

Supply the applicable shared rules and assigned playbook instructions in the brief, plus absolute paths to relevant principles and supporting references. The child receives its governing context from the parent rather than reopening a higher-level workflow.

When an approved sketch or spec provides numbered deliverables, use them as the initial work breakdown. Each worker contract names the relevant deliverable IDs, owned paths, dependencies, and acceptance criteria. Preserve those references when splitting large deliverables into milestones or combining small deliverables that form one cohesive change; do not require one agent per deliverable. Keep a deliverable incomplete until all its assigned implementation and validation work is accepted.

Bound the amount of work, not just its directory. When an assignment combines several substantial behaviors with different verification needs, split it into coherent, independently checkable milestones. Identify shared interfaces and required helpers, generated consumers, and test infrastructure before assigning ownership. Give each dependency an owner; do not leave a worker to satisfy the goal through files it cannot change.

Example:

> **Role:** explorer.
>
> **Objective:** Identify where `POST /invoices` validates currency.
>
> **Scope:** Trace the invoice endpoint and its validation helpers and tests in `/worktrees/billing-api`.
>
> **Context:** Unsupported currencies are reportedly accepted; the root needs the current validation path before choosing a fix.
>
> **Constraints:** Read-only inspection. Do not edit files, run tests, or use state-changing commands.
>
> **Deliverable:** Return the handler-to-validation call path, absolute file paths and symbol references, and relevant existing test cases.
>
> **Acceptance criteria:** Cite source evidence for where unsupported currencies are rejected, or show the traced path if no rejection exists. Identify existing test coverage or explicitly report that none was found.

Ask for concise conclusions, changed paths, file and symbol references, commands run with actual results, and evidence for each acceptance criterion—not entire files or raw logs when a summary suffices. Worker handoffs should explicitly identify unmet criteria, deviations, unresolved issues, out-of-scope dependencies, and checks not run, or state that none remain.

## Handoff acceptance

Before starting dependent work, the root compares each worker's result and relevant diff against its acceptance criteria. Inspect the diff yourself. A completed agent or green tests do not establish acceptance when the handoff describes an omitted deliverable, contract violation, or workaround.

Resolve exceptions by correcting the implementation, assigning the missing dependency, or clarifying a materially different outcome with the user. Do not silently weaken the goal to fit file ownership. Resolve cross-boundary ownership before asking a worker to compensate outside its scope. Keep the affected milestone incomplete until its criteria are met; unrelated work may proceed. Integrate only accepted work.

## Execution and parallelism

Use background execution by default for independent work.

Launch separate children for independent tasks and wait for results before launching dependent steps. Never batch dependent tasks or writers with overlapping ownership. Inspect results before starting dependent implementation; schedule ready work by actual dependencies.

Do useful independent root work without duplicating assignments, then yield for native completion notifications. Do not sleep or poll for reassurance. Use blocking execution for a genuine dependency when the parent has no independent work; a final review or gate alone does not require blocking execution.

Continue a completed child with its returned `sessionID` when its retained context is useful. Otherwise supply a fresh child with the consolidated brief and prior evidence. A follow-up to a running child's `sessionID` joins its run; the `subagent` tool has no list or cancel action. Use only advertised operations for state, waiting, or stopping. Cancellation is not success: inspect partial changes and resolve any remaining scope. Never infer that a child stopped because a status file changed.

## Scheduled checks

To wait for an external result such as CI, schedule checks with OpenCode automations instead of a waiting subagent. Find `automation.create`, `automation.list`, and `automation.delete` in the tool catalog. If they are unavailable, the caller's fallback applies.

1. Run the check once now. If it already establishes the outcome, report it without scheduling.
2. Name the automation after its target, such as `watch-pr17-5c66d59`. Call `automation.list` first. If an active automation has that name, reuse it instead of creating another.
3. Create an `every` trigger with a 5-minute interval unless the caller sets another. Set `expires` to one interval after the deadline, so one check runs after the deadline passes. Send a `prompt` action to the current session, which is the default when `to` is omitted.
4. Write a prompt that stands alone, because compaction may remove this context before a check arrives. Include the automation name, repository, PR number, head SHA, the deadline as an absolute UTC time, the command with the absolute directory to run it in, the possible outcomes, and the authority the caller grants. Tell a check that finds nothing new to reply in one line. Each check costs one model turn.
5. Delete the automation, found by name through `automation.list`, when the outcome is established, when the head changes, or when the deadline has passed. A finished automation stays listed until you delete it.
6. Keep large evidence out of the session. Run the compact check in each turn and give log investigation to a background subagent.

Monitoring starts when `automation.create` returns an active automation, not when the prompt is written.

## Shared-worktree validation

During concurrent implementation in isolated writer targets, workers run focused checks and limit formatting or other mutations to owned files. When checks encounter shared state or a sibling's intermediate changes, report those failures rather than repairing that scope or repeatedly rerunning the whole suite. This does not authorize multiple active writers in one worktree.

The root owns repository-wide formatting, generation, integration, and final validation after writers finish. If dependent implementation needs generated output earlier, explicitly assign one generator owner and serialize generation with any writers whose files it can change. Repository task names do not imply scoped effects; check what a command modifies before running it concurrently.

## Workflow

Use only roles that materially help; do not spawn every role mechanically. Serialize dependent stages:

1. Gather evidence through exploration, reproduction, or research as needed. Verify external claims before relying on them.
2. Root chooses the implementation direction within the approved sketch/spec and keeps coupled implementation with one writer. Assign bounded worker ownership when delegation materially helps.
3. Apply the handoff acceptance check and integrate accepted implementation results.
4. Use a tester independent of the implementation where it adds confidence, including the original reproduction path for bugs. For cross-component changes, assign targeted checks through the affected public boundaries—for example request/response handling, raw wire decoding, generated SDK entry points, or rendered UI behavior. Derive expectations from the requirement, not merely the implementation or its generated fixtures. Build success and helper tests alone do not prove end-to-end behavior; report untested paths explicitly.
5. Use an independent reviewer when materially useful, especially for high-risk or non-obvious changes.
6. Resolve findings and perform final verification, including repository-wide checks after integration, before reporting completion.

## Blockers and failures

Subagents should report back rather than expand scope when they encounter:

- architectural or security-sensitive decisions, breaking API/schema changes, or new dependencies
- unclear requirements or reasoning blockers requiring broader context
- unexpected changes outside their scope or conflicts with another worker's ownership
- acceptance criteria that require changes outside assigned ownership or cannot be met without a workaround that violates the contract

The root resolves conflicts and chooses whether to narrow, clarify, retry, or reassign work. Inspect and report failures; never claim failed delegation succeeded. For workflow, launch, runtime, or tooling infrastructure failures, report the exact failure and run/worktree state, preserving any partial diff. Reconcile partial changes before any retry.

On a failed optional launch or unavailable optional delegation, continue directly where that soundly meets the task, disclosing the fallback and loss of independence. Preserve the difference between direct verification and independent verification. Explicit requirements for independent review, multi-model diversity, parallel candidates, remote execution, or durable scheduling cannot be silently downgraded; stop the affected scope until the requirement is satisfied or the user revises it. Retry within the same protocol or obtain approval before a change in execution mode that would alter a requirement. Unrelated work may proceed.

## Completion check

Before claiming completion, confirm:

- every required agent was actually launched and has completed, explicitly failed with its remaining scope resolved, or been confirmed stopped with its remaining scope resolved
- no required agent is still running; unknown child liveness is unresolved work
- delegated changes met their acceptance criteria, handoff exceptions and conflicting findings were resolved, and material review findings were addressed
- the final diff implements the request without unintended changes
- relevant syntax/type checks, targeted tests, integration checks, builds, and original bug reproductions were run or their omission explained
- unresolved risks and validation limitations are recorded

Report changes, verification, and limitations concisely. Provide task descriptions, agent IDs, types, and completion status only when requested. If reporting a model, use only what the tool call or returned metadata confirms.
