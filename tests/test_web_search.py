"""Test Web Search Tool"""

import pytest
from agent_boiler_plate.tools.web_search import WebSearchTool


def test_web_search_validate():
    tool = WebSearchTool()
    assert tool.validate({"query": "test"})
    assert not tool.validate({"q": "test"})


def test_web_search_run():
    tool = WebSearchTool()
    result = tool.run({"query": "python"})
    assert isinstance(result, str)