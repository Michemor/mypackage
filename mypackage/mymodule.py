def top_n(items, n):
    """
    Return the top n items from the list.

    Args:
        items (list): A list of items to be sorted.
        n (int): The number of top items to return.
    Returns:
        list: A list of the top n items sorted in descending order.
    
    Example:
        >>> top_n([5, 2, 9, 1, 5, 6], 3)
        [9, 6, 5]
    
    """
    return sorted(items, reverse=True)[:n]