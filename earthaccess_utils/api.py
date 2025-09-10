"""API for earthaccess_utils"""

from typing import (
    Any,
    Dict,
    List,
    Union,
    )

import re

from .inspect import print_dict_structure, print_dict_structure_compact
from .get import get_value


def print_structure(
        obj: Dict,
        compact: bool = False,
        indent: int = 0,
        key: str = "") -> None:
    """Print structure of data structure returned by
    `earthaccess.search_datasets` or `earthaccess.search_data`.

    Parameters:
        obj: a dictionary object returned by `earthaccess.search_datasets`
             or `earthaccess.search_data`.
        compact: print a compact version showing on paths
        indent: number of indents to use for printing
        key: key to start with

    Returns:
        Prints to stdout
    """

    if not isinstance(obj, dict):
        print(f"Expects dictionary object got {type(obj)} instead")

    if compact:
        print_dict_structure_compact(obj, path=key)
    else:
        print_dict_structure(obj, indent=indent, key=key)

    return None


def get(obj: Union[Dict, List], path: str) -> Any:
    """Get value pointed to by path.

    Parameters:
        obj: a dictionary object or list returned by by
             `earthaccess.search_datasets` or `earthaccess.search_data`.
             If `obj` is a list, the first item in path must be a
             list index, e.g. "[0]..."
        path: a string representation of a path to value.  String
              representations are returned by `earthaccess_utils.print_dict_structure`
              with `compact=True`.  E.g. "umm.Platforms[0].ShortName".

    Returns:
        Value pointed to by path.

    Example:
        ```python
        granules = earthaccess.search_data(
                       short_name="MOD10A1",
                       count=10,
                       )

        earthaccess_utils.get_value(granules[0], "umm.Platforms[0].ShortName")
        'Terra'
        ```
    """

    if isinstance(obj, list):
        if not re.search(r'^[\d+]', path):
            print("obj is list but path does not start with index")
            return None

    return get_value(obj, path)
