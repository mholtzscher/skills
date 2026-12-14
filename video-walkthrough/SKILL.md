---
name: video-walkthrough
description: Create narrated video walkthroughs of apps, workflows, terminal commands, or code changes. Use for screen demos, tutorials, PR videos, or adding narration to existing footage.
---

# Video walkthrough

Deliver a narrated MP4 and a matching PNG thumbnail. Include quiet instrumental music and soft mouse clicks by default.
Leave captions off unless explicitly requested. Aim for 60–90 seconds for a feature demo.
For tutorials, give each step enough time to follow. Let the viewer see the result before the closing card.

## Ground the story

Identify what the viewer should be able to do or understand by the end. Start with the source the user provided:

- **App or workflow:** Start where the intended viewer would start. For a user tutorial, follow the primary product flow, even when a
  developer or admin shortcut is easier to record. Use diagnostics to verify the result off camera. A repository or diff is not required.
- **Existing footage:** Inspect the recording first. Note timestamps for actions and results, then fit narration to those moments.
  Skip rehearsal and capture unless a necessary step is missing. Ask before substituting a different source.
- **Branch or PR comparison:** Use the revision checks below only when the walkthrough depends on a specific change.

Keep media and the render project in a private scratch directory outside any checkout. For live demonstrations, use trusted code,
an isolated session and sample data. Keep credentials, private information and production changes out of the demonstration.

### Only for revision comparisons

Confirm the repository and pin `base` and `head` to commit SHAs:

- **PR:** Run `gh pr view "$pr" --json url,baseRefOid,headRefOid` in the repository. Save the returned URL as `pr_url` and the two OIDs as `base` and `head`.
- **Branch:** Resolve the intended base and feature refs with `git rev-parse --verify "$ref^{commit}"` for each.

Fetch missing refs or history from the confirmed remote as needed. Verify both commits and their merge base are available locally with `git merge-base "$base" "$head"`.
Inspect `git diff "$base...$head"` for either target. Use a clean demo checkout at the pinned `head`.

## Check the host

This workflow requires the host's opt-in `~/.config/mise/config.video.toml` module (not included with this skill) and the `fframes-video` skill.
Run `mise run --skip-tools video:check` in the scratch directory to avoid installing missing tools. If the module is unavailable, report the prerequisite and stop.
For missing dependencies, get permission before running `mise install` followed by `mise run bootstrap:video`, then repeat the check.
Use mise's pinned fframes version. Skip upstream installation and upgrade steps, Homebrew and automatic global changes.

## Write the walkthrough

Write as a knowledgeable colleague sharing something over a screen share. Assume the viewer is capable but new to this particular task.
Keep the tone relaxed and quietly enthusiastic. Use contractions, varied sentence lengths and natural pauses. Let humour arise from the situation.
Cut sales pitches, forced excitement and artificial familiarity.

Build the story around one idea. A real situation, someone's motivation, a point of friction, a discovery or a payoff can each give the viewer
a reason to care. Choose only what fits, in whatever order serves this subject. Ground claims in what the source actually shows.

Choose a perspective and stay with it. Explain intentions, decisions and consequences. Let the viewer see obvious clicks and give important
moments room to breathe. A thought can span several shots, and a result can land in silence.

### Editorial review before recording

Before generating audio, read the whole script as one conversation alongside the planned footage. Rewrite anything that sounds like documentation read aloud.

- Does the opening give this viewer a reason to care?
- Would a colleague actually say this? Does it add something the picture alone can't convey?
- Does each moment advance the story? Could the final image replace the closing line?
- Could the same script fit an unrelated feature? Replace generic passages with details specific to this situation.

Revise the opening, rhythm and ending for this walkthrough. Avoid stock introductions, recurring transitions and signature sign-offs.

### Time the narration

Choose one random British male Kokoro voice per video. Run the first line before the others so mise saves the choice in the video's scratch directory.
Reuse that same voice file for every line and re-render. If the user names a voice, add `--voice <id>` on the first line instead.
Split the script at natural pauses. For each spoken passage, set `text` to its words and `wav` to a unique output path.

```sh
mise run video:narrate -- --voice-file voice.txt "$text" "$wav"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$wav"
```

## When capturing new footage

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

  Note click targets and times during capture.

- **CLI or TUI:** Record a clean `termctrl` session showing the command and its actual output.
- **Code:** Show a legible excerpt alongside relevant output or a diff. Distinguish code inspection from observed behavior.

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

### Opening title and thumbnail

Make frame zero a finished title card, not a fade-in. Darken a representative frame of the actual app or source.
Place the project or subject at top left and the PR number at top right when relevant. Below, set a short, specific title in large,
high-contrast type on one or two lines. Use the project's accent color sparingly. Prefer “Adding Automation Triggers” to “Feature Demo”.

