"""Tools Package"""

from . import web_search
from ..toolkit import registry

# Auto-register tools
registry.register(web_search.WebSearchTool)