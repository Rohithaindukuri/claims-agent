# src/models.py

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional


@dataclass
class Claim:
    """
    Structured representation of a single FNOL claim extracted from raw text.
    Fields chosen to align with the assessment brief.
    """
    raw_text: str

    # Policy Information
    policy_number: Optional[str] = None
    policyholder_name: Optional[str] = None
    policy_effective_from: Optional[str] = None
    policy_effective_to: Optional[str] = None

    # Incident Information
    incident_date: Optional[str] = None
    incident_time: Optional[str] = None
    incident_location: Optional[str] = None
    incident_description: Optional[str] = None

    # Involved Parties
    claimant: Optional[str] = None
    third_parties: Optional[str] = None
    contact_details: Optional[str] = None

    # Asset Details
    asset_type: Optional[str] = None
    asset_id: Optional[str] = None
    estimated_damage: Optional[float] = None

    # Other Mandatory Fields
    claim_type: Optional[str] = None
    attachments: Optional[str] = None  # e.g. "photos, estimate" or "none"
    initial_estimate: Optional[float] = None

    additional_data: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ValidationResult:
    """
    Result of validating the extracted claim.
    """
    is_valid: bool
    missing_fields: List[str]
    inconsistencies: List[str]


@dataclass
class RoutingDecision:
    """
    Final routing decision for the claim.
    """
    recommended_route: str  # "fast_track", "manual_review", "specialist_queue"
    investigation_flag: bool
    investigation_reasons: List[str]
    reasons: List[str]  # general reasons (missing fields, thresholds, etc.)