Hold the card for two seconds, then fade the title and dimming away together to reveal the full view.
Shift footage, narration and zooms together so the intro covers none of the first action. Keep the walkthrough itself free of title overlays.

Export frame zero at full resolution with `mise run video:cargo -- run --release -- frame 0`. Save the PNG beside the MP4 with the same stem.
Inspect it at 320 pixels wide: the topic should be clear without the filename. Check both the PNG and the encoded opening for private details.
Some players choose a later frame automatically; use the PNG wherever a custom thumbnail is supported.

### Closing sequence

Start a five-second outro once the narration has finished and the final result is visible.
Use the last clear frame as a still if the recording ends early. Let the picture and music close the walkthrough without a scripted sign-off.

- **0–1.5 seconds:** Hold the result in the full app view. Let the music rise gently as the narration ends.
- **1.5–2 seconds:** Darken that view and dissolve in the project's logo or name above the walkthrough title.
  Use the actual logo when available and match the opening typography and accent color.
- **2–4.5 seconds:** Hold the simple closing card. Leave out calls to action and extra narration.
- **4.5–5 seconds:** Fade the entire picture to black and the music to silence. End on a fully black frame.

### Sound design

Once the cut is timed, generate original sounds with [sounds.py](scripts/sounds.py) in the cached narration environment.
From the render project, set `skill_dir` to this skill's directory and `seconds` to the full duration including the opening and closing sequences.
Use the scratch project's top-level `media/` directory: fframes 1.4.4 does not scan subfolders.
The generator refuses to overwrite files. Before regenerating, move only its previous outputs outside `media/`.

```sh
uv run --offline --no-project --python 3.12 --with kokoro-onnx==0.6.1 python "$skill_dir/scripts/sounds.py" media "$seconds"
```

Mix in the fframes timeline, keeping the narration in front. Respect requests to omit either layer and avoid doubling sounds already in the source.

- **Music:** Start `walkthrough-music.wav` under the title. Mark narration tracks with `.voice()`. Start the music near −10 dB gain,
  use `.duck_under_voice()` to lower it during speech, and time the final fade to the picture. Regenerate if the duration changes.
- **Clicks:** Alternate `walkthrough-click-1.wav` through `walkthrough-click-3.wav` around −12 dB gain.
  Confirm presses from recorded events or visible pointer and control changes. Place clicks on the final timeline after the intro, trims and holds.
  Skip uncertain clicks, hovering, scrolling, zooms and keyboard input.

Use `timeline`, `audio at` and `audio analyze` to check cue timing, ducking and levels. Check for missing media, clipped samples and
peaks above −1 dBTP. Listen for masked speech when playback is available; disclose when verification is headless.

### Walkthrough and delivery

Time visual changes to the meaning of the narration, preserving deliberate pauses. If speech runs past the relevant footage,
hold the result longer or shorten and remeasure the passage.

Between the title cards, start and finish with the full app or source in view. Fit the recording without cropping or stretching it.
When a key control or change is hard to see, ease in briefly as the narration points it out. Keep enough context to locate it,
then ease back out to show the result. Skip the zoom if the action is already clear at review size.

Inspect the MP4 with `ffprobe` for video and audio streams, duration and file size. Play it back at review size when possible.
When headless, compare encoded frames at each cue with the narration and audio timeline. Check for
readable evidence, unobstructed controls and privacy across cuts, including URLs, terminal paths and notifications. Fix and recheck any failures.
Check the final spoken line, result hold, closing card and last frame in the export. If using music, confirm it lasts through the card and ends in silence.
Return both local paths and the video's duration and size. For a revision comparison, include the recorded head SHA. Stop here unless the user requested publication.

## Attach to a GitHub PR only on explicit request

Confirm the full PR URL (`pr_url`), attachment size limit and existing comments. If a matching upload exists, return its link.
Immediately before uploading, run `gh pr view "$pr_url" --json headRefOid --jq .headRefOid`. Stop if the lookup fails.
For a revision comparison, stop and report both SHAs if the PR head differs from the recorded `head`.
Set `description` to a short summary of the walkthrough. Only claim a specific revision when verified.

Check that `gh pr comment --help` lists `--attach`. If not, keep the MP4 local and ask the user to update GitHub CLI through mise
or attach the file manually. Otherwise, post with `gh pr comment "$pr_url" --body "$description" --attach "$mp4"`.
Edit only when requested: use `--edit-last` only if the authenticated user's last comment is the intended one, preserving unrelated text.
After posting or an uncertain response, reread the PR and verify the attachment on the intended comment before reporting its URL or considering a retry.

Ideas: [narration first](https://github.com/tldraw/tldraw/tree/main/skills/pr-walkthrough),
[rehearsal](https://github.com/vercel/board/tree/main/templates/factory/agent/skills/ui-demo), [grounding](https://github.com/theBstar/shipreel).
