# NIJISET journal website (nxtgenjournals.com)

Website of the *NxtGen International Journal of Intelligent Systems and Emerging Technologies* (NIJISET),
published by NxtGen Skills and Research Press. A separate static site in this repo: `dist/` is what gets
served, `src/build.py` regenerates it. No OJS or paid hosting is needed.

Pages: home, aims & scope, editorial board, join (invitation to editors, board members and reviewers, with a form), author guidelines, policies
(peer review, ethics, AI use, open access CC BY 4.0, copyright, APC, corrections, archiving, privacy),
submit (form with file upload, or email), current issue, archives, contact, 404.

## Editing

- Journal details in `src/site.json`: domain, editorial email, phone/WhatsApp, `eissn`, `frequency`,
  and the fees (`apc` is the short text; `apc_india` and `apc_abroad` fill the fee table).
  An empty value shows a dashed "to be announced" placeholder.
- Page text in `src/build.py`. Then run `python3 src/build.py`.
- Placeholders (board members, dates, template link, postal address, archiving service) show with a dashed
  underline. Replace them with real details only; never list a board member without their written consent.

## Invitation link

Share `https://nxtgenjournals.com/join`. Add `?role=` to preselect a role: `editor-in-chief`, `managing-editor`,
`associate-editor`, `advisory-board` or `reviewer`. When a member has agreed in writing, replace "Position open"
in `board()` with their real details. Link preview images are `dist/img/share-*.png`.

## Publishing an issue

1. Put each article PDF in `dist/pdf/`, e.g. `dist/pdf/v1i1/nijiset-v1i1-001.pdf`.
2. Add the issue to `src/issues.json` (newest issue becomes the current issue):

```json
[
  {
    "volume": 1, "issue": 1, "label": "January-June 2027", "published": "2027-06-30",
    "articles": [
      {
        "id": "nijiset-v1i1-001",
        "type": "Research article",
        "title": "Article title",
        "authors": [{"name": "Full Name", "affiliation": "Institution, Country", "orcid": "0000-0000-0000-0000"}],
        "abstract": "Abstract text.",
        "keywords": ["keyword one", "keyword two"],
        "pages": "1-12",
        "doi": "",
        "pdf": "pdf/v1i1/nijiset-v1i1-001.pdf",
        "received": "2027-01-10", "accepted": "2027-03-02", "published": "2027-06-30"
      }
    ]
  }
]
```

3. Run `python3 src/build.py`. Each article gets a page in `dist/article/` with Google Scholar
   (`citation_*`) meta tags, schema.org `ScholarlyArticle` markup, a citation and a PDF link; each issue
   gets a page in `dist/issue/`; the sitemap is updated. Commit and push.

## Forms

Netlify Forms: `submission` (with two file uploads, 8 MB limit per submission), `editorial-application`, `enquiry` and
`alerts`. Turn on form detection in Netlify, and add email notifications under Forms > Notifications.
Uploaded files are kept in the Netlify dashboard. Set `PREVIEW=1` when building a copy whose forms must not send.

## Deploy on Netlify

1. Add new site > Import from Git > this repo, branch `main`.
2. Base directory: `journal-site` (publish `dist`, no build command; `journal-site/netlify.toml` sets this).
3. Add the domain `nxtgenjournals.com` as primary, and `www.nxtgenjournals.com` (Netlify redirects it to the bare domain).
4. `editor@nxtgenjournals.com` and `info@nxtgenjournals.com` forward to the team mailbox through Cloudflare Email
   Routing. Change them in Cloudflare, not at the domain registrar.
