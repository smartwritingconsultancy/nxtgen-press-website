# NxtGen Skills and Research Press & GenAI Smart Solutions website

A fast, static website (HTML, CSS and a little JavaScript). No framework and no build step is needed to deploy.

## Folders

- `dist/` is the finished website. Netlify serves this folder.
- `src/build.py` regenerates every HTML page in `dist/` from one shared template (header, footer, meta tags, schema.org markup).
- `netlify.toml` tells Netlify to publish `dist/`.

## Editing

- Page text: edit `src/build.py`, then run `python3 src/build.py`. It rewrites the HTML pages, `sitemap.xml` and `robots.txt` in `dist/`.
- Blog articles: write the text in `src/blog/<name>.md`, add a line to `ARTICLES` in `src/build.py`, then run the script.
- Styles: `dist/css/style.css`. Script and contact settings: `dist/js/main.js` (the `SITE` block).
- Commit and push to the branch Netlify watches; Netlify redeploys automatically.

## Domains

- Primary address: `https://nxtgenpress.com` (`SITE_URL` in `src/build.py`, used in canonical links, sitemap, robots.txt and schema.org). `www.nxtgenpress.com` redirects to it automatically on Netlify.
- GenAI Smart Solutions (genaismartsolutions.com) is a separate Netlify site built from `genai-site/`. Do not add its domains to this site.

## Before or soon after launch

- When GST registration is approved, update the GST wording and add the GST number on `terms.html` (in `src/build.py` here and in `genai-site/`).
- Replace the dashed-underlined placeholders: prices, ISBNs, team, testimonials, book catalogue.

## Forms

The manuscript submission, enquiry and newsletter forms use Netlify Forms (`data-netlify="true"`). Submissions appear in the Netlify dashboard under **Forms**, and you can add email notifications there. For a local preview with no Netlify, set `formsLive: false` in `dist/js/main.js`.
