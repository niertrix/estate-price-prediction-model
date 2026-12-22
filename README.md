
# Overview

This project is a machine learning model that predicts the prices of real estate units in Egypt through receiving a list of parameters that are typically relevant to the pricing of Egyptian real estate pricing

## Dataset

This model will be trained on the [Egyptian Real Estate Listings dataset](https://www.kaggle.com/datasets/hassankhaled21/egyptian-real-estate-listings). The dataset includes ~20,000 rows of real estate property listings that are collected from [PropertyFinder Egypt](https://www.propertyfinder.eg/en)
Here is a quick overview of the data:

|Column|Description|
|------|-----------|
|url|Direct link to the property listing on PropertyFinder Egypt.|
|price|Property price in Egyptian Pounds.|
|description|Detailed property description.|
|location|Full location including compound, city, and governorate.|
|type|Property type (e.g. Apartment, Villa, Townhouse, etc.).|
|size|Property size in both square feet and square meters.|
|bedrooms|Number of bedrooms.|
|bathrooms|Number of bathrooms.|
|available_from|Availability date for the property.|
|payment_method|Payment method (e.g., Cash, Installments).|
|down_payment|Down payment amount|

## EDA

The first step in this project is to analyze our data and extract all the information and features in it.

Here's an overview of what the data looks like initially:

![Original Data](/assets/images/screenshots/original-data.png)

From this screenshot, we can see that the data has some problems in it.

1. The _url_ column points to the URL of the original unit, which isn't actually that useful when training a Machine Learning model on local data.
2. The numerical values in _price_ and _down_payment_ are seperated with commas.
3. Additionally, the values in _down_payement_ contain "EGP", which will be a problem when converting the column's type to a **float**
4. The _description_ and _location_ columns contain information that is non-coherent to a simple machine learning model. To deal with this data as is, we will need a Large Language Model (LLM). Maybe in the future?
5. _size_ contains the sizes of the unit in both square meters and square feet. We will need to split them.
6. _bedrooms_ and _bathrooms_ contain values like "7+" instead of discrete values, which means we will need to deal with them by either including all the extra numbers along with the "7+" category or make up new values and randomly distribute them across the units. In this project, we stuck to simply including all the values as "7+" since the numbers of bathrooms and bedrooms in a unit rarely exceed 7 in the first place.
7. _bedrooms_ has two unique problems as well. First, it includes the addition of a maid along with the number, which means, we will need to extract that information in a seperate column to be able to convert the column to an **int**. Units without bedrooms are also recorded as "studio" instead of "0" so we will need to replace those.

After cleaning the data and converting the columns to their correct data types, the data will look like this:

![Clean Data](/assets/images//screenshots/final-data.png)

Finally, we make some light visualization with matplotlib to figure out the distribution of the data.

![Figure 1: Data Visualization](/assets/images/figures/figure_1.png)

## Building the Model

## Under Construction

This README is still under construction 👷. Please await further updates.

🚧🚧🚧🚧🚧🚧🚧🚧🚧🚧🚧
