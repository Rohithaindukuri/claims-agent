# src/validator.py

from .models import Claim, ValidationResult

# Mandatory fields based on brief + basic business reasoning
MANDATORY_FIELDS = [
    "policy_number",
    "policyholder_name",
    "incident_date",
    "incident_location",
    "claimant",
    "estimated_damage",
    "claim_type",
    "initial_estimate",
    "attachments",
]


def validate_claim(claim: Claim) -> ValidationResult:
    """
    Validate a claim against mandatory fields and basic consistency checks.
    """
    missing: list[str] = []
    inconsistencies: list[str] = []

    for field_name in MANDATORY_FIELDS:
        value = getattr(claim, field_name)
        if value in (None, "", 0):
            missing.append(field_name)

    # Basic numeric checks
    if claim.estimated_damage is not None and claim.estimated_damage < 0:
        inconsistencies.append("estimated_damage must be >= 0")

    if claim.initial_estimate is not None and claim.initial_estimate < 0:
        inconsistencies.append("initial_estimate must be >= 0")

    is_valid = len(missing) == 0 and len(inconsistencies) == 0

    return ValidationResult(
        is_valid=is_valid,
        missing_fields=missing,
        inconsistencies=inconsistencies,
    )
