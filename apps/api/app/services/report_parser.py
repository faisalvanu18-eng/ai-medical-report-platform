from __future__ import annotations

import re
from typing import Any


# ---------------------------------------------------------------------------
# NUMBER PATTERNS
# ---------------------------------------------------------------------------
# Supports: 15, 15.5, 15,5, .5, 0.92, -2.5, -0,7
# The parser normalizes commas to dots before float conversion.

NUMBER = r"-?(?:\d+(?:[.,]\d+)?|\.\d+)"


def normalize_number_text(text: str) -> str:
    """
    Normalize OCR artifacts and decimal notation in a line of text.
    - Comma as decimal separator: 12,5 -> 12.5
    - Spaces around decimals: 12 . 5 -> 12.5
    - Full-width symbols to ASCII
    - Various dash types to standard hyphen
    """
    replacements = {
        "\u2264": "<=",
        "\u2265": ">=",
        "\uff1c": "<",
        "\uff1e": ">",
        "\u2212": "-",
        "\u2013": "-",
        "\u2014": "-",
        "\uff0c": ",",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    # Fix spaces around decimal points: "12 . 5" -> "12.5"
    text = re.sub(r"(\d)\s*\.\s*(\d)", r"\1.\2", text)

    # Fix spaces around decimal commas: "12 , 5" -> "12,5"
    text = re.sub(r"(\d)\s*,\s*(\d)", r"\1,\2", text)

    # Convert decimal commas to dots: "12,5" -> "12.5"
    # Only when it looks like a decimal (1-3 digits after comma)
    text = re.sub(r"(\d),(\d{1,3})(?!\d)", r"\1.\2", text)

    # Normalize whitespace
    text = re.sub(r"[ \t]+", " ", text)

    return text.strip()


def parse_number(value: str) -> float:
    """Parse a number string, handling comma decimals."""
    value = value.strip().replace(",", ".")
    # Remove thousands separators (e.g., 1.000.000 -> only keep last dot)
    parts = value.split(".")
    if len(parts) > 2:
        # Treat all dots except last as thousands separators
        integer_part = "".join(parts[:-1])
        value = f"{integer_part}.{parts[-1]}"
    return float(value)


# ---------------------------------------------------------------------------
# REFERENCE RANGE DETECTION
# ---------------------------------------------------------------------------

# Patterns for reference ranges (ordered by specificity)
RANGE_PATTERNS = [
    # X - Y or X to Y
    re.compile(
        rf"({NUMBER})\s*(?:-|–|—|to)\s*({NUMBER})",
        re.IGNORECASE,
    ),
    # >= X or <= X
    re.compile(rf"(>=|<=)\s*({NUMBER})"),
    # > X or < X
    re.compile(rf"(>|<)\s*({NUMBER})"),
]


def find_reference_range(text: str) -> tuple[str, int, int] | None:
    """Find a reference range pattern in the text."""

    # Try range pattern first (X - Y)
    match = re.search(
        rf"({NUMBER})\s*(?:-|–|—|to)\s*({NUMBER})",
        text,
        re.IGNORECASE,
    )
    if match:
        # Validate it looks like a range (second > first)
        try:
            low = parse_number(match.group(1))
            high = parse_number(match.group(2))
            if high >= low:
                return (match.group(0), match.start(), match.end())
        except ValueError:
            pass

    # >= X / <= X
    match = re.search(rf"(>=|<=)\s*({NUMBER})", text)
    if match:
        return (match.group(0), match.start(), match.end())

    # > X / < X
    match = re.search(rf"(>|<)\s*({NUMBER})", text)
    if match:
        return (match.group(0), match.start(), match.end())

    return None


# ---------------------------------------------------------------------------
# STATUS CALCULATION
# ---------------------------------------------------------------------------

def calculate_status(value: float, reference_range: str) -> str:
    """Determine if value is NORMAL, LOW, HIGH, or NEEDS_REVIEW."""
    ref = normalize_number_text(reference_range)

    # >= X
    match = re.fullmatch(rf">=\s*({NUMBER})", ref)
    if match:
        minimum = parse_number(match.group(1))
        return "NORMAL" if value >= minimum else "LOW"

    # > X
    match = re.fullmatch(rf">\s*({NUMBER})", ref)
    if match:
        minimum = parse_number(match.group(1))
        return "NORMAL" if value > minimum else "LOW"

    # <= X
    match = re.fullmatch(rf"<=\s*({NUMBER})", ref)
    if match:
        maximum = parse_number(match.group(1))
        return "NORMAL" if value <= maximum else "HIGH"

    # < X
    match = re.fullmatch(rf"<\s*({NUMBER})", ref)
    if match:
        maximum = parse_number(match.group(1))
        return "NORMAL" if value < maximum else "HIGH"

    # X - Y range
    match = re.fullmatch(
        rf"({NUMBER})\s*(?:-|–|—|to)\s*({NUMBER})",
        ref,
        re.IGNORECASE,
    )
    if match:
        minimum = parse_number(match.group(1))
        maximum = parse_number(match.group(2))
        if value < minimum:
            return "LOW"
        if value > maximum:
            return "HIGH"
        return "NORMAL"

    return "NEEDS_REVIEW"


# ---------------------------------------------------------------------------
# UNIT DETECTION
# ---------------------------------------------------------------------------

COMMON_UNITS = re.compile(
    r"""
    (?:
        [gG]/[dD][lL]|mg/[dD][lL]|mg/L|µg/[dD][lL]|µg/L|ng/[dD][lL]|ng/mL|
        pg/mL|IU/[mL]L|U/L|mU/L|mmol/L|µmol/L|nmol/L|pmol/L|
        mEq/L|cells/µL|cells/cumm|x10[³3]/µL|x10[⁶6]/µL|
        10\^3/uL|10\^6/uL|
        thou/cumm|mill/cumm|Lakh/cumm|
        %|fl|fL|pg|g%|gm/dL|gm%|
        mm/hr|mm/1st\s*hr|seconds|sec|
        lakhs/cumm|thousands/cumm|millions/cumm
    )
    """,
    re.VERBOSE | re.IGNORECASE,
)


def find_unit(text: str) -> str:
    """Try to extract a unit from text."""
    match = COMMON_UNITS.search(text)
    if match:
        return match.group(0).strip()

    # Fallback: first word-like token
    token_match = re.match(
        r"([A-Za-zµμ/%^0-9.\-]+(?:/[A-Za-zµμ0-9]+)?)",
        text.strip(),
    )
    if token_match:
        candidate = token_match.group(1)
        # Don't return things that look like numbers
        if not re.fullmatch(r"-?[\d.,]+", candidate):
            return candidate

    return ""


# ---------------------------------------------------------------------------
# LINE PARSING
# ---------------------------------------------------------------------------

# Patterns to ignore (metadata, not lab results)
IGNORED_PATTERNS = [
    re.compile(r"^page\b", re.IGNORECASE),
    re.compile(r"^report\b", re.IGNORECASE),
    re.compile(r"^patient\b", re.IGNORECASE),
    re.compile(r"^name\b", re.IGNORECASE),
    re.compile(r"^age\b", re.IGNORECASE),
    re.compile(r"^sex\b", re.IGNORECASE),
    re.compile(r"^date\b", re.IGNORECASE),
    re.compile(r"^registered\b", re.IGNORECASE),
    re.compile(r"^received\b", re.IGNORECASE),
    re.compile(r"^referred\b", re.IGNORECASE),
    re.compile(r"^reported\b", re.IGNORECASE),
    re.compile(r"^lab\b", re.IGNORECASE),
    re.compile(r"^laboratory\b", re.IGNORECASE),
    re.compile(r"^sample\b", re.IGNORECASE),
    re.compile(r"^specimen\b", re.IGNORECASE),
    re.compile(r"^barcode\b", re.IGNORECASE),
    re.compile(r"^sr\.?\s*no\b", re.IGNORECASE),
    re.compile(r"^\d+\s*$"),
]


def is_ignored_line(text: str) -> bool:
    for pattern in IGNORED_PATTERNS:
        if pattern.search(text):
            return True
    return False


def parse_line(line: str) -> dict[str, Any] | None:
    """
    Parse a single line from an OCR-extracted lab report.

    Expected formats:
    - "Test Name    12.5    10.0 - 15.0    mg/dL"
    - "Hemoglobin 14,2 g/dL 13.0-17.0"
    - "WBC Count 8.5 4.0 - 11.0 thou/cumm"
    """
    original_line = line.strip()
    if not original_line:
        return None

    text = normalize_number_text(original_line)

    if len(text) < 5:
        return None

    # Find reference range
    reference = find_reference_range(text)
    if reference is None:
        return None

    reference_range, ref_start, ref_end = reference

    # Find all numbers before the reference range
    before_reference = text[:ref_start]

    # Get all number matches before reference
    value_matches = list(
        re.finditer(rf"(?<![.\d])({NUMBER})(?![.\d])", before_reference)
    )

    if not value_matches:
        return None

    # The last number before reference is typically the result value
    value_match = value_matches[-1]

    try:
        value = parse_number(value_match.group(1))
    except ValueError:
        return None

    # Everything before the value is the test name
    test_name_raw = before_reference[: value_match.start()].strip()

    # Clean trailing punctuation and separators
    test_name = re.sub(r"[\s,:;|.]+$", "", test_name_raw).strip()

    if not test_name or len(test_name) < 2:
        return None

    if is_ignored_line(test_name):
        return None

    # Calculate status
    status = calculate_status(value, reference_range)

    # Find unit — look after the reference range
    after_reference = text[ref_end:].strip()
    unit = find_unit(after_reference)

    # Also check between value and reference for unit
    if not unit:
        between = text[value_match.end(): ref_start].strip()
        unit = find_unit(between)

    return {
        "test_name": test_name,
        "value": value,
        "unit": unit,
        "reference_range": reference_range,
        "status": status,
        "confidence": 92 if status != "NEEDS_REVIEW" else 65,
        "needs_review": status == "NEEDS_REVIEW",
        "raw_line": original_line,
    }


# ---------------------------------------------------------------------------
# MAIN PARSER
# ---------------------------------------------------------------------------

def parse_report(text: str) -> list[dict[str, Any]]:
    """Parse a full OCR-extracted report into structured results."""
    results: list[dict[str, Any]] = []

    text = text.replace("\r\n", "\n").replace("\r", "\n")

    for raw_line in text.split("\n"):
        line = raw_line.strip()
        if not line:
            continue

        result = parse_line(line)
        if result is not None:
            results.append(result)

    return results
