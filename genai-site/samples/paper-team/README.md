# Research paper team (demo project)

Three AI agents read one paper: a **reader** takes notes, a **summariser** writes a one-page summary in plain
English, and a **reference checker** looks up every reference in Crossref. A person reads the report before using it.

This is a demo project by GenAI Smart Solutions. The paper in `sample_paper.txt` is invented for the demo.
Its reference list has real papers, one real paper with a wrong year, and one invented reference, to show what the checker finds.

## Run it
You need Python 3.10 to 3.13 and an API key from an AI model provider.

    pip install -r requirements.txt
    export MODEL=anthropic/claude-sonnet-5-6     # or another model that CrewAI supports
    export ANTHROPIC_API_KEY=your-key
    python paper_team.py sample_paper.txt

The report is saved as `report.md`. The AI provider charges for each run.

To check references only, with no AI model and no key:

    python reference_check.py sample_paper.txt

## Good to know
- "Not found" does not prove a reference is false. Books, theses and small journals are often missing from Crossref. Check these by hand.
- The checker compares the title, year and first author. It does not check that the reference supports the sentence that cites it.
- Do not upload unpublished or confidential papers unless your institution allows it.
