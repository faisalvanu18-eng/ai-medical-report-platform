import re
from typing import Any


# =========================================================
# CANONICAL MEDICAL TEST DEFINITIONS
# =========================================================

TEST_DEFINITIONS = [
    {
        "name": "hemoglobin",
        "display": "Hemoglobin",
        "aliases": [
            "haemoglobin",
            "hemoglobin",
            "haemogiodin",
            "haemogiobin",
            "haemoglogin",
        ],
    },
    {
        "name": "rbc_count",
        "display": "RBC Count",
        "aliases": [
            "rbc count",
            "rbc",
        ],
    },
    {
        "name": "total_wbc_count",
        "display": "Total WBC Count",
        "aliases": [
            "total wbc count",
            "total white blood cell count",
            "total leucocyte count",
            "total leukocyte count",
            "total leucocyte",
            "tlc",
        ],
    },
    {
        "name": "platelet_count",
        "display": "Platelet Count",
        "aliases": [
            "platelet count",
            "platelets count",
            "platelet",
        ],
    },
    {
        "name": "packed_cell_volume",
        "display": "Packed Cell Volume (PCV)",
        "aliases": [
            "packed cell volume (pcv)",
            "packed cell volume",
            "pcv",
        ],
    },
    {
        "name": "mch",
        "display": "MCH",
        "aliases": [
            "mean corpuscular hb. (mch)",
            "mean corpuscular hb",
            "mean corpuscular haemoglobin",
            "mean corpuscular hemoglobin",
            "m.c.h",
            "mch",
            "micch",
        ],
    },
    {
        "name": "mcv",
        "display": "MCV",
        "aliases": [
            "mean corpuscular volume (mcv)",
            "mean corpuscular volume",
            "m.c.v",
            "mcv",
        ],
    },
    {
        "name": "mchc",
        "display": "MCHC",
        "aliases": [
            "mchc",
            "m.c.h.c",
        ],
    },
    {
        "name": "mpv",
        "display": "MPV",
        "aliases": [
            "mpv",
            "m.p.v",
        ],
    },
    {
        "name": "rdw_cv",
        "display": "RDW-CV",
        "aliases": [
            "rdw-cv",
            "rdw cv",
            "rdwcv",
            "rowcy",
        ],
    },
    {
        "name": "rdw_sd",
        "display": "RDW-SD",
        "aliases": [
            "rdw-sd",
            "rdw sd",
            "rdwsd",
            "row-sd",
        ],
    },

    # -----------------------------------------------------
    # Differential Count
    # -----------------------------------------------------

    {
        "name": "neutrophils",
        "display": "Neutrophils",
        "aliases": [
            "neutrophils",
            "neutrophis",
            "neutrophil",
        ],
    },
    {
        "name": "lymphocytes",
        "display": "Lymphocytes",
        "aliases": [
            "lymphocytes",
            "lympdocytes",
            "lymphocyte",
        ],
    },
    {
        "name": "eosinophils",
        "display": "Eosinophils",
        "aliases": [
            "eosinophils",
            "eosinophts",
            "eosinophil",
        ],
    },
    {
        "name": "monocytes",
        "display": "Monocytes",
        "aliases": [
            "monocytes",
            "monocyte",
        ],
    },
    {
        "name": "basophils",
        "display": "Basophils",
        "aliases": [
            "basophils",
            "bazophits",
            "basophil",
        ],
    },

    # -----------------------------------------------------
    # Absolute Counts
    # -----------------------------------------------------

    {
        "name": "absolute_neutrophils",
        "display": "Absolute Neutrophil Count",
        "aliases": [
            "absolute neutrophil count",
            "absolute neutrophils",
            "absolute neutrophil",
            "abs neutrophils",
        ],
    },
    {
        "name": "absolute_lymphocytes",
        "display": "Absolute Lymphocyte Count",
        "aliases": [
            "absolute lymphocyte count",
            "absolute lymphocytes",
            "absolute lymphocyte",
            "abs lymphocytes",
        ],
    },
    {
        "name": "absolute_eosinophils",
        "display": "Absolute Eosinophil Count",
        "aliases": [
            "absolute eosinophil count",
            "absolute eosinophils",
            "absolute eosinophil",
            "abs eosinophils",
        ],
    },
    {
        "name": "absolute_monocytes",
        "display": "Absolute Monocyte Count",
        "aliases": [
            "absolute monocyte count",
            "absolute monocytes",
            "absolute monocyte",
            "abs monocytes",
        ],
    },
    {
        "name": "absolute_basophils",
        "display": "Absolute Basophil Count",
        "aliases": [
            "absolute basophil count",
            "absolute basophils",
            "absolute basophil",
            "abs basophils",
        ],
    },

    # -----------------------------------------------------
    # Other
    # -----------------------------------------------------

    {
        "name": "esr",
        "display": "Erythrocyte Sedimentation Rate (ESR)",
        "aliases": [
            "erythrocyte sedimentation rate (esr)",
            "erythrocyte sedimentation rate",
            "esr",
        ],
    },
]


