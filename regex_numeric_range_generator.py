def generate_numeric_range_regex(min_val, max_val):
    """
    Generate a compact regex pattern that matches integers within a range
    [min_val, max_val] inclusive. Only non-negative integers are supported.
    """
    if type(min_val) is not int or type(max_val) is not int:
        raise TypeError("Bounds must be integers")
    if min_val > max_val:
        raise ValueError("min_val must be <= max_val")
    if min_val < 0 or max_val < 0:
        raise ValueError("Only non-negative integers supported")

    def build_same_length(low, high):
        # low and high are strings of equal length
        L = len(low)
        if L == 0:
            return [""]
        # if full range of this length (all zeros .. all nines) -> use \d{L}
        if low == "0" * L and high == "9" * L:
            return [f"\\d{{{L}}}"]

        if L == 1:
            if low == high:
                return [low]
            return [f"[{low}-{high}]"]

        if low[0] == high[0]:
            suffixes = build_same_length(low[1:], high[1:])
            return [low[0] + s for s in suffixes]

        patterns = []
        first = int(low[0])
        last = int(high[0])

        # Only digits strictly between the endpoints have unrestricted suffixes.
        rest = L - 1
        for suffix in build_same_length(low[1:], "9" * rest):
            patterns.append(low[0] + suffix)

        if last - first >= 2:
            middle = str(first + 1) if last - first == 2 else f"[{first+1}-{last-1}]"
            patterns.append(middle + (r"\d" if rest == 1 else rf"\d{{{rest}}}"))

        for suffix in build_same_length("0" * rest, high[1:]):
            patterns.append(high[0] + suffix)

        return patterns

    all_patterns = []
    min_len = len(str(min_val))
    max_len = len(str(max_val))
    for L in range(min_len, max_len + 1):
        lower = max(min_val, 0 if L == 1 else 10 ** (L - 1))
        upper = min(max_val, 10 ** L - 1)
        all_patterns.extend(build_same_length(str(lower), str(upper)))

    # Stable ordering by regex source length, then alphabetically.
    all_patterns = sorted(set(all_patterns), key=lambda x: (-len(x), x))
    return "|".join(all_patterns)


if __name__ == "__main__":
    min_num = int(input("Enter the range's minimum number: "))
    max_num = int(input("Enter the range's maximum number: "))

    regex_pattern = generate_numeric_range_regex(min_num, max_num)

    print()
    print(f"Range: {min_num:,} - {max_num:,}")
    print("Generated pattern:", regex_pattern)
