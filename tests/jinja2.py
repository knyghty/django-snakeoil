from typing import Any
from typing import cast

from jinja2 import Environment

from snakeoil.jinja2 import get_meta_tags


def environment(**options: Any) -> Environment:
    env = Environment(**options)
    cast("dict[str, object]", env.globals)["get_meta_tags"] = get_meta_tags
    return env
