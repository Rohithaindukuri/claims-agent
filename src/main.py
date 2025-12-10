# src/main.py

import json
import sys
from pathlib import Path

from .extractor import extract_claim
from .validator import validate_claim
from .router import route_claim
from .explain import build_explanation


def _claim_to_extracted_fields_dict(claim) -> dict:
    """
    Convert Claim object into a dict for the 'extractedFields' JSON key.
    Keys use camelCase to keep them neat and close to the brief.
    """
    return {
        "policyNumber": claim.policy_number,
        "policyholderName": claim.policyholder_name,
        "policyEffectiveFrom": claim.policy_effective_from,
        "policyEffectiveTo": claim.policy_effective_to,
        "incidentDate": claim.incident_date,
        "incidentTime": claim.incident_time,
        "incidentLocation": claim.incident_location,
        "incidentDescription": claim.incident_description,
        "claimant": claim.claimant,
        "thirdParties": claim.third_parties,
        "contactDetails": claim.contact_details,
        "assetType": claim.asset_type,
        "assetId": claim.asset_id,
        "estimatedDamage": claim.estimated_damage,
        "claimType": claim.claim_type,
        "attachments": claim.attachments,
        "initialEstimate": claim.initial_estimate,
    }


def process_fnol_file(path: str) -> dict:
    """
    Run the full pipeline on a single FNOL text file:
    extract -> validate -> route -> explain.

    Returns a dict matching the required JSON format:

    {
      "extractedFields": { ... },
      "missingFields": [],
      "recommendedRoute": "",
      "reasoning": ""
    }
    """
    raw_text = Path(path).read_text(encoding="utf-8")

    claim = extract_claim(raw_text)
    validation = validate_claim(claim)
    routing = route_claim(claim, validation)
    explanation = build_explanation(claim, validation, routing)

    return {
        "extractedFields": _claim_to_extracted_fields_dict(claim),
        "missingFields": validation.missing_fields,
        "recommendedRoute": routing.recommended_route,
        "reasoning": explanation,
    }


def main(argv=None) -> None:
    """
    CLI entry point.

    Usage:
        python -m src.main sample_data/fnol_1.txt
    """
    if argv is None:
        argv = sys.argv[1:]

    if len(argv) < 1:
        print("Usage: python -m src.main <path_to_fnol_file>")
        sys.exit(1)

    fnol_path = argv[0]
    result = process_fnol_file(fnol_path)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
