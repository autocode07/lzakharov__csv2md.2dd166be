import string

def column_letter(index):
    """Returns the column letter in Excel format."""
    """TODO: Implement this function"""
    result = ""
    while index > 0:
        index -= 1  # Convert to 0-based
        result = string.ascii_uppercase[index % 26] + result
        index //= 26
    return result
