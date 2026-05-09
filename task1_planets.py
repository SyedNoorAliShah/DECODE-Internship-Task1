import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('planets')

print('=' * 60)
print('     DECODE INTERNSHIP - TASK 1')
print('     Planets Dataset Analysis')
print('=' * 60)

print(f'\nRows    : {df.shape[0]}')
print(f'Columns : {df.shape[1]}')

print('\nColumns and Data Types:')
print(df.dtypes)

print('\nFirst 5 Rows:')
print(df.head())

print('\nBasic Statistics:')
print(df.describe().round(2))

print('\nMissing Values:')
print(df.isnull().sum())

print('\nDiscovery Methods:')
print(df['method'].value_counts())

method = df['method'].mode()[0]
first_year = int(df['year'].min())
last_year = int(df['year'].max())
avg_dist = round(df['distance'].mean(), 2)

print('\nQuick Insights:')
print('Most common method   : ' + method)
print('First discovery year : ' + str(first_year))
print('Last discovery year  : ' + str(last_year))
print('Avg distance (ly)    : ' + str(avg_dist))

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle('Planets Dataset Overview', fontsize=16, fontweight='bold')
df['method'].value_counts().plot(kind='barh', ax=axes[0], color='#6c5ce7')
axes[0].set_title('Discovery Methods')
df['year'].value_counts().sort_index().plot(ax=axes[1], color='#00cec9', marker='o')
axes[1].set_title('Discoveries Per Year')
df['distance'].dropna().plot(kind='hist', bins=30, ax=axes[2], color='#fd79a8')
axes[2].set_title('Distance from Earth')
plt.tight_layout()
plt.savefig('planets_overview.png', dpi=150, bbox_inches='tight')
plt.show()
print('\nTask 1 Complete!')
