from pretty_print import print_header
from regex_numeric_range_generator import generate_numeric_range_regex
from regex_numeric_range_tester import test_range


def invert_range_pattern(range_pattern):
    """Match complete digit runs outside a generated range."""
    return rf'(?<!\d)(?!(?:{range_pattern})(?!\d))\d+(?!\d)'


if __name__ == "__main__":
    min_num = int(input("Enter the minimum number of the range to be inverted/excluded: "))
    max_num = int(input("Enter the maximum number of the range to be inverted/excluded: "))

    range_pattern = generate_numeric_range_regex(min_num, max_num)

    test_min_num = int(input("Enter the minimum number to test (default 0): ") or "0")
    test_max_num = int(input("Enter the maximum number to test (default 1,000,000): ") or "1000000")

    print_header("Original")
    test_range(range_pattern, test_min_num, test_max_num)

    print_header("Inverted/Excluded")
    test_range(invert_range_pattern(range_pattern), test_min_num, test_max_num)
