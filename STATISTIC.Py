import pandas as pd
import numpy as np
import math 

df=pd.DataFrame({"Students":["Amit","Rahul","Priya","neha","karan"],"Marks":[50,60,70,80,90]})

# Zth term 
mean = df["Marks"].mean()
standard_deviation=df["Marks"].std(ddof=0)
df["zscore"]=(df["Marks"]-mean)/standard_deviation
print(df["zscore"])

# Find Covariance and Correlation
df1=pd.DataFrame({"Hour":[1,2,3,4,5],"Marks":[50,55,65,70,80]})

# Manually finding
sd_hours=df1["Hour"].std()
sd_marks=df1["Marks"].std()
mean_hour=df1["Hour"].mean()
mean_marks=df1["Marks"].mean()
df1["x"]=df1["Marks"]-mean_marks
df1["y"]=df1["Hour"]-mean_hour
df1["z"]=df1["x"]*df1["y"]
sum_x=df1["x"].sum()
sum_y=df1["y"].sum()
sum_z=df1["z"].sum()
covariance=math.sqrt(sum_z)
print(covariance)
m=sd_hours*sd_marks
d=covariance/m
print(d)

# Relation with covariance and correlation
covariance = df1["Hour"].cov(df1["Marks"])
correlation = df1["Hour"].corr(df1["Marks"])
print(covariance)
print(correlation)

# Causation - A change in one variable directly or indirectly produces a change in another variable.

# Outliers using zth score
# Threshold is above 3 then it is a outlier.

# Handling Outliers
data = {
    "Customer_ID": range(101, 116),

    "Age": [
        22, 25, 27, 30, 32,
        35, 38, 40, 42, 45,
        28, 31, 34, 37, 50
    ],

    "Monthly_Income": [
        25000, 30000, 35000, 40000, 45000,
        50000, 55000, 60000, 65000, 70000,
        38000, 42000, 48000, 52000, 200000
    ],

    "Purchase_Amount": [
        1000, 1500, 1800, 2200, 2500,
        3000, 3500, 4000, 4500, 5000,
        2000, 2400, 2800, 3200, 50000
    ],

    "Website_Visits": [
        3, 5, 4, 6, 7,
        8, 9, 10, 12, 15,
        5, 6, 8, 9, 25
    ],

    "Discount_Percentage": [
        5, 10, 5, 15, 10,
        20, 15, 25, 20, 30,
        10, 15, 20, 25, 35
    ]
}

new=pd.DataFrame(data)

# Calculate the mean and standard deviation of Monthly Income.
mean_income=new["Monthly_Income"].mean()
sd_income=new["Monthly_Income"].std()
print(mean_income)
print(sd_income)

#Calculate the Z-score of Monthly Income manually.
new["Zth-Income"]=(new["Monthly_Income"]-mean_income)/sd_income
print(new["Zth-Income"])

# Calculate covariance between Monthly Income and Purchase Amount.
cov_1=new["Monthly_Income"].cov(new["Purchase_Amount"])
print(cov_1)

# Calculate covariance between Website Visits and Purchase Amount.
cov_2 = new["Website_Visits"].cov(new["Purchase_Amount"])
print(cov_2)

# Calculate Pearson correlation between Monthly Income and Purchase Amount.
corr_1 = new["Monthly_Income"].corr(new["Purchase_Amount"])
print(corr_1)

# Calculate Spearman correlation between Website Visits and Purchase Amount.
corr_2= new["Website_Visits"].corr(new["Purchase_Amount"])
print(corr_2)

#Calculate Q1, Q3 and IQR for Purchase Amount.
Q1 = df["Purchase_Amount"].quantile(0.25)
Q3 = df["Purchase_Amount"].quantile(0.75)

IQR = Q3 - Q1

print("\nQ1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)


# 8. Calculate lower and upper outlier boundaries

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

print("\nLower Bound:", lower_bound)
print("Upper Bound:", upper_bound)


# 9. Identify outliers using IQR method

iqr_outliers = df[
    (df["Purchase_Amount"] < lower_bound) |
    (df["Purchase_Amount"] > upper_bound)
]

print("\nIQR Outliers:")

print(iqr_outliers[["Customer_ID", "Purchase_Amount"]])


# 10. Identify outliers using Z-score method

df["Purchase_Z_Score"] = zscore(df["Purchase_Amount"])

zscore_outliers = df[
    df["Purchase_Z_Score"].abs() > 3
]

print("\nZ-score Outliers:")

print(zscore_outliers[
    ["Customer_ID", "Purchase_Amount", "Purchase_Z_Score"]
])