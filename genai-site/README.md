# GenAI Smart Solutions website (genaismartsolutions.com)

A separate static site in this repo. `dist/` is what gets served; `src/build.py` regenerates it.

- Edit content in `src/build.py`, contact details and domain in `src/site.json`, then run `python3 src/build.py`.
- Placeholders (fees, dates, team, testimonials, clients, UAE address) show with a dashed underline. Replace them before launch.
- Forms use Netlify Forms (enquiry, newsletter). Turn on form detection in Netlify.

## Sample work pages
- `src/samples.py` has the text of the Sample work page, the five demo projects and the book list. `src/prompts.py` has the 20 teacher prompts.
- Demo projects must stay labelled as demos. Add a book's `amazon` link (Amazon.com only) once its page is confirmed.
- After a change to the prompts or the product brief, run `python3 samples/make_pdfs.py`. After a change in `samples/paper-team`, run `python3 samples/make_zip.py`. The n8n file comes from `python3 samples/make_n8n_workflow.py`.
- Tests: `node tests/assistant.test.js`, and `python test_paper_team.py` in `samples/paper-team` (needs CrewAI).

## Deploy on Netlify
1. Add new site > Import from Git > this repo, branch `main`.
2. Base directory: `genai-site` (publish `dist`, no build command; `genai-site/netlify.toml` sets this).
3. Add the domain www.genaismartsolutions.com as primary (Netlify adds genaismartsolutions.com too). If you also own genaismartsolutions.in, add it as an alias: `dist/_redirects` sends it to https://www.genaismartsolutions.com.
