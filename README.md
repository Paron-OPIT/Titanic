Titanic Dataset – Exploratory Data Analysis

1. Introduction

In this project, I chose the Titanic dataset because its relatively simple structure and popularity made it easier to understand the assessment's required tasks. As this is my first project of this kind, it also helped me learn the basics of exploratory data analysis more effectively.

The dataset contains records of 891 passengers and includes 12 features. These features describe aspects such as demographic information, travel class, and whether the passenger survived.



2. Dataset Description

The dataset contains the following types of features:

* Numerical: Age, Fare, SibSp, Parch  
* Categorical: Sex, Embarked, Pclass  
* Text: Name, Ticket, Cabin  

Initial inspection shows that the dataset contains missing values in three columns:

* Age: 177 missing values (~20%)  
* Cabin: 687 missing values (~77%)  
* Embarked: 2 missing values  



3. Data Preprocessing

3.1 Missing Value Detection and Quantification

Missing values were detected using `.isnull()` and quantified both in absolute numbers and percentages.

3.2 Handling Missing Data

The following decisions were made:

* Age: Filled with median  
→ more robust than mean for skewed distributions  

* Embarked: Filled with mode  
→ only 2 missing values  

* Cabin: Dropped  
→ too many missing values (~77%)  

After preprocessing, no missing values remained in the dataset.



4. Exploratory Data Analysis

4.1 Age Distribution

The age distribution is slightly right-skewed, with most passengers aged 20–40.

![Age Distribution](images/age_distribution.png)



4.2 Survival by Gender

Female passengers had a significantly higher survival rate compared to male passengers.

![Survival by Gender](images/survival_gender.png)



4.3 Survival by Passenger Class

Passengers in first class had a much higher survival rate compared to those in second and third class.

![Survival by Class](images/survival_by_class.png)



4.4 Fare Distribution

The fare distribution is highly skewed, with most passengers paying relatively low ticket prices, while a small number paid significantly higher fares.

![Fare Distribution](images/fare_distribution.png)



4.5 Deaths by Age Group

The number of deaths is highest in the 20–40 age group.

![Deaths by Age](images/deaths_age.png)



4.6 Age Imputation Comparison

At the end of the analysis, I wanted to try an additional experiment based on an idea from an external source. The goal was to compare how two different approaches to handling missing age values can affect the dataset.

I compared median imputation with a class-based mean imputation (grouped by passenger class). The results show slightly different distributions, suggesting that using passenger class information may preserve the underlying patterns of the data more accurately.

![Age Imputation Comparison](images/age_compare.png)



5. Observations and Data Limitations

While exploring the dataset, some interesting observations were made:

* The maximum age in the dataset is 80.  
It is not clear whether this is a real value or if the dataset has a cap (upper limit) for age.  

* The ticket prices show a very uneven distribution.  
There is a noticeable gap between mid-range fares (around 200–300) and very high fares (above 500).  

* However, after some external research, it was found that:  
  * First-class tickets could cost up to £870 at the time  
  * One luxury tickets reached prices of around $2560  

This suggests that the high fare values in the dataset are realistic and not necessarily outliers or errors.



6. Testing

Basic tests were implemented to verify the correctness of the data processing steps.

The tests include:

* Checking that the dataset loads correctly  
* Verifying that missing values are handled properly  
* Making sure that the dataset is not empty  

Both PASS and FAIL test cases were included to demonstrate correctness and error handling.



7. Conclusion

The analysis shows that missing data treatment is a critical step in data preprocessing.  
Simple techniques such as median and mode imputation can effectively clean the dataset.

The EDA revealed strong relationships between survival and features such as gender and passenger class, while additionally highlighting limitations and uncertainties in the dataset.





8. Project Structure
project/
│
├── images/
│
├── data/
│ └── train.csv
│
├── eda.py
├── README.md
│
└── tests/
└── test_eda.py