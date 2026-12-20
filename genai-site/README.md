# GenAI Smart Solutions website (genaismartsolutions.com)

A separate static site in this repo. `dist/` is what gets served; `src/build.py` regenerates it.

- Edit content in `src/build.py`, contact details and domain in `src/site.json`, then run `python3 src/build.py`.
- Placeholders (fees, dates, team, testimonials, clients, UAE address) show with a dashed underline. Replace them before launch.
- Forms use Netlify Forms (enquiry, newsletter). Turn on form detection in Netlify.

## Deploy on Netlify
1. Add new site > Import from Git > this repo, branch `main`.
2. Base directory: `genai-site` (publish `dist`, no build command; `genai-site/netlify.toml` sets this).
3. Add the domain www.genaismartsolutions.com as primary (Netlify adds genaismartsolutions.com too). If you also own genaismartsolutions.in, add it as an alias: `dist/_redirects` sends it to https://www.genaismartsolutions.com.
