import pandas as pd 
import numpy as np 

df  = pd.read_csv('tickets.csv')

#ex_1
#1.1
print(df.shape)
# Columns:10, Row: 1224

print(df.sample(1))
#קריאת שירות

# Identifier:
#     ticket_id
#     technician
# category:
#     unit
#     equipment
#     priority
#     status
# date:
#     opened
#     closed
# numerical quantity:
#     parts_cost
#     labor_hours

print(df.dtypes)
# date:
# opened           str
# closed           str
# int/float:
# parts_cost       str
# labor_hours      str

#1.2
rows = ["ticket_id",     "opened",     "closed" , "unit", "equipment",  "priority", "technician" ,"parts_cost" ,"labor_hours"  ,"status"]
for i in rows:
    print(f'{i}: {df[i].isna().sum()}, {(df[i].isna().mean()*100).round(2)}')
# opened: 2, 0.16
# closed: 119, 9.72
# parts_cost: 7, 0.57
# labor_hours: 3, 0.25
print("--->>")
for i in rows:
    print(df[i].sort_values())
#in Columns parts_cost USD
#in Columns labor_hours TBD

print(df[df["closed"].isna()]["status"].value_counts())
#יש 5 שכבר סגורות

#1.3
print(df["equipment"].unique())
#25 vs 5
print(df["priority"].unique())
#3 vs 3
print(df["status"].unique())
#10 vs 2
print(df["unit"].unique())
#25 vs 5

#1.4
#$ and USD
# -

#ex_2
df = df.drop_duplicates()

