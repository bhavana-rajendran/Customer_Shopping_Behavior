
import pandas as pd
import mysql.connector
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

df = pd.read_csv("customer_shopping_behavior.csv")

print(df.head())

df.info()

#Summary statistics using describe() method
print(df.describe(include='all'))

# Find the number of missing values (NULL values) in each column of your dataset
print(df.isnull().sum())

#used for handling missing values in the review_rating column by filling them with the median rating of their respective category.
df['Review Rating']=df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))

#Snake Casing: Convert column names to snake_case
df.columns = df.columns.str.lower().str.replace(' ', '_')
df=df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})

print(df.columns)

#making a new column called age_group based on the age column using pd.qcut() function to categorize customers into four age groups: Young Adult, Adult, Middle Aged, and Senior. The qcut() function divides the age data into quantiles, ensuring that each group has approximately the same number of observations. The labels parameter is used to assign meaningful names to each age group.
labels=['Young_Adult','Adult','Middle_Aged','Senior']
df['age_group']=pd.qcut(df['age'],q=4,labels=labels)
print(df[['age', 'age_group']].head(10))

#create a new column purchase_frequency_days
frequency_mapping={
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-Weekly': 14,
    'Annually': 365,
    'Every 3 Months': 90
}
df['purchase_frequency_days']=df['frequency_of_purchases'].map(frequency_mapping)
print(df[['frequency_of_purchases', 'purchase_frequency_days']].head(10))

#comparison of discount_applied and promo_code_used columns to see if there is any correlation between the two variables. 
print(df[['discount_applied','promo_code_used']].head(10))

#Dropping the promo_code_used column from the DataFrame since it is redundant and not needed for further analysis.
df=df.drop('promo_code_used',axis=1)
print(df.columns)

df.to_csv("customer_shopping_behavior_cleaned.csv", index=False)

print("Cleaned data saved successfully!")


mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Ammu@2002",
    database="customer_db"
)

print("MySQL connected successfully!")

connection_url = URL.create(
    drivername="mysql+mysqlconnector",
    username="root",
    password="Ammu@2002",
    host="localhost",
    port=3306,
    database="customer_db"
)

engine = create_engine(connection_url)

df.to_sql(
    name="customer_shopping",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data uploaded successfully!")