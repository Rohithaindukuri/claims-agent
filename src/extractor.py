# src/extractor.py

import re
from .models import Claim


# Common date pattern: DD/MM/YYYY
DATE_PATTERN = r"[0-3]?\d/[0-1]?\d/\d{4}"

POLICY_NUMBER_RE = re.compile(r"Policy\s*Number:\s*(.+)", re.IGNORECASE)
POLICYHOLDER_RE = re.compile(r"Policyholder\s*Name:\s*(.+)", re.IGNORECASE)
POLICY_DATES_RE = re.compile(
    rf"Policy\s*Effective\s*Dates:\s*({DATE_PATTERN})\s*to\s*({DATE_PATTERN})",
    re.IGNORECASE,
)

INCIDENT_DATE_RE = re.compile(r"Incident\s*Date:\s*(" + DATE_PATTERN + r")", re.IGNORECASE)
INCIDENT_TIME_RE = re.compile(r"Incident\s*Time:\s*(.+)", re.IGNORECASE)
INCIDENT_LOCATION_RE = re.compile(r"Incident\s*Location:\s*(.+)", re.IGNORECASE)
INCIDENT_DESCRIPTION_RE = re.compile(r"Incident\s*Description:\s*(.+)", re.IGNORECASE)

CLAIMANT_RE = re.compile(r"Claimant:\s*(.+)", re.IGNORECASE)
THIRD_PARTIES_RE = re.compile(r"Third\s*Parties:\s*(.+)", re.IGNORECASE)
CONTACT_DETAILS_RE = re.compile(r"Contact\s*Details:\s*(.+)", re.IGNORECASE)

ASSET_TYPE_RE = re.compile(r"Asset\s*Type:\s*(.+)", re.IGNORECASE)
ASSET_ID_RE = re.compile(r"Asset\s*ID:\s*(.+)", re.IGNORECASE)
ESTIMATED_DAMAGE_RE = re.compile(r"Estimated\s*Damage:\s*([0-9,\.]+)", re.IGNORECASE)

CLAIM_TYPE_RE = re.compile(r"Claim\s*Type:\s*(.+)", re.IGNORECASE)
ATTACHMENTS_RE = re.compile(r"Attachments:\s*(.+)", re.IGNORECASE)
INITIAL_ESTIMATE_RE = re.compile(r"Initial\s*Estimate:\s*([0-9,\.]+)", re.IGNORECASE)


def _parse_float_or_none(value: str) -> float | None:
    value = value.strip()
    if not value:
        return None
    try:
        return float(value.replace(",", ""))
    except ValueError:
        return None


def extract_claim(raw_text: str) -> Claim:
    """
    Extract key fields from raw FNOL text and return a Claim object.
    Aligns with the field list in the assessment brief.
    """
    claim = Claim(raw_text=raw_text)

    if m := POLICY_NUMBER_RE.search(raw_text):
        claim.policy_number = m.group(1).strip()

    if m := POLICYHOLDER_RE.search(raw_text):
        claim.policyholder_name = m.group(1).strip()

    if m := POLICY_DATES_RE.search(raw_text):
        claim.policy_effective_from = m.group(1).strip()
        claim.policy_effective_to = m.group(2).strip()

    if m := INCIDENT_DATE_RE.search(raw_text):
        claim.incident_date = m.group(1).strip()

    if m := INCIDENT_TIME_RE.search(raw_text):
        claim.incident_time = m.group(1).strip()

    if m := INCIDENT_LOCATION_RE.search(raw_text):
        claim.incident_location = m.group(1).strip()

    if m := INCIDENT_DESCRIPTION_RE.search(raw_text):
        claim.incident_description = m.group(1).strip()

    if m := CLAIMANT_RE.search(raw_text):
        claim.claimant = m.group(1).strip()

    if m := THIRD_PARTIES_RE.search(raw_text):
        claim.third_parties = m.group(1).strip()

    if m := CONTACT_DETAILS_RE.search(raw_text):
        claim.contact_details = m.group(1).strip()

    if m := ASSET_TYPE_RE.search(raw_text):
        claim.asset_type = m.group(1).strip()

    if m := ASSET_ID_RE.search(raw_text):
        claim.asset_id = m.group(1).strip()

    if m := ESTIMATED_DAMAGE_RE.search(raw_text):
        claim.estimated_damage = _parse_float_or_none(m.group(1))

    if m := CLAIM_TYPE_RE.search(raw_text):
        claim.claim_type = m.group(1).strip().lower()

    if m := ATTACHMENTS_RE.search(raw_text):
        claim.attachments = m.group(1).strip()

    if m := INITIAL_ESTIMATE_RE.search(raw_text):
        claim.initial_estimate = _parse_float_or_none(m.group(1))

    return claim
