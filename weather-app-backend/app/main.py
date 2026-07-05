from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas, export,extras
from app.weather_api import get_weather, geocode_location, get_forecast, get_weather_by_coords
from app.database import Base, engine, get_db
from fastapi.middleware.cors import CORSMiddleware


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Weather API",
    description=(
        "A weather data API built by Geetha Samreddy for the PM Accelerator AI Engineer Internship technical assessment. "
        "Provides current weather lookup, full CRUD operations with location and date validation, "
        "multi-format data export (JSON/CSV/XML/PDF/Markdown), and Google Maps integration.\n\n"
        "**About PM Accelerator:** The Product Manager Accelerator Program is designed to support PM professionals "
        "through every stage of their careers. From students looking for entry-level jobs to Directors looking to "
        "become VPs, our program has helped over hundreds of students fulfill their career aspirations. "
        "Learn more at their LinkedIn page: Product Manager Accelerator."
    ),
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/weather/{city_name}")
async def get_weather_route(city_name: str):
    weather_data = get_weather(city_name)
    return weather_data

@app.get("/forecast/{city_name}")
async def get_forecast_route(city_name: str):
    return get_forecast(city_name)

@app.get("/weather-by-coords")
async def weather_by_coords_route(lat: float, lon: float):
    return get_weather_by_coords(lat, lon)

@app.post("/records", response_model=schemas.WeatherRecordResponse)
def create_record(request: schemas.WeatherCreateRequest, db: Session = Depends(get_db)):
    # Step 1: Validate the location actually exists
    geo = geocode_location(request.location)
    if not geo:
        raise HTTPException(status_code=404, detail=f"Location '{request.location}' could not be found. Please check spelling or try a nearby city.")

    # Step 2: Get current weather for that location
    weather = get_weather(request.location)
    if "error" in weather:
        raise HTTPException(status_code=502, detail="Could not retrieve weather data for this location right now.")

    # Step 3: Save to database
    record = crud.create_weather_record(
        db=db,
        location_query=request.location,
        resolved_location_name=geo["resolved_name"],
        latitude=geo["lat"],
        longitude=geo["lon"],
        start_date=request.start_date,
        end_date=request.end_date,
        city=weather.get("name"),
        temperature=weather["main"]["temp"],
        humidity=weather["main"]["humidity"],
        description=weather["weather"][0]["description"]
    )
    return record
@app.get("/records", response_model=list[schemas.WeatherRecordResponse])
def read_all_records(db: Session = Depends(get_db)):
    return crud.get_all_records(db)

@app.get("/records/{record_id}/export")
def export_record(record_id: int, format: str = "json", db: Session = Depends(get_db)):
    record = crud.get_record_by_id(db, record_id)
    if not record:
        raise HTTPException(status_code=404, detail=f"Record with id {record_id} not found.")

    exporters = {
        "json": export.export_json,
        "csv": export.export_csv,
        "xml": export.export_xml,
        "markdown": export.export_markdown,
        "pdf": export.export_pdf
    }

    if format not in exporters:
        raise HTTPException(status_code=400, detail=f"Unsupported format '{format}'. Choose from: {list(exporters.keys())}")

    return exporters[format](record)

@app.put("/records/{record_id}", response_model=schemas.WeatherRecordResponse)
def update_record(record_id: int, request: schemas.WeatherUpdateRequest, db: Session = Depends(get_db)):
    updated = crud.update_record(db, record_id, request.model_dump(exclude_unset=True))
    if not updated:
        raise HTTPException(status_code=404, detail=f"Record with id {record_id} not found.")
    return updated

@app.delete("/records/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db)):
    success = crud.delete_record(db, record_id)
    if not success:
        raise HTTPException(status_code=404, detail=f"Record with id {record_id} not found.")
    return {"message": f"Record {record_id} deleted successfully."}

@app.get("/records/{record_id}/extras")
def get_record_extras(record_id: int, db: Session = Depends(get_db)):
    record = crud.get_record_by_id(db, record_id)
    if not record:
        raise HTTPException(status_code=404, detail=f"Record with id {record_id} not found.")

    maps_data = extras.get_google_maps_link(record.latitude, record.longitude, record.resolved_location_name)
    return maps_data