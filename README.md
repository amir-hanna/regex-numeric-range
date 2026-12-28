# Regex Numeric Range

Generate a Python regular expression for an inclusive range of non-negative integers, invert it to exclude that range, or test a pattern of your own.

For example, **15 through 23** becomes `1[5-9]|2[0-3]`. The inverter lets you find numbers outside that interval while keeping longer numbers such as 150 intact.

## Quick start

Keep the three scripts and `pretty_print.py` in the same folder. The inverter uses this helper to print boxed headings. Run any of these commands with Python 3.10 or later. Only the standard library is needed.

| Command | What it does |
| --- | --- |
| `python regex_numeric_range_generator.py` | Prompts for two endpoints and prints the pattern. |
| `python regex_numeric_range_inverter.py` | Prints and tests both the original and inverted patterns. |
| `python regex_numeric_range_tester.py` | Tests a regex you paste at the prompt. |

On Windows you can use `py` in place of `python`. Enter numbers without thousands separators. Paste regexes directly, without quotes or enclosing slashes.

## Example

Run the inverter and enter `15`, `23`, `10`, and `30` at the four prompts. The first pair sets the range to exclude. The second pair sets the test interval.

| Pattern | Matched ranges | Count |
| --- | --- | ---: |
| Original | 15–23 | 9 |
| Inverted | 10–14 and 24–30 | 12 |

Press Enter at both test prompts to check 0 through 1,000,000. The tester checks each integer with `fullmatch`, groups consecutive results, and reports elapsed time. Large test intervals use more memory because the tester stores each result.

## Use from Python

```python
import re
from regex_numeric_range_generator import generate_numeric_range_regex
from regex_numeric_range_inverter import invert_range_pattern

pattern = generate_numeric_range_regex(37268, 81432)
assert re.fullmatch(pattern, "37268")
assert not re.fullmatch(pattern, "37267")

text = "37267 37268 81432 81433"
assert re.findall(rf"(?<!\d)(?:{pattern})(?!\d)", text) == ["37268", "81432"]
assert re.findall(invert_range_pattern(pattern), text) == ["37267", "81433"]
```

The generator returns an unanchored pattern. Use `re.fullmatch` for one input or group the alternatives and add digit boundaries as shown above when searching text. The inverter already includes those boundaries.

Use ordinary ASCII decimal integers without leading zeros. The inverter treats padded strings such as `015` as distinct from `15`. In text, signs, commas and decimal points separate digit runs. Python's `\d` also recognizes Unicode decimal digits by default. Pass `re.ASCII` for ASCII-only matching.

## Tests

Run `python -m unittest -v` from the project directory. The suite compares both patterns with integer comparisons, checks the interactive scripts and verifies the tester's summary.

## AI disclosure

The Python scripts, tests and GitHub Actions workflow were mostly generated with OpenAI ChatGPT.

## License

This project is released under the [MIT License](LICENSE).