# =========================================================
# REFERENCE RANGE CORRECTIONS
# =========================================================

REFERENCE_CORRECTIONS = {
    "mchc": {
        "315-345": ("31.5-34.5", (31.5, 34.5)),
    },
    "mpv": {
        "75-15": ("7.5-15", (7.5, 15.0)),
    },
    "rdw_cv": {
        "116-140": ("11.6-14.0", (11.6, 14.0)),
    },
}


# =========================================================
# NORMALIZATION
# =========================================================

def normalize_line(line: str) -> str:
    """Normalize common OCR formatting problems."""

    replacements = {
        "Ã‚Â°": "-",
        "Ã¢â‚¬â€œ": "-",
        "Ã¢â‚¬â€": "-",
        "â€“": "-",
        "â€”": "-",
        "âˆ’": "-",
        "−": "-",
        "µ": "µ",
        "Âµ": "µ",
    }

    for old, new in replacements.items():
        line = line.replace(old, new)

    line = re.sub(r"\s+", " ", line)

    return line.strip()


# =========================================================
# TEST IDENTIFICATION
# =========================================================

def identify_test(
    line: str,
) -> tuple[dict[str, Any] | None, float]:

    normalized = line.lower().strip()

    candidates: list[tuple[int, int, dict[str, Any]]] = []

    for definition in TEST_DEFINITIONS:
        for alias in definition["aliases"]:

            alias_lower = alias.lower()
            position = normalized.find(alias_lower)

            if position >= 0:
                candidates.append(
                    (
                        len(alias_lower),
                        position,
                        definition,
                    )
                )

    if not candidates:
        return None, 0.0

    # Prefer:
    # 1. Longest / most specific alias
    # 2. Earliest occurrence
    candidates.sort(
        key=lambda item: (-item[0], item[1])
    )

    definition = candidates[0][2]

    return definition, 0.95


# =========================================================
# NUMERIC EXTRACTION
# =========================================================

RANGE_PATTERN = re.compile(
    r"(?<![\d.])"
    r"(\d+(?:\.\d+)?)"
    r"\s*-\s*"
    r"(\d+(?:\.\d+)?)"
    r"(?![\d.])"
)


NUMBER_PATTERN = re.compile(
    r"(?<![A-Za-z])"
    r"[-+]?\d+(?:\.\d+)?"
)


def find_reference_match(
    line: str,
) -> re.Match | None:

    matches = list(
        RANGE_PATTERN.finditer(line)
    )

    if not matches:
        return None

    # In a laboratory row the reference range is
    # normally the final numeric range.
    return matches[-1]


def parse_reference_range(
    match: re.Match | None,
) -> tuple[
    str | None,
    tuple[float, float] | None,
]:

    if not match:
        return None, None

    lower = float(match.group(1))
    upper = float(match.group(2))

    return (
        f"{match.group(1)}-{match.group(2)}",
        (lower, upper),
    )


# =========================================================
# VALUE EXTRACTION
# =========================================================

