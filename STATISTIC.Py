# Statistics Basics 


# Import all the modules
import pandas as pd
import numpy as np
import math 
from scipy import stats

# Dataset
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
Q1 = new["Purchase_Amount"].quantile(0.25)
Q3 = new["Purchase_Amount"].quantile(0.75)
IQR = Q3 - Q1
print("\nQ1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

# Calculate lower and upper outlier boundaries
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
print("\nLower Bound:", lower_bound)
print("Upper Bound:", upper_bound)

# Identify outliers using IQR method
iqr_outliers = new[(new["Purchase_Amount"] < lower_bound) | (new["Purchase_Amount"] > upper_bound)]
print("\nIQR Outliers:")
print(iqr_outliers[["Customer_ID", "Purchase_Amount"]])

# Identify outliers using Z-score method
new["Z_Score"] = (new["Purchase_Amount"]-mean_income
) / sd_income
zscore_outliers = new[ new["Z_Score"].abs() > 3]
print("\nZ-score Outliers:")
print(zscore_outliers[["Customer_ID", "Purchase_Amount", "Z_Score"]])

# Sample variance total will be n-1 instead of n in total population
# Degree of Freedom - (n-1)
# Bessel correction - dividing with less to have a correction


## Methods of Sampling
# Probability - Random, Systematic, Stratified, Cluster
# Non-Probability - Quota, Snowball, Purposive

#Probability
#Random - Every member of the population has an equal chance of being selected.
#Systematic - Selects members at regular intervals from a list.
#Stratified - Divides the population into groups and randomly selects members from each group.
#Cluster - Divides the population into clusters and randomly selects entire clusters.

#Non-Probability
#Quota - Selects participants based on predefined group quotas.
#Snowball - Existing participants refer or recruit new participants.
#Purposive - Selects participants based on specific characteristics or research objectives.

# Sample Error
np.random.seed(42)
population = pd.Series(np.random.normal(60000, 10000, 10000))
sample = population.sample(n=100,random_state=42)
population_mean = population.mean()
sample_mean = sample.mean()
sampling_error = sample_mean - population_mean

print("Population Mean:", population_mean)
print("Sample Mean:", sample_mean)
print("Sampling Error:", sampling_error)
print("Absolute Error:", abs(sampling_error))

# Confidence level values and intervals
sample_mean = 60000
population_std = 10000
n = 100
confidence_level = 0.95
alpha = 1 - confidence_level
# Z-critical value
z_critical = stats.norm.ppf(1 - alpha / 2)
# Standard error
standard_error = population_std / np.sqrt(n)
# Margin of error
margin_of_error = z_critical * standard_error
# Confidence interval
lower_limit = sample_mean - margin_of_error
upper_limit = sample_mean + margin_of_error

print("Z-critical:", z_critical)
print("Standard Error:", standard_error)
print("Margin of Error:", round(margin_of_error, 2))
print("Lower Limit:", round(lower_limit, 2))
print("Upper Limit:", round(upper_limit, 2))

np.random.seed(42)

population = pd.DataFrame({

    "Customer_ID": range(1, 10001),

    "Region": (
        ["North"] * 4000 +
        ["South"] * 3000 +
        ["East"] * 2000 +
        ["West"] * 1000
    ),

    "Age": np.random.randint(
        18, 65, 10000
    ),

    "Monthly_Income": np.random.normal(
        50000, 8000, 10000
    ).round(2),

    "Purchase_Amount": np.random.normal(
        5000, 1000, 10000
    ).round(2),

    "Customer_Rating": np.random.randint(
        1, 6, 10000
    )

})
#Part A – Population vs Sample
# Calculate the population size.
size = population["Customer_ID"].count()
# Calculate the population mean of Monthly Income.
mean_month = population["Monthly_Income"].mean()
# Calculate the population standard deviation of Purchase Amount.
satd = population["Purchase_Amount"].std()


#Part B – Sampling Methods
#Select 200 customers using simple random sampling.
sample_new = population.sample(n=200,random_state=42)
#Select 5% of the population using random sampling.



#Part C – Sampling Error and Standard Error
#Calculate the sampling error for Monthly Income.
samplemean = sample_new["Monthly_Income"].mean()
sampling_error = samplemean - mean_month


#Part D – Confidence Intervals
#Calculate a 95% Z-confidence interval for Purchase Amount using known population standard deviation.
cl=0.95
a = 1 - cl
z = stats.norm.ppf(1 - a / 2)
error = satd / np.sqrt(size)
margin_error = z * error
# Confidence interval
lower = samplemean - margin_error
upper = samplemean + margin_error
print(upper)
print(lower)

# Population size
population_size = len(population)

# Population mean of Monthly Income
population_mean_income = population["Monthly_Income"].mean()

# Population standard deviation of Purchase Amount
population_std_purchase = population["Purchase_Amount"].std(ddof=0)

print("Part A- Population vs Sample")
print("Population Size:", population_size)
print("Population Mean of Monthly Income:", population_mean_income)
print("Population Standard Deviation of Purchase Amount:", population_std_purchase)
# Simple Random Sampling (200 customers)
sample_200 = population.sample(n=200, random_state=42)

print("Part B – Simple Random Sampling")
print(sample_200.head())
print("Sample Size:", len(sample_200))


# Random Sampling (5% of population)
sample_5_percent = population.sample(frac=0.05, random_state=42)

print("\n5% Random Sample")
print(sample_5_percent.head())
print("Sample Size:", len(sample_5_percent))
# Calculate sample mean of Monthly Income
sample_mean_income = sample_200["Monthly_Income"].mean()

# Calculate sampling error
sampling_error = sample_mean_income - population_mean_income

print("Part C – Sampling Error")
print("Population Mean:", population_mean_income)
print("Sample Mean:", sample_mean_income)
print("Sampling Error:", sampling_error)


## P-Value

# H0: Probability of heads is 50% or less (p <= 0.5).
#     Not biased towards heads.

# H1: Probability of heads is greater than 50% (p > 0.5).
#     Biased towards heads.

# Small p-value:
# Stronger evidence against H0.
# Reject null hypothesis - biased towards heads.

# Large p-value:
# Insufficient evidence against H0.
# Accept null hypothesis - not biased towards heads

from scipy.stats import binomtest
for heads in [5, 7, 9, 10]:
    result = binomtest(
        k=heads,
        n=10,
        p=0.5,
        alternative="greater"
    )
    print(
        "Heads:", heads,
        "P-value:", result.pvalue
    )

# if p-value < significant value reject hypothesis.

# Given:
n=30
mean_IQ_score_test = 112.5
mean_IQ_score_population = 100
std = 15
alpha = 0.05
zth = (mean_IQ_score_test - mean_IQ_score_population)/(std/math.sqrt(n))
print(zth)

# P-value 
if zth > alpha:
    print("Accept")
elif zth < alpha: 
    print("Reject")

# 1-tail 
z_critical= stats.norm.ppf(95)
print(z_critical)
if zth >= z_critical:
    print("Reject H0")
    print("Sales have significantly increased.")
else:
    print("Fail to reject H0")

# 2-tail
z_lower = stats.norm.ppf(1-alpha)
z_higher = stats.norm.ppf(1-alpha/2)
print(z_lower,z_higher)

# t-score calculation
population_mean=75
sample=16
sample_mean=78
sample_std=6
alpha = 0.05
# T-score
t=(sample_mean-population_mean)/(sample_std/sample)
print(t)
degree_of_freedom = sample -1

# Question: Two separate groups of students (Group A with 12 students and Group B with 10 students) take the same quiz. Group A has a mean score of 78 with a standard deviation of 6, and Group B has a mean score of 73 with a standard deviation of 7. At α = 0.05 (assuming equal population variances), is there a significant difference between the two group means?
# Question: Eight runners record their 5k times (in minutes) before and after a 4-week training plan. The mean difference (Before - After) is 1.5 minutes, with a standard deviation of the differences of 1.2 minutes. At α = 0.05, did the training plan reduce 5k times.

# Paried one 
it = np.array([60000, 65000, 70000, 75000, 80000])

hr = np.array([45000, 50000, 55000, 60000, 65000])

alpha = 0.05

# Sample Means
mean1 = np.mean(it)
mean2 = np.mean(hr)

# Sample Variances
var1 = np.var(it, ddof=1)
var2 = np.var(hr, ddof=1)

# Sample Sizes
n1 = len(it)
n2 = len(hr)

# Standard Error
se = np.sqrt(var1 / n1 + var2 / n2)

# T-statistic
t_stat = (mean1 - mean2) / se

# Welch Degrees of Freedom
df = (var1 / n1 + var2 / n2)**2 / (
    (var1 / n1)**2 / (n1 - 1)
    + (var2 / n2)**2 / (n2 - 1)
)

# Critical Value
t_critical = stats.t.ppf(1 - alpha / 2, df)

print("IT Mean:", mean1)
print("HR Mean:", mean2)
print("T-statistic:", t_stat)
print("Degrees of Freedom:", df)
print("Critical Value:", t_critical)

if abs(t_stat) >= t_critical:
    print("Reject H0")
else:
    print("Fail to reject H0")

# Two tailed 2 sample 

# Given data
n1, x1, s1 = 12, 13.4, 0.8  # Group A (New Routine)
n2, x2, s2 = 12, 14.1, 1.0  # Group B (Standard Routine)
alpha = 0.05

# Perform two-sample t-test assuming equal variances
t_stat, p_val = stats.ttest_ind_from_stats(
    mean1=x1, std1=s1, nobs1=n1,
    mean2=x2, std2=s2, nobs2=n2,
    equal_var=True
)

# Calculate degrees of freedom and critical t-value (two-tailed)
df = n1 + n2 - 2
t_crit = stats.t.ppf(1 - alpha / 2, df)

print(f"Degrees of Freedom: {df}")
print(f"t-statistic: {t_stat:.4f}")
print(f"Critical t-value: ±{t_crit:.4f}")
print(f"p-value: {p_val:.4f}")

# Decision rule
if p_val < alpha:
    print("Reject the null hypothesis: Significant difference exists.")
else:
    print("Fail to reject the null hypothesis: No significant difference.")