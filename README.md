# Production Time Analysis

### Statistical Modeling with Python Using the Continuous Uniform Distribution, Central Limit Theorem (CLT), and Normal Approximation.

## Overview

This project is a Python-based statistical analysis tool designed to evaluate production time and estimate the probability of meeting a production target within a given shift.

The program uses probability distributions and statistical methods to model production time variability and support data-driven decision-making in manufacturing environments.

Users can enter production parameters, and the program calculates expected production time, variance, standard deviation, and the probability of completing the required production within the available time.

## Statistical Methods

The analysis is based on the following statistical concepts:

**1. Continuous Uniform Distribution**

Production time per unit is modeled using a continuous uniform distribution, assuming that all production times within a specified interval are equally likely.

The expected value and variance are calculated as:

- Expected Value: μ = (a + b) / 2
- Variance: σ² = (b − a)² / 12

**2. Central Limit Theorem (CLT)**

The Central Limit Theorem is applied to model the total production time of multiple units.

As the number of independent production units increases, the distribution of total production time approaches a normal distribution.

**3. Normal Approximation and Z-score**

The normal distribution is used to estimate the probability of meeting the production target.

The Z-score measures how far the production target is from the expected total production time in terms of standard deviations.

## Program Features

- User-defined production parameters.
- Calculation of expected production time per unit.
- Calculation of variance and standard deviation.
- Estimation of total production time.
- Application of the Central Limit Theorem.
- Calculation of Z-score.
- Estimation of the probability of meeting the production target.

## Sample Output

```text
PRODUCTION ANALYSIS
----------------------------------
Expected Production Time [per unit]: 6.00 Minutes
Variance [per unit]: 1.33
Standard Deviation [per unit]: 1.15 Minutes

Expected Production Time [total]: 468.00 Minutes
Variance [total]: 104.00
Standard Deviation [total]: 10.20 Minutes

Z-score: 1.18
Probability of Meeting Production Target: 88.03%
```

## Technologies Used

- Python
- Probability and Statistics
- Continuous Uniform Distribution
- Central Limit Theorem
- Normal Distribution

## Application in Industrial Engineering

This project demonstrates how probability theory and statistical modeling can be applied to manufacturing operations.

By estimating the probability of meeting production targets, this approach can help with production planning, capacity analysis, and understanding process variability.

## Project Purpose

The purpose of this project is to apply theoretical concepts from probability and statistics to a practical production scenario while developing programming and analytical skills in Python.

---

**Author:**

Sajad Mehrabi | Industrial Engineering Student

20 Dec 2026
