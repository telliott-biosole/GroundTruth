from __future__ import annotations
from datetime import datetime
from enum import StrEnum
from typing import Any
from pydantic import BaseModel, Field

class LifecycleState(StrEnum):
    RESERVED = "Reserved"
    DRAFT = "Draft"
    TECHNICAL_REVIEW = "Technical Review"
    CONSTITUTIONAL_REVIEW = "Constitutional Review"
    APPROVED = "Approved"
    RELEASED = "Released"
    SUPERSEDED = "Superseded"
    DEPRECATED = "Deprecated"
    ARCHIVED = "Archived"

class EpistemicClassification(StrEnum):
    OBSERVED = "Observed"
    ASSOCIATED = "Associated"
    INTERPRETED = "Interpreted"
    HYPOTHESIS = "Hypothesis"
    PLANNED = "Planned"
    VALIDATED = "Validated"

class GroundTruthElement(BaseModel):
    element_id: str
    element_type: str
    version: str
    lifecycle_state: LifecycleState
    owner: str
    created_at: datetime
    provenance_reference: str
    security_classification: str
    traceability_references: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)

class GroundTruthRelationship(GroundTruthElement):
    source_id: str
    target_id: str
    predicate: str
    semantic_definition: str
    evidence_references: list[str] = Field(default_factory=list)
    confidence_reference: str | None = None

class Evidence(GroundTruthElement):
    evidence_type: str
    source: str
    acquisition_method: str
    acquisition_time: datetime
    integrity_reference: str

class ValidationFinding(BaseModel):
    finding_id: str
    module_id: str
    severity: str
    message: str
    artifact_id: str | None = None
    requirement_id: str | None = None
    corrective_action: str | None = None
