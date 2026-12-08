# Minimal Intro Bumper

3-second animated opening bumper designed to prepend cleanly onto any video.

## Usage

Prepend onto an existing project (shifts existing clips and markers forward by 3s):

```sh
dukcut templates add intro-minimal project.json --at 0 --ripple \
  --set eyebrow="TUTORIAL" --set title="Ship Faster"
```
