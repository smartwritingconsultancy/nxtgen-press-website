# NxtGen Skills and Research Press & GenAI Smart Solutions website

A fast, static website (HTML, CSS and a little JavaScript). No framework and no build step is needed to deploy.

## Folders

- `dist/` is the finished website. Netlify serves this folder.
- `src/build.py` regenerates every HTML page in `dist/` from one shared template (header, footer, meta tags, schema.org markup).
- `netlify.toml` tells Netlify to publish `dist/`.

## Editing

- Page text: edit `src/build.py`, then run `python3 src/build.py`. It rewrites the HTML pages, `sitemap.xml` and `robots.txt` in `dist/`.
- Styles: `dist/css/style.css`. Script and contact settings: `dist/js/main.js` (the `SITE` block).
- Commit and push to the branch Netlify watches; Netlify redeploys automatically.

## Before or soon after launch

- Set `SITE_URL` in `src/build.py` to the real domain, then rebuild (used in canonical links, sitemap and schema.org).
- Replace the dashed-underlined placeholders: prices, ISBNs, office address, team, testimonials, book catalogue.

## Forms

The manuscript submission, enquiry and newsletter forms use Netlify Forms (`data-netlify="true"`). Submissions appear in the Netlify dashboard under **Forms**, and you can add email notifications there. For a local preview with no Netlify, set `formsLive: false` in `dist/js/main.js`.
