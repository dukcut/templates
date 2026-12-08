# Outro Call-to-Action Card

4-second closing subscribe / follow card designed to append cleanly to the end of any project.

## Usage

Append to an existing project:

```sh
dukcut templates add outro-cta project.json --at end \
  --set headline="See you in the next one" --set handle="@dukcut"
```

Or combine while creating a new project:

```sh
dukcut templates use youtube-talking-head --append outro-cta -o project.json
```
