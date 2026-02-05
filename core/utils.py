# General utility functions


def path_to_string(path):
    """
    Convert a path list to a string format.
    
    Args:
        path: list of node labels, e.g., ['A', 'B', 'C']
    
    Returns:
        str: path string, e.g., 'A->B->C'
    """
    return "->".join(path)


def string_to_path(path_string):
    """
    Convert a path string to a list format.
    
    Args:
        path_string: path string, e.g., 'A->B->C'
    
    Returns:
        list: list of node labels, e.g., ['A', 'B', 'C']
    """
    return path_string.split("->")
