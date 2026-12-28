---
name: blood-idioms
description: Use alongside the blood skill when planning, writing, refactoring, testing, or reviewing Blood language code (.blood, package.blood, workspace.blood). Apply before implementation, including spec reviews, even when the user does not explicitly ask for idiomatic Blood.
---

# Blood idioms

Use `blood` for syntax, APIs, and toolchain checks. Use this skill to decide what the code should represent. Apply it to the change at hand, not as a reason to audit the entire project.

## Before writing code

Trace one successful case and one failure or boundary case through the proposed types. What can the caller construct that the operation cannot handle? Change the representation first if that removes a plausible error.

- **Refine values at the boundary.** For positive parallelism, use `pub type JobCount = u64 where self > 0` and turn `JobCount.check(raw)` returning `.None` into a useful CLI error. Pass `JobCount` onward. A completed-work counter can legitimately start at zero; leave it alone.
- **Control construction.** For invariants spanning fields, validate them together in a constructor and keep the fields private. Recheck facts that can change externally, such as filesystem state.
- **Give each state its own data.** If a renderer needs a fake repository during discovery, change its input rather than inventing a repository:

```blood
priv enum Progress {
    Discovering { login: str, start_ns: u64 },
    Checking { checked: u64, total: u64, active: [ActiveRepo] },
}
```

Match variants explicitly where a new case should force a decision. Keep independent flags independent.

Refine a boundary type, keep fields private behind a constructor, or split an enum into states only when a real invalid state or a plausible caller mix-up exists. Keep a plain type and a direct function when the operation is already total and callers cannot reasonably confuse the arguments.

## During implementation

- **Follow the last use.** Borrow for inspection. Use a view when the owner outlives the reader. When consuming a result, consider `match move received` and move the payload onward. Clone when both owners need independent values. Trace linear resources through success, failure, and early return.
- **Check `needs` and `fails` against responsibility.** Keep decisions pure where possible. A coordinator can request progress without calculating terminal widths or emitting escape sequences. Propagate typed failures with `?` until a caller can recover or translate them.
- **Check existing capabilities first.** Before hand-rolling CLI help, inspect the installed package's options and signatures with `blood show --docs` or `blood map --sig`. Prefer native Blood tests and existing libraries. If avoiding FFI would change a guarantee such as atomic publication, explain the tradeoff and get agreement before changing behavior.

## Testing and verification

When planning, writing, or reviewing Blood tests, read [Testing in Blood](references/testing.md). Name the observable guarantee and a plausible defect. Choose the smallest test that distinguishes them: an example for a boundary, a property for an invariant, a model for sequences, or controlled simulation for interleavings. Default to plain `test` cases for ordinary behavior and boundaries, and reach for `pkg/verify` drivers only when a concrete failure mode in [Testing in Blood](references/testing.md) justifies the extra driver code. Prefer native effect layers over custom mocks and sleeps. Keep real integration tests for guarantees the substitutes cannot exercise.

Preserve minimized failures and replay information. Check the verdict, not just whether the driver ran; sampled success is not proof.

## When reviewing

Revisit the changed signatures and their callers. For each material issue, point to a concrete invalid state, avoidable copy, misplaced effect, or missed library capability and show the smallest correction. Distinguish correctness from preference. Prefer a type, existing lint, or boundary test over a reminder when it can prevent recurrence. A clean lint run alone does not establish a sound model.
