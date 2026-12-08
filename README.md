# dukcut templates

Official catalog of reusable project templates and composable building blocks for [dukcut](https://github.com/dukcut/dukcut).

Every template is a self-contained, declarative JSON definition with `$vars` placeholders that agents and humans can search, inspect, combine, and drop straight into a `project.json`.

## Quick start

```sh
# Search templates by keyword, kind, tag or aspect ratio
dukcut templates find "youtube lower third"
dukcut templates find --kind block --aspect 9:16
dukcut templates find --json

# Inspect variables, provided compositions/styles, recommended pairings and notes
dukcut templates show youtube-talking-head

# Start a new project combining a base template, overlay blocks and an outro
dukcut templates use youtube-talking-head \
  --with lower-third-clean \
  --with caption-karaoke-bold \
  --with look-cinematic-warm \
  --append outro-cta \
  --set title="How Programmatic Video Works" \
  --set speaker="Ana Ruiz" \
  -o project.json

# Merge a building block into an existing project (undoable with `dukcut undo`)
dukcut templates add lower-third-clean project.json
dukcut templates add intro-minimal project.json --at 0 --ripple
dukcut templates add outro-cta project.json --at end
```

## Two kinds of templates

- **`project`** — Complete `project.json` starters with canvas output, tracks, styles, markers, and optional variants (`vertical`, `square`). Start from one with `dukcut templates use`.
- **`block`** — Composable building blocks (lower thirds, intros, outros, caption styles, color looks, chapter cards) that carry any subset of `compositions`, `styles`, `tracks`, `markers`, and `variants`. Combine them with `--with` / `--append` or merge them into an existing project with `dukcut templates add`.

## Using your own template repository

Any GitHub repository (or local directory) with the same `index.json` + `templates/<id>/` layout works as a registry:

```sh
dukcut templates find --registry your-org/video-templates
dukcut templates add your-org/video-templates:brand-intro project.json --at 0 --ripple
```

## Contributing a template

1. Create `templates/<your-id>/` with:
   - `meta.json` — `id`, `name`, `kind` (`"project"` or `"block"`), `summary`, `description`, `tags`, `aspect`, `duration`, `pairs_with`, `author`.
   - `template.json` — valid dukcut project or block JSON (optionally with `$vars` defaults so it validates out of the box with no external media required).
   - `README.md` — concise usage and customization notes for humans and coding agents.
2. Regenerate the catalog index and validate:
   ```sh
   python3 scripts/build-index.py
   # Optional: validate every template with dukcut
   python3 scripts/build-index.py --validate
   ```
3. Open a pull request. CI checks that every template is valid JSON, follows the metadata contract, and matches `index.json`.

## License

Templates in this repository are released under the [MIT License](LICENSE) so you can freely use, modify, and combine them in any personal or commercial video project.
