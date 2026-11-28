"""Create the schema of the pydantic defined experiment definition.

Writes the result to 'schema.json.'
"""

import json

from releso.base_parser import BaseParser

with open("schema.json", "w") as f:
    json.dump(BaseParser.model_json_schema(), f, indent=2)
