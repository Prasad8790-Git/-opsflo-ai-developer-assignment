"""Validated application data models."""
from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator

Category = Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
Priority = Literal["Low", "Medium", "High"]


class MaintenanceResult(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: Optional[int] = None
    complaint: str = Field(min_length=1, max_length=4000)
    category: Category
    priority: Priority
    explanation: str = Field(min_length=3, max_length=500)
    method: Literal["gemini", "rules"] = "rules"

    @field_validator("complaint")
    @classmethod
    def strip_complaint(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Complaint cannot be empty.")
        return value
