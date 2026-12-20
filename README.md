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

## Domains

- Primary address: `https://www.nxtgenpress.com` (`SITE_URL` in `src/build.py`, used in canonical links, sitemap, robots.txt and schema.org). `nxtgenpress.com` redirects to www automatically on Netlify.
- `genaismartsolutions.com` and `genaismartsolutions.in` (with and without www) are Netlify domain aliases. `dist/_redirects` sends their home page to `/genai.html` and any other path to the same path on the main site.

## Before or soon after launch

- Replace the dashed-underlined placeholders: prices, ISBNs, office address, team, testimonials, book catalogue.

## Forms

The manuscript submission, enquiry and newsletter forms use Netlify Forms (`data-netlify="true"`). Submissions appear in the Netlify dashboard under **Forms**, and you can add email notifications there. For a local preview with no Netlify, set `formsLive: false` in `dist/js/main.js`.
