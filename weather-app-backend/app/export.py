import json
import csv
import io
from xml.etree.ElementTree import Element, SubElement, tostring
from xml.dom import minidom
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from fastapi.responses import StreamingResponse

def record_to_dict(record):
    return {
        "id": record.id,
        "location_query": record.location_query,
        "resolved_location_name": record.resolved_location_name,
        "latitude": record.latitude,
        "longitude": record.longitude,
        "start_date": str(record.start_date),
        "end_date": str(record.end_date),
        "city": record.city,
        "temperature": record.temperature,
        "humidity": record.humidity,
        "description": record.description
    }

def export_json(record):
    data = record_to_dict(record)
    content = json.dumps(data, indent=2)
    return StreamingResponse(io.BytesIO(content.encode()), media_type="application/json",
                              headers={"Content-Disposition": f"attachment; filename=record_{record.id}.json"})

def export_csv(record):
    data = record_to_dict(record)
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=data.keys())
    writer.writeheader()
    writer.writerow(data)
    return StreamingResponse(io.BytesIO(output.getvalue().encode()), media_type="text/csv",
                              headers={"Content-Disposition": f"attachment; filename=record_{record.id}.csv"})

def export_xml(record):
    data = record_to_dict(record)
    root = Element("WeatherRecord")
    for key, value in data.items():
        child = SubElement(root, key)
        child.text = str(value)
    rough_string = tostring(root, "utf-8")
    pretty = minidom.parseString(rough_string).toprettyxml(indent="  ")
    return StreamingResponse(io.BytesIO(pretty.encode()), media_type="application/xml",
                              headers={"Content-Disposition": f"attachment; filename=record_{record.id}.xml"})

def export_markdown(record):
    data = record_to_dict(record)
    lines = [f"# Weather Record #{data['id']}", ""]
    for key, value in data.items():
        if key != "id":
            lines.append(f"- **{key.replace('_', ' ').title()}**: {value}")
    content = "\n".join(lines)
    return StreamingResponse(io.BytesIO(content.encode()), media_type="text/markdown",
                              headers={"Content-Disposition": f"attachment; filename=record_{record.id}.md"})

def export_pdf(record):
    data = record_to_dict(record)
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, 750, f"Weather Record #{data['id']}")
    p.setFont("Helvetica", 12)
    y = 710
    for key, value in data.items():
        if key != "id":
            p.drawString(50, y, f"{key.replace('_', ' ').title()}: {value}")
            y -= 25
    p.showPage()
    p.save()
    buffer.seek(0)
    return StreamingResponse(buffer, media_type="application/pdf",
                              headers={"Content-Disposition": f"attachment; filename=record_{record.id}.pdf"})