"""Retrieves values from a structure"""
from typing import List

import re


def parse_path(path: str) -> List:
    """Returns path as a list.  Numeric values are cast as integers"""
    path_list = re.split(r'\.|\[|\]\.', path)
    return [int(p) if p.isnumeric() else p for p in path_list]


def get_value(obj: dict, path: str):
    """Get the value for a path in a results structure
    returned by earthaccess.search_datasets or earthaccess.search_data.

    Arguments
    ---------
    obj : results objects - currently just a nested dictionary
    path : a string containing the path to a value.  Can
           be a full path or partial path

    Returns
    -------
    value that could be a scalar, list or dict

    Example
    -------
    > results = earthaccess.search_data(
                    short_name="MOD10A1",
                    count=10,
                    )

    > get_value(results[0], "umm.DataGranule.DayNightFlag")
      'Day'
    """
    for p in parse_path(path):
        obj = obj[p]
    return obj
