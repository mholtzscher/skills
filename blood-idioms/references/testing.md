# Testing in Blood

Start with the behavior a caller can observe. Pick an expected result independent of the implementation. Check the installed version with `blood guide testing` and `blood test -h`. Test blocks, seeded tests, tape inputs, and test layers are native. The higher-level drivers below require `pkg/verify`. Check the manifest and dependency policy before adding it. When available, use `blood map --sig 'verify.*'` for exact signatures.

Plain `test` is the default for ordinary behavior and boundary checks. The `pkg/verify` drivers (`verify.property`, `verify.compare`, `verify.spec`, `verify.simulate`, `linearizable`, and `verify.breaks`) apply only when the failure mode warrants them, not as a checklist for every feature.

## Choose by failure mode

| Risk                                      | Test                                                                 | What makes it meaningful                                                                                                                                                                          |
| ----------------------------------------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A boundary is handled incorrectly         | Plain `test` in `*_tests.blood`                                      | Check the exact error for zero jobs and success for one. Don't retest arithmetic the type already guarantees.                                                                                     |
| An invariant fails for some inputs        | Seeded test or `verify.property` with generated inputs and shrinking | In clone-only mode, no valid repository state permits an update. Include a missing repository that must be cloned so an implementation that always skips cannot pass.                             |
| A rewrite changes behavior                | `verify.compare`                                                     | Compare against an independent reference on the same input. Specify which differences are allowed.                                                                                                |
| Operation order matters                   | `verify.spec` with a small state model                               | Use `explore` for reachable states, `liveness` for eventual progress, and `conform` to exercise the implementation against the model. Exploring the model alone does not test the implementation. |
| Scheduling changes results                | `verify.simulate` or `simulate_with`                                 | Control completion order. Check peak active jobs against the limit and compare submitted and completed IDs including multiplicities. Equal totals can hide a duplicate and a loss.                |
| Overlapping operations must appear atomic | `linearizable`                                                       | Supply a sequential specification. Don't require submission-order completion when the API allows reordering.                                                                                      |
| A safety test may pass vacuously          | `verify.breaks(...).assert_caught()`                                 | Try a plausible mutant, such as allowing an unsafe overwrite. Check that the intended property catches it.                                                                                        |

## Substitute effects at the boundary

Use `provide` for fresh test state. Pick only the services the subject needs:

- Files: `std.sys.MemFs` for in-memory behavior; `std.r#test.TempDir` for disk or external processes. Consume the linear directory with `close(move t)` or deliberately retain it with `keep(move t)`.
- Time and configuration: `std.sys.Clock.Test` and `std.sys.Env.Test` with their test controls. Advance time rather than sleeping. Use `Clock.Fixed` or `Random.Fixed` when a constant suffices.
- Output: `std.sys.Stdio.Capture` to assert bytes; `Stdio.BrokenPipe` or `Stdio.Full` to check failure propagation. Capture cannot establish real terminal resize behavior.

## Reproduce failures and report assurance

1. For a `(seed: u64)` test root, use `blood test --exact -k 'name' --seed 42` for one case or `--seeds 0:100` for a sweep. Tape and fiber tests need the VM. Use a separate VM run for `--fuzz 100` (candidates) or `--fuzz 10s` (time); don't combine fuzzing with seeds, replay, or guard mode.
2. Keep the minimized counterexample, exact test name, seed or token, and engine. Use `blood test --replay TOKEN` for a CLI `bt1_` replay targeting a seeded root. Use the driver's own replay facility for package failures, such as `replay:`, `regress:`, or `verify.replay_simulate`. Preserve a small regression case alongside the fix.
3. Check that a relevant test actually ran. No matching tests exits 2. The `try_*` drivers, `simulate`, and `verify.campaign` do not assert success themselves. Use the appropriate assertion, such as `proof.assert_ok()` or `explored.verdict.assert_proved()`, for the guarantee required.
4. Report the actual verdict and scope. Distinguish `.Proved` for the stated model from `.Bounded` within limits and `.Sampled` for tried cases. `.Violated` supplies a failure; `.Unknown` is inconclusive, including when no valid trial ran.
