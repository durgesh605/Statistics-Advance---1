""" 
Q8. Question:
You have two sets of data representing the incomes of two different professions:
Profession A: [48, 52, 55, 60, 62]
Profession B: [45, 50, 55, 52, 47]
Perform an F-test to determine if the variances of the two professions' incomes are equal.
Task: Use Python to calculate the F-statistic and p-value for the given data.
Objective: Gain experience in performing F-tests and interpreting the results in terms of variance comparison.
Answer:
In this question, we want to check whether the two professions have similar income variation or not. To do this, we compare 
their sample variances using an F-test. The F-test works by dividing the larger variance by the smaller variance, so the F-value 
is always positive. If the p-value is large (more than 0.05), it means the difference in variances is not statistically 
significant, and we can say the variances are equal for practical purposes.

So, we will calculate the variance of Profession A and Profession B, compute the F-statistic, and then compute the p-value 
using Python.
"""
import numpy as np
from scipy import stats

# Data
A = np.array([48, 52, 55, 60, 62])
B = np.array([45, 50, 55, 52, 47])

# Sample variances
varA = np.var(A, ddof=1)
varB = np.var(B, ddof=1)

# F-statistic (larger variance / smaller variance)
F = varA / varB if varA > varB else varB / varA

# Degrees of freedom
df1 = len(A) - 1
df2 = len(B) - 1

# Two-tailed p-value
p_value = 2 * min(stats.f.cdf(F, df1, df2), 1 - stats.f.cdf(F, df1, df2))

print("Variance A:", varA)
print("Variance B:", varB)
print("F-statistic:", F)
print("p-value:", p_value)
#-----------------------------------------------------------
"""
Q9. Question:
Conduct a one-way ANOVA to test whether there are any statistically significant differences in average heights between three different regions with the following data:
Region A: [160, 162, 165, 158, 164]
Region B: [172, 175, 170, 168, 174]
Region C: [180, 182, 179, 185, 183]
Task: Write Python code to perform the one-way ANOVA and interpret the results
Objective: Learn how to perform one-way ANOVA using Python and interpret F-statistic and p-value.
Answer:
In this question, we want to find out if the average heights from the three regions are different from each other or not. 
To do this, we use a statistical test called one-way ANOVA. ANOVA compares the variation between groups and within groups. 
If the variation between groups is much larger than within groups, then the group means are likely different.
One-way ANOVA gives us two important values:
1 F-statistic – tells us how big the difference is between groups.
2 p-value – tells us if the difference is statistically significant.
If the p-value is less than 0.05, we say that at least one region has a significantly different mean height.
"""
import numpy as np
from scipy import stats

# Data
A = np.array([160, 162, 165, 158, 164])
B = np.array([172, 175, 170, 168, 174])
C = np.array([180, 182, 179, 185, 183])

# One-way ANOVA
F_stat, p_value = stats.f_oneway(A, B, C)

print("F-statistic:", F_stat)
print("p-value:", p_value)
