import pandas as pd 
import numpy as np 

df  = pd.read_csv('tickets.csv')
rows = ["ticket_id",     "opened",     "closed" , "unit", "equipment",  "priority", "technician" ,"parts_cost" ,"labor_hours"  ,"status"]

#ex_2
df = df.drop_duplicates()

df["unit"] = df["unit"].str.strip().str.title()
df["equipment"] = df["equipment"].str.strip().str.title()
df["status"] = df["status"].str.strip().str.title()

print(df["unit"].value_counts())
print(df["equipment"].value_counts())
print(df["status"].value_counts())

df["labor_hours"] = df["labor_hours"].str.replace("TBD", "")
df["labor_hours"] = df["labor_hours"].str.replace("pending", "")
df["parts_cost"] = df["parts_cost"].str.replace("pending", "")
df["parts_cost"] = df["parts_cost"].str.replace("$", "", regex =False)
df["parts_cost"] = df["parts_cost"].str.replace("USD", "")
df["parts_cost"] = df["parts_cost"].str.replace(",", "")
df["labor_hours"] = pd.to_numeric(df["labor_hours"], downcast='integer')
df["parts_cost"] = pd.to_numeric(df["parts_cost"], downcast='integer')
print(df["labor_hours"].dtype)
print(df["parts_cost"].dtype)

df["opened"]

