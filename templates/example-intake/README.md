# Example intake folder

This folder shows one complete, valid intake item synthesized from raw video.
A real one lives at `intake/<YYYY>/<MM>/<intake-id>-<slug>/`; this one would be
`intake/2026/12/20261227-001-three-pass-code-review-prompts/`.
If the incoming item is already an article, do not follow this synthesis
example: archive the original and send it straight to `rmesa19/articles`
for processing (see `AGENTS.md`).

```
example-intake/
├── manifest.json                 intake ID, source, content hash, status, destinations, routing record
├── analysis.md                   the submitted context and analysis, transcript pointer, keyframe notes
├── article.md                    the finished article, ready for rmesa19/articles
└── raw/
    ├── transcript.txt            small text stays readable
    ├── keyframes/*.png           small images stay readable
    └── encoded/
        ├── media-manifest.json   names, sizes, method and SHA-256 of the original and every part
        └── three-pass-review-clip.mp4.part001
```

The clip is tiny, so it would not normally be packed (only files over 25 MB
are). It was packed with `--file` so the template shows `raw/encoded/`.
Rebuild it with `python3 scripts/unpack_media.py templates/example-intake`.

`scripts/build_index.py --check` validates this folder with the same rules as
real intake folders (except the folder path), and leaves it out of the index.
The creator, URL and video are fictional.
