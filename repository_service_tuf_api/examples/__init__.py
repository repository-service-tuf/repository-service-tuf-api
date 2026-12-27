# SPDX-FileCopyrightText: 2026 Repository Service for TUF Contributors
#
# SPDX-License-Identifier: MIT

import json
from importlib.resources import files


def load_example(name: str) -> dict:
    """Read an OpenAPI example bundled with the API."""
    resource = files(__package__).joinpath(name)
    return json.loads(resource.read_text(encoding="utf-8"))
