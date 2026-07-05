from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Text
from sqlalchemy.sql import func
from app.database import Base
class WeatherRecord(Base):
    __tablename__ = "weather_records"

    id = Column(Integer, primary_key=True, index=True)
    location_query = Column(String, index=True,nullable=False)
    location_name = Column(String, index=True,nullable=False)
    resolved_location_name = Column(String, index=True,nullable=False)
    latitude = Column(Float,nullable=False)
    longitude = Column(Float,nullable=False)
    start_date = Column(Date,nullable=False)
    end_date = Column(Date,nullable=False)
    city = Column(String, index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    description = Column(Text)
    created_at = Column(DateTime, default=func.now())
