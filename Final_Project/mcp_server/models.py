from __future__ import annotations

from pydantic import BaseModel, Field


class Patient(BaseModel):
    id: str = Field(description="Internal patient/user id.")
    name: str
    email: str
    date_of_birth: str = Field(description="ISO-8601 date of birth as stored.")
    age: int = Field(description="Age in whole years, computed at query time.")


class BloodPressureReading(BaseModel):
    found: bool = Field(description="False when the patient has no readings.")
    systolic: int | None = Field(default=None, description="Systolic, mmHg.")
    diastolic: int | None = Field(default=None, description="Diastolic, mmHg.")
    unit: str | None = None
    recorded_at: str | None = Field(default=None, description="ISO-8601 timestamp.")


class VitalReading(BaseModel):
    found: bool = Field(description="False when the patient has no readings.")
    value: float | None = None
    unit: str | None = None
    recorded_at: str | None = Field(default=None, description="ISO-8601 timestamp.")
