# Alignment

Align with the user relentlessly until you share one understanding of the design. Map the decisions as a **design tree**: every decision branches into the decisions that hang off it. Read the conversation, then relevant code and docs. Reuse settled answers and established constraints. Probe edge cases, cost of ownership, tradeoffs, and what would invalidate the preferred design.

## Decisions

A **decision** is one choice the user owns, written as the answer you recommend, not as a question. It stays **open** until the user accepts it.

Facts are your job. Never put to the user what the repository, tools, or an explorer can answer. Look facts up directly or delegate bounded research to an explorer, and keep reading until the recommendations stop improving. A running exploration is an unsettled prerequisite, so only the decisions that depend on it wait for the explorer. The rest go in this round.

Ask a plain question in the reply, outside the numbered decisions, only when the user alone knows the answer and no assumption can stand in. A typed answer to a plain question leaves the round's decisions as they were.

## Rounds

Work the design tree in **rounds**. A round holds every open decision you can recommend an answer for, including decisions that depend on earlier ones in the same round, up to 10. When more are ready, take the 10 whose rejection would change most of the plan, and the rest wait. Decisions that need work not yet done wait for a later round.

Order a round by how much of the plan a rejection would change, most first, and keep each decision after the ones it depends on. Numbers continue from one round to the next. Letter alternatives A, B, C.

Each decision has a **background**: a short title phrased as a skeptical reader's question, such as "Why not a cron job?", the rationale, and any credible alternatives.

Each answered round reshapes the tree and can unblock dependent decisions. The first message after an answer opens with one line that says how you read the answer and which decisions are still open.

## Page

Render every round, whatever its size, as a **page** from [round.html](references/round.html), one file per round, filled in as its header comment says. Open the page with the Plannotator annotate tool and its Approve gate on. The page is the only place for a background.

The reply lists each decision on one line and gives the page path. The first round's reply ends with the table under [Answers](#answers). Then end your turn and wait.

If the Plannotator tool is unavailable, still write the page, give its path, and take typed answers.

## Answers

| Answer                           | Meaning                                                                                                     |
| -------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Approve on the page, or `accept` | Accepts every decision in the round, apart from those an annotation sent with Approve changes.              |
| An annotation on the page        | Applies to the decision or alternative it is attached to. Every decision without an annotation is accepted. |
| `accept, but not 4`              | Accepts the round's decisions before 4 and leaves 4 open. The decisions after 4 are unread.                 |
| `3b`                             | Accepts the round's decisions before 3 and takes alternative B for 3. The decisions after 3 are unread.     |

Read each answer by its evident intent:

- An annotation that agrees accepts its decision. One that picks an alternative or dictates an answer settles the decision that way. Any other annotation is pushback and leaves the decision open.
- An accepted decision is open again when a pushback changes what it depends on. Name it in the opening line.
- When you cannot tell what an annotation or typed reply means for the decisions, it accepts nothing. Respond to it and keep the round open.
- After a typed pushback you may rewrite and renumber the open and unread decisions.
- When a typed answer to the round arrives while the page is open, close its Plannotator review. An answer from an earlier round's page changes nothing. Say so if one arrives.

## Done

The session is done when no decision is open, every branch of the design tree was visited, and nothing is silently assumed.

Do not act until the user confirms the shared understanding. Restate the intended outcome and the decisions for that confirmation, unless the calling playbook defines its own approval, which takes its place. If the session pauses with decisions open, report the open decisions instead of claiming completion. For a formal plan, hand the agreed decisions to [spec planning](../planning/PLAYBOOK.md#spec) without restarting.
