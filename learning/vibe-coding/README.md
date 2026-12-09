# Vibe-Coding Classroom

[Open the toolkit](https://mguhlin.github.io/learning/vibe-coding/).

Seven illustrated classroom examples, each with a working activity, standalone
HTML download, and customization prompt. The toolkit is listed under Learning in
the main project directory.

- Shadow Detective: science exit ticket
- Fraction Garden: math exit ticket
- Matter Model Sort: science classification
- Source Sense: observation, opinion, and prediction
- Fieldwork Ready: investigation planning checklist
- Revision Studio: writing revision checklist
- Schoolyard Habitat Planner: resource-budget simulation

The toolkit uses the [Nepantla Innovation website colors and type](https://nepantlainnovation.com/branding/): navy and ocean blue, silver, white, Georgia headings, and Aptos/Segoe UI body text.

Each activity embeds its styles, scripts, data, SVG models, and its own photorealistic cover image. It runs
offline without accounts, external dependencies, or persistent response storage.
No remote fonts are loaded. The ZIP contains the toolkit index, all seven activity
files, and the seven optimized WebP photographs used by the index; links and
images work after extraction. The activities need no companion image files.

The seven photographs were made with the built-in image-generation tool and
depict fictional classroom settings. [Exact generation prompts](src/image-prompts.json)
and final images in [images/](images/) are retained with the source. Mathematical
and scientific models remain precise SVGs for the questions.

Edit the activity content and SVG helpers in `scripts/build-vibe-coding.py`, and
the shared sources in `learning/vibe-coding/src/`. Run:

```sh
python3 scripts/build-vibe-coding.py
python3 scripts/build.py
npm test
```

The generator produces committed HTML files and a reproducible ZIP. The browser
checks cover feedback, scoring, sorting corrections, checklists, blank printing,
the simulation budget, keyboard use, local-file operation, downloads, and mobile
layout. No maintenance timestamps are rendered.
