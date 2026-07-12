import pandas as pd
import random

data = []

locations = ["Urban", "Suburban", "Rural"]

for i in range(1000):
    area = random.randint(500, 5000)
    bedrooms = random.randint(1, 6)
    bathrooms = random.randint(1, 4)
    age = random.randint(0, 40)
    location = random.choice(locations)

    location_value = {
        "Urban": 2000000,
        "Suburban": 1000000,
        "Rural": 500000
    }

    price = (
        area * 5000
        + bedrooms * 300000
        + bathrooms * 200000
        - age * 50000
        + location_value[location]
        + random.randint(-500000, 500000)
    )

    data.append([
        area,
        bedrooms,
        bathrooms,
        age,
        location,
        price
    ])

df = pd.DataFrame(data, columns=[
    "Area",
    "Bedrooms",
    "Bathrooms",
    "Age",
    "Location",
    "Price"
])

df.to_csv("house_price_dataset.csv", index=False)

print("Dataset created successfully!")
print(df.head())