def extract_value(
    line: str,
    reference_match: re.Match | None,
    definition: dict[str, Any],
) -> tuple[float | None, re.Match | None]:

    """
    Extract the actual reported laboratory value.

    IMPORTANT:
    Do NOT take the final number before the reference range.

    Example:

        Platelet Count 176 10^3/uL 150-450

    A naive parser may see:

        176
        10
        3

    and incorrectly return 3.

    We instead locate the test name and take the first
    meaningful number immediately after it.
    """

    if reference_match:
        section_end = reference_match.start()
    else:
        section_end = len(line)

    section = line[:section_end]

    normalized = section.lower()

    # Find all aliases belonging to this definition.
    alias_matches = []

    for alias in definition["aliases"]:

        position = normalized.find(
            alias.lower()
        )

        if position >= 0:
            alias_matches.append(
                (
                    position,
                    len(alias),
                )
            )

    if not alias_matches:
        return None, None

    # Prefer the longest matching alias.
    alias_position, alias_length = sorted(
        alias_matches,
        key=lambda item: (-item[1], item[0]),
    )[0]

    value_section_start = (
        alias_position + alias_length
    )

    value_section = section[
        value_section_start:
    ]

    # Find numbers after the test name.
    numbers = list(
        NUMBER_PATTERN.finditer(
            value_section
        )
    )

    if not numbers:
        return None, None

    # The first number after the test name is the
    # laboratory result.
    first = numbers[0]

    try:
        value = float(first.group())
    except ValueError:
        return None, None

    absolute_start = (
        value_section_start
        + first.start()
    )

    absolute_end = (
        value_section_start
        + first.end()
    )

    fake_match = re.match(
        r".*",
        line[absolute_start:absolute_end],
    )

    return value, fake_match


# =========================================================
# UNIT EXTRACTION
# =========================================================

KNOWN_UNITS = [
    "10^3/ul",
    "10^3/µl",
    "10^3/uL",
    "10³/uL",
    "10³/µL",
    "cells/cumm",
    "cells/cmm",
    "cells/ul",
    "cells/µl",
    "/cumm",
    "/cmm",
    "/ul",
    "/µl",
    "millions/cumm",
    "million/cumm",
    "million/ul",
    "million/µl",
    "g/dl",
    "g/dL",
    "mg/dl",
    "mg/dL",
    "mg/l",
    "mg/L",
    "mmol/l",
    "mmol/L",
    "fl",
    "fL",
    "pg",
    "%",
    "mm/hr",
    "mm/hour",
]


def extract_unit(
    line: str,
    value: float | None,
    reference_match: re.Match | None,
    definition: dict[str, Any],
) -> str | None:

    if value is None:
        return None

    if reference_match is None:
        return None

    # Find the numeric value in the line.
    value_pattern = re.compile(
        r"(?<![A-Za-z])"
        + re.escape(
            str(value).rstrip("0").rstrip(".")
        )
        + r"(?![\d.])"
    )

    value_match = value_pattern.search(line)

    if not value_match:
        return None

    start = value_match.end()
    end = reference_match.start()

    if end <= start:
        return None

    between = line[start:end].strip()

    if not between:
        return None

    # Remove table separators / punctuation.
    between = between.strip(
        " |:;,.-"
    )

    if not between:
        return None

    lower = between.lower()

    # Known units first.
    for unit in KNOWN_UNITS:
        if lower.startswith(unit.lower()):
            return unit

    # Handle common OCR variants.
    cleaned = between.replace(
        "Âµ",
        "µ",
    )

    cleaned = cleaned.replace(
        "³",
        "^3",
    )

    # Remove trailing spaces.
    cleaned = cleaned.strip()

    # Reject obviously long text such as:
    # "Calculated"
    # "Electrical Impedance"
    # "Spectrophotometry"
    if len(cleaned) > 15:
        return None

    # Accept medical-looking units.
    if re.fullmatch(
        r"[A-Za-z0-9µµ/%^._-]+",
        cleaned,
    ):
        return cleaned

    return None


# =========================================================
# REFERENCE CORRECTIONS
# =========================================================

def correct_reference_range(
    test_name: str,
    reference_range: str | None,
    bounds: tuple[float, float] | None,
) -> tuple[
    str | None,
    tuple[float, float] | None,
    float,
]:

    if not reference_range or bounds is None:
        return (
            reference_range,
            bounds,
            0.5,
        )

    corrections = REFERENCE_CORRECTIONS.get(
        test_name,
        {},
    )

    correction = corrections.get(
        reference_range
    )

    if correction:
        corrected_text, corrected_bounds = correction

        return (
            corrected_text,
            corrected_bounds,
            0.85,
        )

    lower, upper = bounds

    if lower > upper:
        return (
            reference_range,
            None,
            0.2,
        )

    return (
        reference_range,
        bounds,
        1.0,
    )


# =========================================================
# STATUS
# =========================================================

