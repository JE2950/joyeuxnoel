# L'Évasion de Noël

A blocky Christmas escape room for Year 5 to 7 French, in two modes, with a PR worksheet to follow on.

- `index.html`: the 2D village map. Five cabins: Christmas words, the 20 -er verbs, personal pronouns, -er endings, and avoir and être. Each cabin gives a key digit; the gate needs the code and a sentence-building lock.
- `3d.html`: first-person 3D (built on the Les Mini-Jeux voxel engine). Three log cabins with five hiding places each, then the sleigh flies over the village. WASD and mouse, E to use, Esc to pause; on a tablet, the left stick and USE. Includes Word Blaster quick practice.
- `PR-worksheet-verbes-de-noel.pdf`: "La Nuit des Lutins". All 20 verbs, the endings table, Pip's diary with 20 gaps, pronouns, a padlock-code challenge and a writing task. Page 3 is La Boîte à Outils, a help page for every task (verb word bank, three-step method, pronoun and ending tables, watch-outs, padlock key, sentence starters). Page 4 has the answers. Both game modes link to it.

- `easy.html` and `easy2.html`: Mode facile, for much younger learners, built for iPad touch. Round 1: colour by numbers (un to cinq) that turns into a photo of the tree, a drag-to-find wordsearch, spot the difference, and a stocking sorter that fills Father Christmas's orders. Round 2: join the dots 1 to 20, an advent calendar of number words, counting to 20, and il / elle / ils / elles (plus je and tu) sleighs.
- `Easy-worksheet-joyeux-noel.pdf` and `Easy-worksheet-2-joyeux-noel.pdf`: the print-off easy sheets for each round, with answers on the last page. Rebuild them with `src/build_easy.py` and `src/build_easy2.py` (same fonts as below).

Christmas words come from the Linguascope Joyeux Noël worksheet; the verbs from the department's -er verb list.

Open `index.html` in a browser, or turn on GitHub Pages for this repo.

To rebuild the worksheet after editing `src/worksheet.html`: install `@fontsource/press-start-2p` and `@fontsource/vt323` with npm, then run `python3 src/build_worksheet.py <path to node_modules/@fontsource>` (needs Google Chrome).

## Backups

Before every push, the live version is saved as a branch named `backup/<date>-<label>`.
