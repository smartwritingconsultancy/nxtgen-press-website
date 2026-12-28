"""Tests with a stand-in model and saved lookups, so no API key or internet is needed. Run: python test_paper_team.py"""
import json
import pathlib

from crewai import BaseLLM

import paper_team
from reference_check import check, references

PAPER = pathlib.Path(__file__).with_name("sample_paper.txt").read_text(encoding="utf-8")


def found(title, year, family):
    return lambda _: [{"DOI": "10.1/x", "title": [title], "issued": {"date-parts": [[year]]}, "author": [{"family": family}]}]


class StandIn(BaseLLM):
    """Answers with a fixed line and calls the reference tool when it is offered."""
    seen: list = []

    def supports_function_calling(self):
        return False

    def call(self, messages, tools=None, callbacks=None, available_functions=None, from_task=None, from_agent=None, response_model=None):
        text = messages if isinstance(messages, str) else "\n".join(str(m.get("content")) for m in messages)
        self.seen.append(text)
        if "check_references" in text and "Observation:" not in text.split("Begin!")[-1].split("Current Task:")[-1]:
            return "Thought: I will look them up.\nAction: check_references\nAction Input: {}"
        return "Thought: I now know the final answer\nFinal Answer: stand-in answer"


refs = references(PAPER)
assert len(refs) == 5
freeman = "Active learning increases student performance in science, engineering, and mathematics"
assert check(refs[2], found(freeman, 2012, "Freeman"))[0] == "Found"
assert check(refs[2], found(freeman, 2014, "Freeman"))[0] == "Check details"
assert check(refs[2], found(freeman, 2012, "Smith"))[0] == "Check details"
assert check(refs[4], found(freeman, 2014, "Freeman"))[0] == "Not found"
assert check(refs[4], lambda _: [])[0] == "Not found"

paper_team.check_references = lambda paper: "5. Not found: LOOKUP RESULT"
llm = StandIn(model="stand-in")
result = paper_team.build(PAPER, llm).kickoff(inputs={"paper": PAPER})
assert [o.raw for o in result.tasks_output] == ["stand-in answer"] * 3
assert "Two class sections (62 and 58 students)" in llm.seen[0], "the reader must receive the paper"
assert any("LOOKUP RESULT" in t for t in llm.seen), "the checker must receive the tool result"
print("All tests passed")