def determine_status(
    value: float | None,
    bounds: tuple[float, float] | None,
) -> str:

    if value is None or bounds is None:
        return "NEEDS_REVIEW"

    lower, upper = bounds

    if lower > upper:
        return "NEEDS_REVIEW"

    if value < lower:
        return "LOW"

    if value > upper:
        return "HIGH"

    return "NORMAL"


# =========================================================
# MEDICAL SANITY CHECKS
# =========================================================

def sanity_check(
    test_name: str,
    value: float | None,
    reference_range: str | None,
) -> tuple[float | None, bool]:

    if value is None:
        return None, True

    needs_review = False

    percentage_tests = {
        "neutrophils",
        "lymphocytes",
        "eosinophils",
        "monocytes",
        "basophils",
        "packed_cell_volume",
        "rdw_cv",
    }

    if test_name in percentage_tests:
        if value < 0 or value > 100:
            needs_review = True

    # Platelet count in this report is reported in 10^3/uL.
    # A value such as 3 caused by OCR is suspicious.
    if test_name == "platelet_count":
        if value < 50:
            needs_review = True

    # Absolute counts should not be negative.
    if test_name.startswith("absolute_"):
        if value < 0:
            needs_review = True

    # CBC values should not be negative.
    if value < 0:
        needs_review = True

    return value, needs_review


# =========================================================
# PARSE ONE TEST LINE
# =========================================================

def parse_test_line(
    line: str,
) -> dict[str, Any] | None:

    original_line = line

    line = normalize_line(line)

    if not line:
        return None

    definition, test_confidence = identify_test(
        line
    )

    if not definition:
        return None

    test_name = definition["name"]
    display_name = definition["display"]

    # -----------------------------------------------------
    # Reference range
    # -----------------------------------------------------

    reference_match = find_reference_match(
        line
    )

    (
        reference_range,
        bounds,
    ) = parse_reference_range(
        reference_match
    )

    (
        corrected_reference,
        corrected_bounds,
        reference_confidence,
    ) = correct_reference_range(
        test_name,
        reference_range,
        bounds,
    )

    # -----------------------------------------------------
    # Value
    # -----------------------------------------------------

    value, _ = extract_value(
        line,
        reference_match,
        definition,
    )

    # -----------------------------------------------------
    # Unit
    # -----------------------------------------------------

    unit = extract_unit(
        line,
        value,
        reference_match,
        definition,
    )

    # -----------------------------------------------------
    # Sanity
    # -----------------------------------------------------

    value, sanity_review = sanity_check(
        test_name,
        value,
        corrected_reference,
    )

    # -----------------------------------------------------
    # Status
    # -----------------------------------------------------

    status = determine_status(
        value,
        corrected_bounds,
    )

    # -----------------------------------------------------
    # Confidence
    # -----------------------------------------------------

    confidence = (
        test_confidence
        * reference_confidence
    )

    if value is None:
        confidence *= 0.20

    if reference_match is None:
        confidence *= 0.50

    if sanity_review:
        confidence *= 0.50
        status = "NEEDS_REVIEW"

    confidence = max(
        0,
        min(
            100,
            round(confidence * 100),
        ),
    )

    needs_review = (
        status == "NEEDS_REVIEW"
        or confidence < 70
    )

    return {
        "test_name": display_name,
        "value": value,
        "unit": unit,
        "reference_range": corrected_reference,
        "status": status,
        "confidence": confidence,
        "needs_review": needs_review,
        "raw_line": original_line.strip(),
    }


# =========================================================
# DEDUPLICATION
# =========================================================

def deduplicate_results(
    results: list[dict[str, Any]],
) -> list[dict[str, Any]]:

    best: dict[
        str,
        dict[str, Any],
    ] = {}

    for result in results:

        key = result["test_name"]

        existing = best.get(key)

        if existing is None:
            best[key] = result
            continue

        # Prefer a real value.
        if (
            existing["value"] is None
            and result["value"] is not None
        ):
            best[key] = result
            continue

        # Otherwise prefer higher confidence.
        if (
            result["confidence"]
            > existing["confidence"]
        ):
            best[key] = result

    return list(best.values())


# =========================================================
# PARSE COMPLETE REPORT
# =========================================================

def parse_report(
    text: str,
) -> list[dict[str, Any]]:

    results: list[
        dict[str, Any]
    ] = []

    for line in text.splitlines():

        result = parse_test_line(line)

        if result:
            results.append(result)

    return deduplicate_results(
        results
    )