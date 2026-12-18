# How to turn three screenshots into a launch video without changing the claim

**Taste Stack team · 18 December 2026**

[Watch the silent film](https://github.com/WYSIATI/taste-stack-examples/raw/refs/heads/main/nightshift-review.mp4) · [Download the complete example](https://github.com/WYSIATI/taste-stack-examples/archive/refs/heads/main.zip)

Unzip the download and open `review.html` in your browser for the timed walkthrough in Chinese. Open `demo/edited/index.html` to try the English website. Both work offline.

Our sample dashboard reports **32 failures**. The film shows **three**. Both figures are correct. The dashboard counts 1,248 runs over a six-hour shift. The film filters just the eight most recent runs. A demo that drops the words “last eight” can turn an accurate interface into a misleading claim.

We built this example to see what stays consistent when a coding agent moves from a website to a launch video. Nightshift is a fictional monitoring app. All of the numbers are sample data.

## Pick a skill for the part you need

| Task | Skill and source | What we actually used |
| --- | --- | --- |
| Create a landing page and a working report with a shared visual system | [Midnight for the web](https://tastestack.dev/skills/midnight), free with an account | The two pages from our earlier Midnight exercise, including its mobile fix |
| Show which control someone uses and what changes | [Close-Up for video](https://tastestack.dev/skills/film-close-up), TS-457, $3.99 once | Three browser captures, two cursor positions and the Close-Up renderer |
| Show what an AI app returned for a real prompt | [Prompt Play for video](https://tastestack.dev/skills/film-prompt-play), TS-447, $3.99 once | A separate preview check only. The filter in this demo has no prompt, so we left it out. |

These are installable [Taste Stack](https://tastestack.dev/) skills. The web and video editions of Prompt Play are separate products. We used our local team copies. The only paid skill needed to rebuild this example from the included website is Close-Up. Viewing the example and running the checks below are free. A subscription is optional. Bring your own coding agent and model access. Agent usage may cost extra.

## Reproduce the interaction first

1. Open the sample site. Select **View jobs** on the landing page. Check the shift summary of 1,216 passed and 32 failed. Confirm that **All (8)** is selected.
2. Select **Failed (3)**. Read the names in order. You should see `sync-inventory` (Timeout), `export-ledger` (Write denied) and `pull-catalog` (Timeout).
3. Select **All (8)** again. Confirm that all eight rows return.

We ran that path in an offline Chromium browser with page scripts disabled. We used a 1,728 × 972 CSS pixel viewport at twice the pixel density to get three 3,456 × 1,944 images. The last row ended around y=923. A preliminary 1,440 × 810 capture cut it off. The taller browser frame kept all eight runs visible. The source HTML and CSS stayed unchanged.

## Give the agent a brief it can check

For a fresh render, follow the [installation steps](https://tastestack.dev/docs) for your coding agent. Confirm it loaded `taste-film-close-up` in your private project. The renderer uses Node.js 20+, FFmpeg, playwright-core and Chromium or Chrome. Keep private download links and skill files out of public projects.

Here is a reusable version of the brief we implemented manually.

> Make a silent 16:9 demo from the landing page, all-jobs and failed-jobs captures. Ask “Which jobs failed overnight?” Open View jobs. Then select Failed (3). Keep the row names and reasons together. Say “Three of the last eight failed.” End with two timeouts and one write denied. Preserve the numbers and the order of the rows. Do not redraw the data.

The website keeps Geist and Geist Mono inside each screenshot. The video uses Reddit Sans for the surrounding titles and captions. Three real browser states supply the content. We scripted the movement between them. This is a rendered walkthrough of a working fixture, not a continuous screen recording.

| Film time | Frame at 30 fps, starting at zero | What to check |
| --- | ---: | --- |
| 6.10 s | 183 | The cursor reaches View jobs. The all-jobs capture is fully visible at 6.50 s. |
| 10.80 s | 324 | The cursor reaches Failed (3). All eight rows are still on screen. |
| 12.00 s | 360 | Only the three original failed rows remain. The reason column stays inside the frame. |
| 15.60 s | 468 | The summary distinguishes the two failure causes. |

We measured cursor positions against the buttons in the browser captures. The two center errors were 1.10 and 1.34 pixels on the 1,920 × 1,080 stage. The final H.264 video contains 636 frames over 21.2 seconds and has no audio stream. The camera and caption timing were set for this example. The separate [eight-second storyboard](plan.json) is a planning exercise at 24 fps. Its frame 96 is unrelated to frame 96 in this film.

## A small screen changes the answer

At the second click the button spans 127.58 pixels in the film. In a 390-pixel player it occupies **25.9 pixels** across, calculated as 127.58 × 390 ÷ 1,920. The mobile website gives that control **90.2 pixels**. The film can show the action while making the reason column difficult to read.

We tried capturing the responsive page separately. The [eight-row view](stills/jobs-all.png) and [three-row view](stills/jobs-failed.png) keep each failure reason under its status. Both fit after scrolling to the jobs section. For a phone release, we would use those captures for a separate close shot. We have not rendered a vertical cut or tested comprehension with viewers.

## Check the evidence locally

From this folder, run the following commands with Python 3.9 or newer.

```sh
python3 -B verify.py
python3 -B -m unittest -v test_verify
```

The verifier compares the [captured rows](camera-input.json) to the shift totals, checks the recorded [motion](motion.json) and [video metadata](encoded.json), and validates the example source files by SHA-256. Four deliberately altered inputs fail the corresponding checks. They substitute the full shift for the recent list, change one failure reason, move the cursor off its button and crop a column. The [five test results](verify-tests.log) include the unchanged example.

This is a consistency check on saved measurements. It does not read text from a video or rerun the commercial skill. For the original run we also opened the encoded film, checked the two click transitions and tested the local player at two widths. No automatic skill selection test, independent assistant comparison, customer installation or purchase was involved. Here is the [public launch video guide](https://tastestack.dev/learn/claude-code-launch-video-skill) for a different project.
