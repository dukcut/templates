# Kinetic Chapter Title Card

Composable block providing a reusable `chapter_card` composition (`params`: `number`, `heading`) and its styles (`chapter_num`, `chapter_heading`).

## Usage

```sh
dukcut templates add title-card-kinetic project.json --set accent=#10b981
dukcut edit project.json '{"op":"add_clip","track":"titles","clip":{"id":"ch2","composition":"chapter_card","start":30,"duration":3.5,"params":{"number":"02","heading":"Live Demo"}}}'
```
