import re
import time


def test_range(pattern, range_min=0, range_max=1_000_000):
    compiled_pattern = re.compile(pattern)

    # Basic validation of the configured bounds
    if not (isinstance(range_min, int) and isinstance(range_max, int)):
        raise TypeError("range_min and range_max must be integers")
    if range_min < 0:
        raise ValueError("range_min must be >= 0")
    if range_max < range_min:
        raise ValueError("range_max must be >= range_min")

    matched = []
    rejected = []
    start = time.perf_counter()
    for i in range(range_min, range_max + 1):
        s = str(i)
        if compiled_pattern.fullmatch(s):
            matched.append(i)
        else:
            rejected.append(i)

    m_ranges = compress_ranges(matched)
    r_ranges = compress_ranges(rejected)

    print("Pattern:", pattern)
    print()
    print(f"Matched count: {len(matched):,}")
    print("Matched ranges:")
    for r in fmt_ranges(m_ranges):
        print(" ", r)
    print(f"\nRejected count: {len(rejected):,}")
    print("Rejected ranges:")
    for r in fmt_ranges(r_ranges):
        print(" ", r)
    end = time.perf_counter()
    elapsed_ms = int((end - start) * 1000)
    print(f"\nTotal run time: {elapsed_ms:,} ms")


def compress_ranges(sorted_nums):
    if not sorted_nums:
        return []
    ranges = []
    start = prev = sorted_nums[0]
    for n in sorted_nums[1:]:
        if n == prev + 1:
            prev = n
        else:
            ranges.append((start, prev))
            start = prev = n
    ranges.append((start, prev))
    return ranges


def fmt_ranges(ranges):
    # format numbers with thousand separators for easier reading
    # add spaces around the hyphen in ranges for improved readability
    return [f"{a:,}" if a == b else f"{a:,} - {b:,}" for a, b in ranges]


if __name__ == "__main__":
    pattern = input("Enter the regex pattern to test: ")
    test_min_num = int(input("Enter the minimum number to test (default 0): ") or "0")
    test_max_num = int(input("Enter the maximum number to test (default 1,000,000): ") or "1_000_000")

    print()
    test_range(pattern, test_min_num, test_max_num)
