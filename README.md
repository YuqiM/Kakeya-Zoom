# The set that fools every zoom

**JSP-000015 · [MathDB #315983](https://mathdb.com/p/icb91b80e66d) · Exposition · [v1.0.0](https://github.com/YuqiM/Kakeya-Zoom/releases/tag/v1.0.0)**

A single compact countable set looks one-dimensional at every sufficiently fine resolution. What can a variable-size cover detect that every fixed grid misses?

[Read the illustrated essay](Essay.pdf) · [Watch or download the 1:59 film](https://raw.githubusercontent.com/YuqiM/Kakeya-Zoom/v1.0.0/Film.mp4) · [Offline lab](Lab.html) · [Lean exercises](Lesson.lean)

## Run the experiment

Download the [edition as a ZIP](https://github.com/YuqiM/Kakeya-Zoom/archive/refs/tags/v1.0.0.zip), extract it and open Lab.html in a modern browser. No network connection is needed. Compare the number of occupied bins at a single pixel width to the cost of covering each point with its own interval. Bit depth m gives width 2^−m. The second slider controls only the variable cover. Which number can be made arbitrarily small?

The [English transcript](narration.txt) and [WebVTT captions](Film.en.vtt) accompany the narrated film. It also has visible subtitles. Publication time in UTC is recorded on the GitHub release.

## Scope and credit

Section 9 of [Local smoothing for the Euclidean wave equation](https://github.com/openai/math/tree/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026) supplies the analytic input. The essay derives the Hausdorff dimension conclusion assuming that estimate. The one-dimensional teaching set contains no line segment.

The full result is presented as an external claim. These materials seek Exposition credit only and make no claim to the original solution, a full formalization, independent validation, peer review, committee selection or an award. Further references are on page five.

**Checked here.** Lean checks dyadic depth, telescoping, the length budget and scale costs. The lab counts occupied bins for 49 depths and compares the first 20 with explicit enumeration.

## Reproduce the checks

With elan, Git, curl, Python 3, Node.js 20+ and GNU coreutils installed, run these commands from the repository root.

```bash
sha256sum -c SHA256SUMS
lake exe cache get $(awk '/^import Mathlib[.]/{print $2}' Lesson.lean | sort -u)
bash verify.sh
```

The Lean toolchain and Mathlib revision are pinned. The verifier builds Lesson, reruns Lean with warnings as errors, compares [the axiom report](axioms.txt) for all 6 named theorems against the expected record and allows only propext, Classical.choice and Quot.sound. It then runs the calculation tests and an initial render with a mock canvas. For just the lab, run `node test.cjs`.

For optional media rebuilds use a separate copy. Run pdfLaTeX twice on [Essay.tex](Essay.tex) with Latin Modern, TikZ, fancyhdr and the indicated packages. The [renderer](make_film.py) uses Pillow, FFmpeg, DM Sans, Fraunces and DejaVu Sans. Set FONT_ROOT to the parent of the font directories shown in the script. The default render overwrites Film.mp4 with a silent captioned cut. To include narration give it a text file with the paths of two consecutive 56-second WAVs. Voice stems are excluded. Checksums identify the published files.

## Authorship and reuse

Yuqi Meng initiated the project, chose the Exposition track and directed publication. ChatGPT generated the mathematical exposition, examples, Lean exercises, software, tests, diagrams and film with synthetic narration. The verification described here is internal.

Code is distributed under [Apache 2.0](LICENSE). Original explanatory text, figures and film are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent rights apply. Third-party work retains its own terms.

