# Clean Lower Third

Composable block providing a reusable `lower_third` composition (`params`: `name`, `role`) and text styles (`lt_name`, `lt_role`).

## Usage

Merge into any project:

```sh
dukcut templates add lower-third-clean project.json --set accent=#22c55e
```

Then place it anywhere on a video track with `dukcut edit`:

```sh
dukcut edit project.json '{"op":"add_clip","track":"titles","clip":{"id":"lt_guest","composition":"lower_third","start":5,"duration":4,"params":{"name":"Carlos Vega","role":"Staff Engineer"}}}'
```
