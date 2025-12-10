# src/explain.py

from .models import Claim, ValidationResult, RoutingDecision


def build_explanation(
    claim: Claim,
    validation: ValidationResult,
    routing: RoutingDecision,
) -> str:
    """
    Build a concise, human-readable reasoning string for the routing decision.
    """
    parts: list[str] = []

    policy = claim.policy_number or "UNKNOWN POLICY"
    parts.append(f"Claim for {policy} routed to '{routing.recommended_route}'.")

    if validation.missing_fields:
        parts.append(
            "Missing mandatory fields: " + ", ".join(validation.missing_fields) + "."
        )

    if validation.inconsistencies:
        parts.append(
            "Inconsistencies found: " + "; ".join(validation.inconsistencies) + "."
        )

    if routing.investigation_flag and routing.investigation_reasons:
        parts.append(
            "Investigation flag raised due to keywords in description: "
            + ", ".join(routing.investigation_reasons)
            + "."
        )

    if routing.reasons:
        parts.append("Decision factors: " + " | ".join(routing.reasons) + ".")

    return " ".join(parts)
