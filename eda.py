import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# load data
df = pd.read_csv("data/train.csv")

# preview
print("HEAD")
print(df.head())

# info
print("INFO")
print(df.info())

# describe
print("DESCRIBE")
print(df.describe())

# missing count
print("MISSING COUNT")
print(df.isnull().sum())

# missing percent
print("MISSING %")
print(df.isnull().mean() * 100)



# CLEANING


# fill age median
df['Age'] = df['Age'].fillna(df['Age'].median())

# fill embarked mode
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# drop cabin (too many missing)
df = df.drop('Cabin', axis=1)

# verify again
print("AFTER CLEANING")
print(df.isnull().sum())



# PLOTS


# age distribution
sns.histplot(df['Age'], kde=True)
plt.title("Age Distribution")
plt.savefig("age_distribution.png")
plt.close()

# fare distribution
sns.histplot(df['Fare'], kde=True)
plt.title("Fare Distribution")
plt.savefig("fare_distribution.png")
plt.close()



# STACKED PLOTS


# gender survival table
gender_survival = df.groupby(['Sex', 'Survived']).size().unstack()

# plot gender stacked
gender_survival.plot(kind='bar', stacked=True, color=['blue', 'orange'])
plt.title("Survival by Gender")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.legend(["Dead (0)", "Survived (1)"])
plt.savefig("survival_gender.png")
plt.close()


# class survival table
class_survival = df.groupby(['Pclass', 'Survived']).size().unstack()

# plot class stacked
class_survival.plot(kind='bar', stacked=True, color=['blue', 'orange'])
plt.title("Survival by Class")
plt.xlabel("Class")
plt.ylabel("Count")
plt.legend(["Dead (0)", "Survived (1)"])
plt.savefig("survival_class.png")
plt.close()



# AGE GROUP DEATHS (10 bins)


# create bins
df['Age_bin'] = (df['Age'] // 10) * 10

# filter dead
dead = df[df['Survived'] == 0]

# group by age
dead_by_age = dead.groupby('Age_bin').size()

# plot
dead_by_age.plot(kind='bar')
plt.title("Deaths by Age Group")
plt.xlabel("Age group")
plt.ylabel("Deaths")
plt.xticks(rotation=0)
plt.savefig("deaths_age.png")
plt.close()



# BETTER IMPUTATION 


# copy df
df2 = pd.read_csv("data/train.csv")

# group by class fill age
df2['Age'] = df2.groupby('Pclass')['Age'].transform(
    lambda x: x.fillna(x.mean())
)

# plot compare
sns.histplot(df['Age'], color='blue', label='median', kde=True)
sns.histplot(df2['Age'], color='red', label='class mean', kde=True)

plt.legend()
plt.title("Age Imputation Compare")
plt.savefig("age_compare.png")
plt.close()