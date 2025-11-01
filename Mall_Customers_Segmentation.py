#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')


# In[2]:


df = pd.read_csv('Mall_customers.csv')


# df.info()

# In[4]:


df.head()


# In[5]:


df.describe()


# In[6]:


df.shape


# In[7]:


df.columns


# In[8]:


df.dtypes


# In[9]:


df.isnull().sum()


# In[10]:


df.Gender.value_counts()


# In[11]:


df.Gender.value_counts(normalize = True) *100


# In[12]:


(df['Gender'].value_counts() / len(df)) * 100


# In[13]:


#EDA
#Gender distribution
plt.figure(figsize=(6,4))
sns.countplot(data=df, x='Gender', palette='Set2')
plt.title('Gender Distribution')
plt.show()


# In[14]:


#Age distribution
df['Age'].plot(kind='density', title='Age Distribution', grid = True)
plt.show()


# In[15]:


#Annual Income Distribution
df['Annual Income (k$)'].plot(kind='density', title='Annual Income Distribution', grid = True)
plt.show()


# In[16]:


#Spending Score Distribution 
df['Spending Score (1-100)'].plot(kind='density', title='Spending Score Distribution', grid = True)
plt.show()


# In[17]:


#Income VS Spending 
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x='Annual Income (k$)', y='Spending Score (1-100)', hue='Gender', palette='Set1')
plt.title('Annual Income vs Spending Score')
plt.show()


# In[18]:


#Age Vs Spending
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x='Age', y='Spending Score (1-100)', hue='Gender', palette='Set1')
plt.title('Age vs Spending Score')
plt.show()


# In[19]:


#Age Vs Income
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x='Age', y='Annual Income (k$)', hue='Gender', palette='Set1')
plt.title('Age vs Annual Income')
plt.show()


# In[20]:


#Customer Distribution by Age group
age_bins = [18, 25, 35, 50, 70]
age_labels = ['18-25: Young Adults', '26-35: Prime Shoppers', '36-50: Mid-Age Consumers', '51-70: Seniors']
df['Age_Group'] = pd.cut(df['Age'], bins=age_bins, labels=age_labels)
plt.figure(figsize=(10, 6))
df['Age_Group'].value_counts().sort_index().plot(kind='bar')
plt.title('Customer Distribution by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Number of Customers')
plt.xticks(rotation=45)
plt.show()


# In[21]:


#Income groups
income_bins = [0, 30, 60, 90, 200]
income_labels = ['Low', 'Medium', 'High', 'Very High']
df['Income_Group'] = pd.cut(df['Annual Income (k$)'], bins=income_bins, labels=income_labels)
df['Income_Group'].value_counts().sort_index().plot(kind='bar')


# In[22]:


#Selecting Features for Clusrtering
X = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']].values


# In[23]:


#Feature Scaling
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


# In[24]:


#Finding K Number of Clusters(Elbow Method)
from sklearn.cluster import KMeans

wcss = []
for i in range(1,11):
    kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

# Plot Elbow Curve
plt.figure(figsize=(8,5))
plt.plot(range(1, 11), wcss, marker='o', linestyle='--')
plt.title('The Elbow Method')
plt.xlabel('Number of Clusters')
plt.ylabel('WCSS (Within-Cluster Sum of Squares)')
plt.grid(True)
plt.show()


# In[25]:


#K-Means Model Building and Assignment
kmeans = KMeans(n_clusters=5, init='k-means++', random_state=42, n_init=10) # Added n_init=10
df['Cluster'] = kmeans.fit_predict(X_scaled)

# Plotting the model
plt.figure(figsize=(8, 4))
colors = ['black', 'blue', 'green', 'pink', 'purple']
for cluster_num in range(5):
    cluster_data = df[df['Cluster'] == cluster_num]
    plt.scatter(cluster_data['Annual Income (k$)'], 
                cluster_data['Spending Score (1-100)'], 
                c=colors[cluster_num], 
                label=f'Group {cluster_num}', 
                alpha=0.7)
plt.title('Customer Segments (Income vs. Spending Score)')
plt.xlabel('Annual Income (k$)')
plt.ylabel('Spending Score (1-100)')
plt.legend(title='Cluster')
plt.show()


