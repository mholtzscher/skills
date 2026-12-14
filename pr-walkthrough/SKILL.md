---
name: pr-walkthrough
description: Create a narrated video for a branch or pull request. Use when asked to record a PR walkthrough or show a feature working on video.
---

# PR walkthrough

Deliver a local MP4 with narration. Leave captions off unless explicitly requested. Aim for 60–90 seconds; finish sooner when one action proves the change.

## Ground the story

Confirm the repository and target. Pin `base` and `head` to commit SHAs before inspecting the change:

- **PR:** Run `gh pr view "$pr" --json url,baseRefOid,headRefOid` in the repository. Save the returned URL as `pr_url` and the two OIDs as `base` and `head`.
- **Branch:** Resolve the intended base and feature refs with `git rev-parse --verify "$ref^{commit}"` for each.

Fetch missing refs or history from the confirmed remote as needed. Verify both commits and their merge base are available locally with `git merge-base "$base" "$head"`.
Inspect `git diff "$base...$head"` for either target. Use a clean demo checkout at the pinned `head`.

Run only trusted code in an isolated demo with fake data, a fresh profile and no production access. Keep media and the render project in a private
scratch directory outside the checkout.

## Check the host

This workflow requires the host's opt-in `~/.config/mise/config.video.toml` module (not included with this skill) and the `fframes-video` skill.
Run `mise run --skip-tools video:check` in the scratch directory to avoid installing missing tools. If the module is unavailable, report the prerequisite and stop.
For missing dependencies, get permission before running `mise install` followed by `mise run bootstrap:video`, then repeat the check.
Use mise's pinned fframes version. Skip upstream installation and upgrade steps, Homebrew and automatic global changes.

## Time the narration first

Pick one outcome from the diff. Write a short line per shot: name the **problem**, show the **action**, then point to visible **proof**.
For a saved filter, reload the page and show that the same rows remain.

Choose one random British male Kokoro voice per video. Run the first line before the others so mise saves the choice in the video's scratch directory.
Reuse that same voice file for every line and re-render. If the user names a voice, add `--voice <id>` on the first line instead.
Generate one WAV per line and measure its duration to time the shot.

```sh
mise run video:narrate -- --voice-file voice.txt "Reload the page. The filter is still active." proof.wav
ffprobe -v error -show_entries format=duration -of csv=p=0 proof.wav
```

## Rehearse, reset, record

Run the whole sequence once without recording. Verify the result, correct any unsupported narration and regenerate changed lines.
Reset the fixtures and starting view. Record the full app, including its navigation and header. Match the viewport to the output aspect ratio
when practical. Leave a short hold on each result.

- **Browser:** Use one unique session for the real app. Repeat the snapshot and action pair as needed, using current refs. Close the session even on failure.

  ```sh
  session="walkthrough-$(uuidgen)"
  agent-browser --session "$session" open "$demo_url"
  # Rehearse, reset and let the starting view settle.
  agent-browser --session "$session" record start demo.webm --cursor
  agent-browser --session "$session" snapshot -i
  agent-browser --session "$session" click "$ref"
  agent-browser --session "$session" record stop
  agent-browser --session "$session" close
  ```

- **CLI or TUI:** Record a clean `termctrl` session showing the command and its actual output.
- **Internal change:** Show a legible excerpt from the head alongside the relevant diff or real test output. Distinguish code inspection from observed behavior.

## Render and verify

Load the installed `fframes-video` skill for `Clip`, timeline assembly and rendering. Replace every `cargo …` invocation with `mise run video:cargo -- …`.
Create the project in the scratch directory. On NixOS, default to the portable CPU backend:

```sh
mise run video:cargo -- fframes new walkthrough --format landscape --fps 30 --backend cpu --yes
```

For WebM, replace the generated `include_media_dir!` provider:
fframes 1.4.4 rejects these recordings at compile time. Load `media/` at runtime with `MediaDirectory::read_folder("media")`,
call `process_media_source()` and pass the result to `RenderOptions.media`. Point `Clip` at the original recording.

Run every inspection and render from the project directory with `mise run video:cargo -- run --release -- …`, including repeats.
Running the binary directly on NixOS bypasses the wrapper's x264 library path.

Align each action with its WAV. Extend the result hold or shorten and remeasure the line if speech runs past the shot.

Start and finish with the full app in view. Keep that framing by default, fitting the recording without cropping or stretching it.
When a key control or change is hard to see, ease in briefly as the narration points it out. Keep enough context to locate it,
then ease back out to show the result. Skip the zoom if the action is already clear at review size.

Inspect the MP4 with `ffprobe` for video and audio streams, duration and file size. Play it back at review size. Check narration against the visible actions,
readable evidence, unobstructed controls and privacy across cuts, including URLs, terminal paths and notifications. Fix and recheck any failures.
Return the local path, head SHA, duration and size.

## Publish only on explicit request

Use the confirmed full PR URL (`pr_url`) from the scratch directory. Check the attachment size limit and existing comments. If a matching upload exists, return its link.
Immediately before uploading, run `gh pr view "$pr_url" --json headRefOid --jq .headRefOid`. If it fails or differs from the recorded `head`, stop without uploading.
Report the recorded and current SHAs on mismatch.

Check that `gh pr comment --help` lists `--attach`. If not, keep the MP4 local and ask the user to update GitHub CLI through mise
or attach the file manually. Otherwise, post with `gh pr comment "$pr_url" --body "Walkthrough for $head" --attach "$mp4"`.
Edit only when requested: use `--edit-last` only if the authenticated user's last comment is the intended one, preserving unrelated text.
After posting or an uncertain response, reread the PR and verify the attachment on the intended comment before reporting its URL or considering a retry.

Ideas: [narration first](https://github.com/tldraw/tldraw/tree/main/skills/pr-walkthrough),
[rehearsal](https://github.com/vercel/board/tree/main/templates/factory/agent/skills/ui-demo), [grounding](https://github.com/theBstar/shipreel).
