# Orchestration

The root plans, decides, and checks. Workers do the reading and writing. Workers run on the configured `explore` and `general` agents, which are cheap, so launch as many as the work can use.

The rules below are guardrails. Inside them, the root judges how to split, brief, and order the work. The user's instructions, repository rules, and the selected playbook's permissions and stopping point still govern.

## Guardrails

- **Two files.** The root edits at most two files in one change. A change is everything the task will put in its PR. A larger change goes to writers, unless the user says to do it directly. When writers are unavailable, ask the user before writing more than two files.
- **File lists.** Each writer owns a list of files, including the files it will create. Writers share the worktree when their lists do not overlap and no writer needs another writer's unwritten change. Get a shared type or interface written and accepted first. Unrelated changes, and competing versions of one change, get separate worktrees.
- **Check the result.** A writer's report does not establish that the change is right. Before building on a result, compare the changed paths with the file lists, using `git status --porcelain -uall` so that new files appear, and compare each writer's reported paths with its own list. Run the formatter and the full checks once for the whole change. Before launching reviewers, inspect `git diff --stat <base>` together with untracked files from `git status --porcelain -uall`, including their line counts, for the file count, total additions and deletions, and the test-to-production ratio. If the counts show disproportionate sprawl or bloated tests, inspect the flagged files to decide whether to send concrete cuts back to the writers or surface the sprawl to the user before review. Leave the full diff to the reviewers. The root reads only the hunks it has to decide on: an edit outside its writer's list, files flagged by the size check, and the code behind a finding. Keep such an edit when it is correct and no other writer owns the file. Otherwise undo that edit alone, without restoring the whole file, and send the need to a writer.
- **Two tries.** Send a failed result back to the same writer once, with the specific defects. After a second failure, the root makes the fix, whatever the file count.
- **Review.** Before publication, every change a writer made gets four reviewers, launched together: one for correctness against the brief, one for project standards and tests, one for whether the change is the simplest solution with the least code, and one on the root's model for the whole diff. The reviewer for the simplest solution challenges unnecessary abstractions, duplicated infrastructure, and bloated tests, even when an approved spec introduced them, not only small cleanups in the implementation. Confirm each finding against the lines it cites before acting on it. Confirmed findings go back to a writer, and one reviewer rechecks the fix. The four run once per change.
- **Before publication.** Even if review was clean, the root asks: what could we remove and still meet the brief? Use the final diff summary, flagged files, and findings. Inspect only the relevant hunks. Fix every finding or dismiss it with a reason before publishing. Rejecting a proposed fix does not resolve the underlying concern. Use a caller, contract, or test to settle disagreements. For each material simplification, tell the user what changed or why the simpler option falls short. Group duplicates. If a cut changes the approved design, seek renewed approval. Use the existing fix and recheck steps.
- **Root keeps.** Approval, questions to the user, commits, pushes, the PR, and CI stay with the root.
- **Say what happened.** Report a failed or unavailable launch and what was done in its place. A requirement the user stated, such as independent review or different models, stays unmet until it is satisfied or the user changes it.

## Launch

| Work                         | Agent     | Model            |
| ---------------------------- | --------- | ---------------- |
| Explorer                     | `explore` | default          |
| Writer, reviewer             | `general` | default          |
| Reviewer on the root's model | `general` | the root's model |

Read the root's model from `opencode api GET /api/session/$OPENCODE_SESSION_ID` and pass it as `model`, written `providerID/modelID#variant`.

Launch independent workers in one message. A launch returns a `sessionID`, and the result arrives later as a completion notification. When nothing else is ready, end the turn and wait. A message sent to a running worker's `sessionID` joins its run. `cancel` stops a worker and no notification follows, so inspect what it left.

Read source directly when the paths are known and few. Send a wide question to explorers, one question each.

## Brief

A worker starts without the conversation. Give it:

- **Goal:** one outcome.
- **Where:** the worktree's absolute path, the base revision, and its file list or "read-only".
- **Context:** the decisions already made, what must not change, existing helpers or test fixtures to reuse, non-goals or accepted tradeoffs that bound the work, source pointers, and the paths of the project standards that cover its files.
- **Done when:** the checks to run and what to report back.

Ask for a short report: the changed paths, the checks run with their results, and anything left undone. File contents and logs stay with the worker.

Before assigning a writer, check whether an existing path meets the brief. Omit new layers or duplicate state unless you can name the requirement they serve.

Every brief also carries the limits for its kind of work:

- **Explorer:** read-only. Cite `file:line` for each claim.
- **Writer:** edit only the listed files, and run only the checks for them. Git state, repo-wide formatting, generation, and installs belong to the root. Reuse existing helpers and fixtures rather than writing parallel ones. Add only the types, layers, and behavioral tests the brief or applicable standards require, with no speculative edge-case branches or implementation-mirroring tests. Report back and stop when the work needs a file outside the list, a new dependency, or a change to an interface the brief did not name. When a check fails because of a file outside the list, finish the listed files and report the failure.
- **Reviewer:** report only. Its brief lists the changed paths, new files included, because `git diff` leaves out files that Git does not track yet. Include the approved brief, or non-goals when no brief exists, and the pre-review `git diff --stat` and untracked-file line counts from Check the result. A brief for the simplest-solution reviewer must not restrict that review to local cleanups or forbid challenging spec-introduced abstractions. Give each finding a location, the condition that triggers it, its consequence, and a fix.

## Before reporting done

- Every launched worker has finished, was cancelled, or is reported with unknown state.
- Every reviewer finding is fixed or dismissed with a reason.
- The checks ran, or the report says which did not.
