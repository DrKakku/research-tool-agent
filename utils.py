import json
from typing import re

from models import ResearchResponse


def parse_to_research_response(parser,text: str):
    # First try the existing parser (works when model output is complete)
    try:
        return parser.parse(text)
    except Exception:
        # Fallback: extract JSON object from text
        m = re.search(r"\{.*\}", text, re.S)
        if not m:
            raise  # nothing to parse
        obj = json.loads(m.group(0))
        # Ensure required fields exist without changing ResearchResponse
        obj.setdefault("sources", [])
        obj.setdefault("tools_used", [])
        # Validate using the Pydantic model (supports v2 and v1)
        if hasattr(ResearchResponse, "model_validate"):
            return ResearchResponse.model_validate(obj)
        return ResearchResponse.parse_obj(obj)