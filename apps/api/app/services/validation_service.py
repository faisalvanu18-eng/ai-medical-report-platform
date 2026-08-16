from typing import Any


# Conservative sanity checks.
# These are NOT diagnostic ranges. They are only used to detect
# obviously corrupted OCR/parser values.
PLAUSIBLE_RANGES = {
    "Hemoglobin": (2.0, 25.0),
    "Total Leucocyte Count": (500.0, 100000.0),
    "Neutrophils": (0.0, 100.0),
    "Lymphocytes": (0.0, 100.0),
    "Eosinophils": (0.0, 100.0),
    "Monocytes": (0.0, 100.0),
    "Basophils": (0.0, 100.0),
    "Absolute Neutrophils": (0.0, 50000.0),
    "Absolute Lymphocytes": (0.0, 50000.0),
    "Absolute Eosinophils": (0.0, 10000.0),
    "Absolute Monocytes": (0.0, 10000.0),
    "RBC Count": (1.0, 10.0),
    "MCV": (30.0, 150.0),
    "MCH": (10.0, 50.0),
    "MCHC": (20.0, 50.0),
    "Hematocrit": (5.0, 80.0),
    "RDW-CV": (5.0, 30.0),
    "RDW-SD": (15.0, 100.0),
    "Platelet Count": (1000.0, 2000000.0),
    "PCT": (0.01, 10.0),
    "MPV": (3.0, 30.0),
    "PDW": (1.0, 50.0),
}


def validate_result(result: dict[str, Any]) -> dict[str, Any]:
    """
    Validate one parsed medical result.

    This layer does not diagnose anything and does not change a medical
    value merely because it looks unusual. It only detects values that
    are likely to be corrupted or insufficiently reliable.
    """

    validated = dict(result)

    test_name = validated.get("test_name")
    value = validated.get("value")
    reference_range = validated.get("reference_range")
    unit = validated.get("unit")
    confidence = validated.get("confidence", 0)

    reasons: list[str] = []

    # ---------------------------------------------------------
    # 1. Missing value
    # ---------------------------------------------------------
    if value is None:
        reasons.append("Result value could not be extracted.")

    # ---------------------------------------------------------
    # 2. Missing reference range
    # ---------------------------------------------------------
    if not reference_range:
        reasons.append("Reference range could not be extracted.")

    # ---------------------------------------------------------
    # 3. Missing unit
    # ---------------------------------------------------------
    if not unit:
        reasons.append("Unit could not be extracted.")

    # ---------------------------------------------------------
    # 4. Very low confidence
    # ---------------------------------------------------------
    if confidence < 70:
        reasons.append(
            f"Extraction confidence is low ({confidence}%)."
        )

    # ---------------------------------------------------------
    # 5. Plausibility check
    # ---------------------------------------------------------
    if value is not None and test_name in PLAUSIBLE_RANGES:
        minimum, maximum = PLAUSIBLE_RANGES[test_name]

        if value < minimum or value > maximum:
            reasons.append(
                f"Value {value} is outside the plausible range "
                f"for {test_name}."
            )

    # ---------------------------------------------------------
    # 6. Suspicious zero detection
    # ---------------------------------------------------------
    # Zero can be a legitimate result for some percentage-based tests,
    # so only flag it for tests where zero is particularly suspicious.
    suspicious_zero_tests = {
        "Hemoglobin",
        "Total Leucocyte Count",
        "RBC Count",
        "Platelet Count",
        "MCV",
        "MCH",
        "MCHC",
        "Hematocrit",
        "RDW-CV",
        "RDW-SD",
        "MPV",
        "PDW",
    }

    if value == 0 and test_name in suspicious_zero_tests:
        reasons.append(
            "Zero value is suspicious and may indicate an OCR error."
        )

    # ---------------------------------------------------------
    # 7. Existing parser review flag
    # ---------------------------------------------------------
    if validated.get("needs_review") is True:
        reasons.append("Parser marked this result for review.")

    if validated.get("status") == "NEEDS_REVIEW":
        reasons.append("Result status requires review.")

    # ---------------------------------------------------------
    # Final decision
    # ---------------------------------------------------------
    if reasons:
        validated["validated"] = False
        validated["needs_review"] = True
        validated["validation_status"] = "REVIEW"
    else:
        validated["validated"] = True
        validated["needs_review"] = False
        validated["validation_status"] = "VALID"

    validated["validation_reasons"] = reasons

    return validated


def validate_results(
    results: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Validate all parsed medical results."""

    return [
        validate_result(result)
        for result in results
    ]


def build_validation_summary(
    results: list[dict[str, Any]],
) -> dict[str, int]:
    """Build a reliable summary after validation."""

    total = len(results)

    valid = sum(
        1
        for result in results
        if result.get("validated") is True
    )

    needs_review = sum(
        1
        for result in results
        if result.get("needs_review") is True
    )

    normal = sum(
        1
        for result in results
        if result.get("validated") is True
        and result.get("status") == "NORMAL"
    )

    low = sum(
        1
        for result in results
        if result.get("validated") is True
        and result.get("status") == "LOW"
    )

    high = sum(
        1
        for result in results
        if result.get("validated") is True
        and result.get("status") == "HIGH"
    )

    return {
        "total_detected": total,
        "reliably_extracted": valid,
        "needs_review": needs_review,
        "normal": normal,
        "low": low,
        "high": high,
    }