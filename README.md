# 🛍️ Customer Segmentation using K-Means Clustering

## 📘 Project Overview
This project performs customer segmentation analysis using **K-Means clustering** on Mall Customer data from Kaggle.  
The goal is to identify distinct customer groups based on their **age, annual income, and spending behavior** to help businesses target their marketing strategies effectively.

---

## 🎯 Project Objectives
1. Load and explore the customer dataset  
2. Perform data cleaning and preprocessing  
3. Conduct Exploratory Data Analysis (EDA)  
4. Visualize customer patterns and distributions  
5. Apply **K-Means clustering** to segment customers  
6. Analyze and profile each customer segment  
7. Provide actionable business insights  

---

## 📊 Dataset Information
- **Source:** [Kaggle - Customer Segmentation Tutorial in Python](https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python/data)
- **File used:** `Mall_Customers.csv`
- **Features:**
  - `CustomerID` – Unique ID of each customer  
  - `Gender` – Male/Female  
  - `Age` – Age of the customer  
  - `Annual Income (k$)` – Income in thousands of dollars  
  - `Spending Score (1–100)` – Score assigned based on customer behavior and spending nature  

---

## ⚙️ Tools & Technologies Used
- **Programming Language:** Python  
- **Libraries:**  
  `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`  
- **Environment:** Jupyter Notebook  
- **Visualization Tools:** Matplotlib, Seaborn  

---

## 🔍 Methodology
1. **Data Cleaning:**  
   - Checked for missing values and data types  
   - Verified categorical and numerical distributions  

2. **Exploratory Data Analysis (EDA):**  
   - Visualized gender, age, income, and spending score distributions  
   - Explored relationships using scatter plots (Age vs Spending, Income vs Spending)  
   - Grouped customers by **Age Group** and **Income Group**  

3. **Feature Scaling:**  
   - Standardized numerical features before clustering  

4. **Finding Optimal Clusters:**  
   - Used the **Elbow Method** to determine the best number of clusters (k=5)  

5. **K-Means Clustering:**  
   - Applied clustering on scaled features: `Age`, `Annual Income`, `Spending Score`  
   - Labeled customer segments in the dataset  

6. **Cluster Profiling:**  
   - Analyzed demographics and behavior of each cluster  
   - Created visual insights for age, gender, income, and spending distribution per cluster  

---

<pre> ```python import pandas as pd import seaborn as sns import matplotlib.pyplot as plt df = pd.read_csv('Mall_Customers.csv') sns.scatterplot(data=df, x='Annual Income (k$)', y='Spending Score (1-100)') plt.show() ``` </pre>


## 📈 Key Results & Insights
- Identified **5 distinct customer clusters** with unique age–income–spending characteristics.  
- Found that:
  - Young high-income customers form a key spending group.  
  - Mid-aged customers tend to have stable but moderate spending habits.  
  - Some clusters represent budget-conscious customers despite higher income.  

These insights can help businesses personalize marketing, offer targeted promotions, and enhance customer retention.

---

## 📂 Repository Structure

