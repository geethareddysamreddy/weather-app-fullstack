from pydantic import BaseModel, field_validator
from datetime import date

class WeatherCreateRequest(BaseModel):
    location: str
    start_date: date
    end_date: date

    @field_validator("end_date")
    @classmethod
    def check_date_range(cls, end_date, info):
        start_date = info.data.get("start_date")
        if start_date and end_date < start_date:
            raise ValueError("end_date must be on or after start_date")
        return end_date

class WeatherRecordResponse(BaseModel):
    id: int
    location_query: str
    resolved_location_name: str
    latitude: float
    longitude: float
    start_date: date
    end_date: date
    city: str | None = None
    temperature: float | None = None
    humidity: float | None = None
    description: str | None = None

    class Config:
        from_attributes = True

class WeatherUpdateRequest(BaseModel):
    location_query: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    temperature: float | None = None
    humidity: float | None = None
    description: str | None = None