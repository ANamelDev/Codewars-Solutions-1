def even_or_odd(number: int) -> str:
    """
    Return 'Even' if the integer is even, otherwise return 'Odd'.
    """
    return "Even" if number % 2 == 0 else "Odd"


def number_to_string(num) -> str:
    """
    Convert a number to its string representation.
    """
    return str(num)


def no_space(text: str) -> str:
    """
    Remove all spaces from the input string and return the result.
    """
    return text.replace(" ", "")


def get_count(text: str) -> int:
    """
    Count the number of vowels (a, e, i, o, u) in the input string.
    Assumes the kata expects lowercase vowels; supports uppercase as well.
    """
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)


