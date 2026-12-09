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

Each activity embeds its styles, scripts, data, and SVG illustrations. It runs
offline without accounts, external dependencies, or persistent response storage.
The toolkit page uses Google Fonts, with local fallback fonts. The ZIP contains
the toolkit index and all seven activity files; activity links work after extraction.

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
