# src/router.py

from typing import List, Tuple
from .models import Claim, ValidationResult, RoutingDecision


INVESTIGATION_KEYWORDS = ["fraud", "inconsistent", "staged"]


def _detect_investigation_flag(description: str | None) -> Tuple[bool, List[str]]:
    """
    Check if description contains suspicious keywords that should raise an investigation flag.
    """
    if not description:
        return False, []

    text = description.lower()
    triggered: List[str] = []
    for word in INVESTIGATION_KEYWORDS:
        if word in text:
            triggered.append(word)

    return (len(triggered) > 0, triggered)


def route_claim(claim: Claim, validation: ValidationResult) -> RoutingDecision:
    """
    Decide the recommended route for the claim according to the brief:

    - If any mandatory field is missing -> Manual review
    - If claim type = injury -> Specialist Queue
    - If estimated damage < 25,000 -> Fast-track
    - Otherwise -> Manual review

    Also raise an investigation flag if description contains suspicious keywords.
    """
    reasons: List[str] = []
    investigation_flag, investigation_reasons = _detect_investigation_flag(
        claim.incident_description
    )

    # Missing mandatory fields ⇒ cannot fast-track
    if validation.missing_fields:
        recommended_route = "manual_review"
        reasons.append(
            "Mandatory fields missing: " + ", ".join(validation.missing_fields)
        )
    else:
        # No missing mandatory fields, apply routing rules
        claim_type = (claim.claim_type or "").lower().strip()

        if claim_type == "injury":
            recommended_route = "specialist_queue"
            reasons.append("Claim type is injury → routing to specialist queue")
        else:
            damage = claim.estimated_damage or 0.0
            if damage < 25_000:
                recommended_route = "fast_track"
                reasons.append("Estimated damage < 25,000 → fast-track")
            else:
                recommended_route = "manual_review"
                reasons.append("Estimated damage >= 25,000 → manual review")

    # Add inconsistencies as reasons
    if validation.inconsistencies:
        reasons.append(
            "Inconsistencies: " + "; ".join(validation.inconsistencies)
        )

    # Add investigation reasons
    if investigation_flag:
        reasons.append(
            "Investigation flag raised due to keywords in description: "
            + ", ".join(investigation_reasons)
        )

    return RoutingDecision(
        recommended_route=recommended_route,
        investigation_flag=investigation_flag,
        investigation_reasons=investigation_reasons,
        reasons=reasons,
    )
