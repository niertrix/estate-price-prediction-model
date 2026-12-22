import pandas as pd
import inquirer
from pathlib import Path
import joblib

df = pd.read_csv("clean_data.csv")
model = joblib.load("model.joblib")

def predict_property_price(
    model,
    property_type,
    area,
    region,
    bedrooms,
    bathrooms,
    size_sqm=None,
    size_sqft=None,
    payment_method="Cash",
    fully_finished=False,
    has_pool=False,
    has_garden=False,
    has_beach_golf=False,
):
    if size_sqm is not None:
        size_sqft = size_sqm * 10.7639
    elif size_sqft is None:
        raise ValueError("Please provide size_sqm or size_sqft.")
    property_data = pd.DataFrame([{
        "type": property_type,
        "bedrooms": int(bedrooms),
        "bathrooms": int(bathrooms),
        "payment_method": payment_method,
        "size_in_sqft": float(size_sqft),
        "region": region,
        "area": area,
        "Fully_Finished": bool(fully_finished),
        "Pool": bool(has_pool),
        "Garden": bool(has_garden),
        "Beach_Golf": bool(has_beach_golf),
    }])

    predicted_price = model.predict(property_data)[0]
    return float(predicted_price)

questions = [
    inquirer.List(name="type", message="What is the type of property?", choices=df["type"].unique()),
    inquirer.Text(name="bedrooms", message="Enter the number of bedrooms: "),
    inquirer.Text(name="bathrooms", message="Enter the number of bathrooms: "),
    inquirer.List(name="payment_method", message="What is the payment method?", choices=df["payment_method"].unique()),
    inquirer.Text(name="size_sqft", message="Enter size of unit in square feet: "),
    inquirer.List(name="region", message="Which region is the unit in?", choices=df["region"].unique()),
    inquirer.List(name="area", message="In what area is the unit?", choices=df["area"].unique()),
    inquirer.Confirm(name="fully_finished", message="Is the unit fully finished?"),
    inquirer.Confirm(name="has_pool", message="Does the unit have a pool?"),
    inquirer.Confirm(name="has_garden", message="Does the unit include a garden?"),
    inquirer.Confirm(name="has_beach_golf", message="Is there a beach golf playground near the unit?")
    ]

answers = inquirer.prompt(questions=questions)
type = answers["type"]
bedrooms = int(answers["bedrooms"])
bathrooms = int(answers["bathrooms"])
payment_method = answers["payment_method"]
size_sqft = float(answers["size_sqft"])
region = answers["region"]
area = answers["area"]
fully_finished = answers["fully_finished"]
has_pool = answers["has_pool"]
has_garden = answers["has_garden"]
has_beach_golf = answers["has_beach_golf"]

bedrooms = int(bedrooms)
bathrooms = int(bathrooms)
size_sqft = float(size_sqft)

size_sqm = size_sqft / 10.7639

property_data = pd.DataFrame([{
    "type": type,
    "bedrooms": bedrooms,
    "bathrooms": bathrooms,
    "payment_method": "Installments",
    "size_in_sqft": size_sqft,
    "region": region,
    "area": area,
    "Fully_Finished": True,
    "Pool": False,
    "Garden": False,
    "Beach_Golf": False,
}])

estimated_price = model.predict(property_data)[0]
print(f"Estimated price: {estimated_price:,.0f} EGP")