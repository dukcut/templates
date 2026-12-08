# Social Quote Card (1:1)

8-second animated typographic quote card for LinkedIn, X, and Instagram.

## Batch generation

Pass a JSON list to `--vars` to render a whole series of quote cards from one command:

```sh
dukcut templates use social-quote-card --vars quotes.json -o 'cards/{{index}}.json'
```
