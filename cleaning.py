import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv('TELECOM ANALYSIS/DATA.CSV')
print(df.head())
print(df.info())
print(df.isnull().sum())

# chart1 shows the gender by total charges
count_data = df.groupby('Gender')['Total Charges'].sum()
count_data=count_data/100000
plt.bar(count_data.index,count_data.values,color = 'green')
plt.xlabel('gender')
plt.ylabel('sum to total charges(in lakhs)')
plt.ticklabel_format(style='plain',axis ='y')
plt.title("Total charges by Gender")
plt.show()

# chart2 showing composition of contract type
contract = df['Contract Type'].value_counts()
plt.pie(contract.values, labels=contract.index, autopct='%1.1F%%')
plt.title("Composition of Contract Type")
plt.show()

# chart 3 show churn by contract type
churn = df[df['Churn Label']=='Yes']
churn_by_gender = df.groupby('Contract Type')['Churn Label'].count()
plt.plot(churn_by_gender.index,churn_by_gender.values)
plt.title("Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of churned Customers")
plt.show()

# chart 4 churn by international plan
churn = df[df['Churn Label']=='Yes']
intl_churn = churn['Intl Plan'].value_counts()
plt.plot(intl_churn.index,intl_churn.values)
plt.title("Churn by Intl Plan")
plt.xlabel("churn label..yes/no")
plt.ylabel("Number of churned customers")
plt.show()

# chart 5 top 10 state by churn
churn = df[df['Churn Label']=='Yes']
churn_state = churn['State'].value_counts().head(5)
plt.bar(churn_state.index,churn_state.values,color = 'pink')
plt.xlabel("State")
plt.ylabel("Number of churned customer")
plt.title("Churn by state")
plt.show()



