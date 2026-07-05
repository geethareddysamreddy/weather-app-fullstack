from sqlalchemy.orm import Session
from app import models

def create_weather_record(db: Session, location_query: str, resolved_location_name: str,
                            latitude: float, longitude: float, start_date, end_date,
                            city: str, temperature: float, humidity: float, description: str):
    db_record = models.WeatherRecord(
        location_query=location_query,
        location_name=location_query,
        resolved_location_name=resolved_location_name,
        latitude=latitude,
        longitude=longitude,
        start_date=start_date,
        end_date=end_date,
        city=city,
        temperature=temperature,
        humidity=humidity,
        description=description
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

def get_all_records(db: Session):
    return db.query(models.WeatherRecord).all()

def get_record_by_id(db: Session, record_id: int):
    return db.query(models.WeatherRecord).filter(models.WeatherRecord.id == record_id).first()

def delete_record(db: Session, record_id: int):
    record = get_record_by_id(db, record_id)
    if record:
        db.delete(record)
        db.commit()
        return True
    return False

def update_record(db: Session, record_id: int, update_data: dict):
    record = get_record_by_id(db, record_id)
    if not record:
        return None
    for key, value in update_data.items():
        if value is not None:
            setattr(record, key, value)
    db.commit()
    db.refresh(record)
    return record