# In[26]:


# Gender Distribution in all Clusters (Side-by-Side Pie Charts)
fig, axes = plt.subplots(2, 3, figsize=(10, 5))
axes = axes.flatten()
plt.suptitle('Gender Distribution in All Clusters', fontsize=16, y=1.02)
for cluster_num in range(5):
    cluster_data = df[df['Cluster'] == cluster_num]
    cluster_data['Gender'].value_counts(normalize=True).plot(
        kind='pie', 
        ax=axes[cluster_num], 
        autopct='%1.1f%%', 
        labels=cluster_data['Gender'].value_counts().index, 
        legend=False,
        fontsize=10
    )
    axes[cluster_num].set_title(f'Cluster {cluster_num}', fontsize=12)
    axes[cluster_num].set_ylabel('')
# Hide the unused 6th subplot
axes[5].axis('off') 
plt.tight_layout(rect=[0, 0, 1, 0.98])
plt.show()


# In[27]:


#Age Distribution in all Clusters
spending_bins = [0, 33, 66, 100]
spending_labels = ['Low', 'Medium', 'High']
df['Spending_Category'] = pd.cut(df['Spending Score (1-100)'], bins=spending_bins, labels=spending_labels)


# In[28]:


for cluster_num in range(5):
    cluster_data = df[df['Cluster'] == cluster_num]
    plt.figure(figsize=(2, 2))
    cluster_data['Age_Group'].value_counts(normalize=True).plot(kind='pie', autopct='%1.1f%%')
    plt.title(f'Age Group Distribution in Cluster {cluster_num}')
    plt.ylabel('')
    plt.show()


# In[29]:


#Income Group Distribution in all clusters
for cluster_num in range(5):
    cluster_data = df[df['Cluster'] == cluster_num]
    plt.figure(figsize=(2, 2))
    cluster_data['Income_Group'].value_counts(normalize=True).plot(kind='pie', autopct='%1.1f%%')
    plt.title(f'Income Group Distribution in Cluster {cluster_num}')
    plt.ylabel('')
    plt.show()


# In[30]:


#Spending Category Distribution by Gender
gender_spending = pd.crosstab(df['Gender'], df['Spending_Category'], normalize='index') * 100
gender_spending.plot(kind='pie', subplots=True, figsize=(11, 4), autopct='%1.1f%%')
plt.suptitle('Spending Category Distribution by Gender')
plt.show()


# In[31]:


cluster_summary = df.groupby('Cluster')[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']].mean().round(1)
cluster_summary


# In[32]:


#Clusterwise Key Features
cluster_summary.plot(kind='bar', figsize=(8,5))
plt.title('Cluster-wise Average of Key Features')
plt.ylabel('Average Value')
plt.xticks(rotation=0)
plt.show()


# In[33]:


#Exporting files for dashboard
df_export = pd.read_csv('Mall_customers.csv')
df_export['Cluster'] = df['Cluster']
df_export['Age_Group'] = df['Age_Group']
df_export['Income_Group'] = df['Income_Group']

df_export.to_csv('Clustered_Mall_Customers.csv', index=False)
print("SUCCESS: 'Clustered_Mall_Customers.csv' exported (Main data table).")


# In[34]:


segment_analysis = (
    df.groupby('Cluster')
    .agg(
        Count=('Age', 'count'),
        Avg_Age=('Age', 'mean'),
        Avg_Income_k=('Annual Income (k$)', 'mean'),
        Avg_Spending_Score=('Spending Score (1-100)', 'mean'),
        Male_Pct=('Gender', lambda x: (x == 'Male').sum() / len(x) * 100)
    )
    .round(1)  # <— Apply rounding *after* aggregation
    .reset_index()
)

# Rename columns to be Power BI-friendly
segment_analysis.rename(
    columns={
        'Avg_Income_k': 'Avg Income (k$)',
        'Male_Pct': 'Male Pct (%)'
    },
    inplace=True
)

segment_analysis.to_csv('Cluster_Summary_Analysis.csv', index=False)
print("SUCCESS: 'Cluster_Summary_Analysis.csv' exported (Summary table).")


# In[ ]:





# In[ ]:




