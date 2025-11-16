# 🛍️ Customer Segmentation using K-Means Clustering

---
## 📌 Table of Contents
- <a href="#project-overview">Projrct Overview</a>
- <a href="#project-objectives">Project Objectives</a>
- <a href="#dataset-information">Dataset Information</a>
- <a href="#tools--technologies-used">Tools & Technologies Used</a>
- <a href="#methodology">Methodology</a>
- <a href="#key-insights-from-clustering">Key Insights from Clustering</a>
- <a href="#author--contact">Author & Contact</a>

---
<h2><a class="anchor" id="project-overview"></a>Project Overview</h2>

This project performs customer segmentation analysis using **K-Means clustering** on Mall Customer data from Kaggle.  
The goal is to identify distinct customer groups based on their **age, annual income, and spending behavior** to help businesses target their marketing strategies effectively.

---
<h2><a class="anchor" id="project-objectives"></a>Project Objectives</h2>

1. Load and explore the customer dataset  
2. Perform data cleaning and preprocessing  
3. Conduct Exploratory Data Analysis (EDA)  
4. Visualize customer patterns and distributions  
5. Apply **K-Means clustering** to segment customers  
6. Analyze and profile each customer segment  
7. Provide actionable business insights  

---
<h2><a class="anchor" id="dataset-information"></a>Dataset Information</h2>

- **Source:** [Kaggle - Customer Segmentation Tutorial in Python](https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python/data)
- **File used:** `Mall_Customers.csv`
- **Features:**
  - `CustomerID` – Unique ID of each customer  
  - `Gender` – Male/Female  
  - `Age` – Age of the customer  
  - `Annual Income (k$)` – Income in thousands of dollars  
  - `Spending Score (1–100)` – Score assigned based on customer behavior and spending nature  

---
<h2><a class="anchor" id="tools--technologies-used"></a>Tools & Technologies Used</h2>

- **Programming Language:** Python  
- **Libraries:**  
  `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`  
- **Environment:** Jupyter Notebook  
- **Visualization Tools:** Matplotlib, Seaborn  

---
<h2><a class="anchor" id="methodology"></a>Methodology</h2>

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
<h2><a class="anchor" id="key-insights-from-clustering"></a>Key Insights from Clustering</h2>



- Identified **5 distinct customer clusters** with unique age–income–spending characteristics.  
Below are the main customer segments identified through K-Means clustering:

### 🧍‍♂️🧍‍♀️ Cluster 0 – Mature, Balanced Spenders  
- Moderate Age (~55), balanced Income and Spending.  
- Represents steady, reliable customers with consistent buying behavior.  
- **Strategy:** Maintain engagement through loyalty rewards and personalized offers.

---

### 💎 Cluster 1 – Young, High-Income, High-Spending Trendsetters  
- Relatively younger group with very high income and high spending score.  
- Represents premium shoppers — key drivers of profit.  
- **Strategy:** Focus on exclusivity — premium memberships, early access to collections.

---

### 🎯 Cluster 2 – Young, Average Income, High Spending  
- Younger audience with mid-range income but very active spending behavior.  
- Indicates aspirational buyers who value experience and trends.  
- **Strategy:** Target through social media, seasonal offers, and influencer campaigns.

---

### 😴 Cluster 3 – Older, Low Income, Low Spending  
- Higher average age, lowest income and spending levels.  
- Conservative buyers with minimal engagement.  
- **Strategy:** Use awareness campaigns or family offers; low marketing priority.

---

### 💼 Cluster 4 – Mid-Age, High Income, Low Spending  
- Good income but low spending score, suggesting savings-oriented or selective shoppers.  
- **Strategy:** Upsell through trust-building, product quality, and value-based promotions.

---
<h2><a class="anchor" id="author--contact"></a>Author & Contact</h2>

**Anushka Mishra**  
Data Analyst  
📧 Email: anushka28mishra@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/anushka-mishra-a084121b4/)  
