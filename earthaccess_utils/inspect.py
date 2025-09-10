"""Utilities to print a data structure consisting of nested dictionaries and
list like objects
"""


def print_dict_structure(d, indent=0, key=None):
    """
    Recursively walks through a nested dictionary and prints its structure.

    Args:
        d: The dictionary to walk through
        indent: Current indentation level (for formatting)
        key: The key name (for nested dictionaries)
    """
    prefix = "  " * indent

    if key is not None:
        print(f"{prefix}{key}:")
        indent += 1
        prefix = "  " * indent

    if isinstance(d, dict):
        for k, v in d.items():
            if isinstance(v, dict):
                print_dict_structure(v, indent, k)
            elif isinstance(v, list):
                print(f"{prefix}{k}: [list with {len(v)} items]")
                # Optionally show structure of list items if they're
                # dictionaries
                for i, item in enumerate(v):
                    if isinstance(item, dict):
                        print(f"{prefix}  [{i}]:")
                        print_dict_structure(item, indent + 2)
                    else:
                        print(f"{prefix}  [{i}]: {type(item).__name__}")
            else:
                print(f"{prefix}{k}: {type(v).__name__}")
    else:
        print(f"{prefix}{type(d).__name__}")


def print_dict_structure_compact(d, path=""):
    """Alternative compact version that shows the full path to each value.

    Args:
        d : dictionary to walk
        path : starting path
    """

    if isinstance(d, dict):
        for k, v in d.items():
            current_path = f"{path}.{k}" if path else k
            if isinstance(v, dict):
                print_dict_structure_compact(
                    v,
                    current_path
                )
            elif isinstance(v, list):
                print(f"{current_path}: list[{len(v)}]")
                for i, item in enumerate(v):
                    if isinstance(item, dict):
                        print_dict_structure_compact(
                            item,
                            f"{current_path}[{i}]"
                        )
                    else:
                        print(f"{current_path}[{i}]: {type(item).__name__}")
            else:
                print(f"{current_path}: {type(v).__name__}")
