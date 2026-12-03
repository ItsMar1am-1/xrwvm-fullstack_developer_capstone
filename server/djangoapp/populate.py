import json
from pathlib import Path
from .models import CarMake, CarModel


def initiate():
    path = Path(__file__).resolve().parent.parent
    path = path / 'database/data/car_records.json'

    records = json.loads(path.read_text())['cars']

    for record in records:
        make, _ = CarMake.objects.get_or_create(
            name=record['make'],
            defaults={
                'description': record['make'] + ' vehicles'
            }
        )

        CarModel.objects.get_or_create(
            car_make=make,
            name=record['model'],
            defaults={
                'type': record['bodyType'],
                'year': record['year']
            }
        )

    print("Car makes and models populated successfully")
