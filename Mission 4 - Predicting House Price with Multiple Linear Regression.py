#!/usr/bin/env python
# coding: utf-8

# # Mission 4 - Predicting House Price with Multiple Linear Regression
# ### Introduction:
# In this mission, you will be working with a real estate dataset to perform Exploratory Data Analysis (EDA) and create a Multiple Linear Regression (MLR) model to predict the Price of a house based on various features such as Square Feet, Number of Bedrooms, Number of Bathrooms, and other factors.
# 
# The dataset includes the following columns:
# 
# **Square_Feet:** The total area of the house in square feet.
# 
# **Num_Bedrooms:** The number of bedrooms in the house.
# 
# **Num_Bathrooms:** The number of bathrooms in the house.
# 
# **Num_Floors:** The number of floors in the house.
# 
# **Garage_Size:** The size of the garage.
# 
# **Location_Score:** A score representing the desirability of the location.
# 
# **Distance_to_Center:** The distance (in km) to the city center.
# 
# **Price:** The price of the house (target variable).

# ## Step 1: Loading and Understanding the Data
# Start by loading the dataset into a Pandas DataFrame. Inspect the first few rows of the dataset and understand its structure.
# 
# Task 1.1: The data is stored in Azure Blob Storage. To connect to Azure Blob Storage, we will use a connection string that contains authentication details such as the account name and account key. See the credentials below.
# 
# Task 1.2: Load the dataset into a Pandas DataFrame from the CSV file stored in Blob Storage. Name the dataframe as df_house_price.
# 
# Task 1.3: Display the first few rows.
# 
# Task 1.4: Check the data types and null values.

# In[1]:


connect_str = "DefaultEndpointsProtocol=https;AccountName=level5data;AccountKey=cWgxWhPELQdrW0sIgA/eXM8/k9+xdaELukN8sg5imfhm4wVIJQFmypEph/Ppy500v41mYT+iCBbC+AStsfHbAQ==;EndpointSuffix=core.windows.net"
container_name = "businesscases"
blob_name = "house_sales_prediction.csv"


# In[2]:


#TASK 1.1
import pandas as pd
from azure.storage.blob import BlobServiceClient
from io import StringIO

#Azure Blob storage connection string
connect_str = "DefaultEndpointsProtocol=https;AccountName=level5data;AccountKey=cWgxWhPELQdrW0sIgA/eXM8/k9+xdaELukN8sg5imfhm4wVIJQFmypEph/Ppy500v41mYT+iCBbC+AStsfHbAQ==;EndpointSuffix=core.windows.net"
container_name = "businesscases"
blob_name = "house_sales_prediction.csv"

#create a BlobServiceClient uisng the connection string
blob_service_client = BlobServiceClient.from_connection_string(connect_str)

# Get the container client
container_client = blob_service_client.get_container_client(container_name)

#Get the blob client for specific file
blob_client = container_client.get_blob_client(blob_name)

#Download the blob as a string
blob_data = blob_client.download_blob()
csv_content = blob_data.readall().decode('utf-8')

#TASK 1.2
#convert the csv string to a pandas Dataframe
df_house_price = pd.read_csv(StringIO(csv_content))
#TASK 1.3
#Display the first few rows
display(df_house_price)


# In[3]:


#TASK 1.4: Check the data types and null values.
df_house_price.dtypes

df_house_price.info()


# In[4]:


#There is no null , still check the missing values
df_house_price.isnull().sum()



# ## Step 2: Exploratory Data Analysis (EDA)
# In this step, you will perform some basic EDA to understand the relationships between the features and the target variable (Price). This includes visualising the data, checking for correlations, and identifying patterns.
# 
# Task 2.1: Check summary statistics for the dataset.
# 
# Task 2.2: Visualise the relationship between Square Feet and Price using a scatter plot.
# 
# Task 2.3: Visualise the distribution of the Price variable using a histogram.
# 
# Task 2.4: Compute and visualize the correlation matrix between the features.
# 
# Task 2.5: Write 1–2 sentences explaining the insights from each visualisation.

# In[5]:


# Code Here Step 2
#TASK 2.1 Check summary statistics for the dataset.
df_house_price.describe()


# In[6]:


#median of House Price
median_Price = df_house_price['Price'].median()
mode_Price = df_house_price['Price'].mode()
print(f"Price- median:{median_Price}, mode: {mode_Price}")


# In[7]:


#Task 2.2: Visualise the relationship between Square Feet and Price using a scatter plot.
get_ipython().system('pip install seaborn')
get_ipython().system('pip install matplotlib')

import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(10,8))
sns.scatterplot(x='Square_Feet', y='Price', data = df_house_price)
plt.title('Relationship between Square_Feet and Price')
plt.xlabel('Square_Feet')
plt.ylabel('Price')
plt.show()


# #Conclusion from scatter plot graph visualisation:
# This graph shows us the positive relationship between square_feet and house price,Generally house with larger square feet tends to have higher price, but the prices are spreadout,
# because the other factors may also affect the price.
# 
# #Insights:
# suggest, we cant say that the price depends only on square feet. some smaller houses also have high prices,which suggest that other factor may infuence the selling price, 
# so house size has an impact on the selling price, but its not the only factor.
# 

# In[8]:


#Task 2.3: Visualise the distribution of the Price variable using a histogram.
plt.figure(figsize=(8,6))
sns.histplot(df_house_price['Price'], bins=10, kde = True)
plt.title('The distribution of price variable')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.show()


# #conclusion:
# The histogram graph shows us that most houses are price between$500000 dollar and $700000 dollars.
# There are fewer houses in the lower and high price ranges.
# 
# #Insights:
# Most houses are concentrated in the middle price range. Very expensive and very low range are less in the dataset.
# 
# 

# In[9]:


#Task 2.4: Compute and visualize the correlation matrix between the features
#select only numeric columns for correlation
numeric_df = df_house_price.select_dtypes(include=['float64','int64'])

#calculate the correlation matrix
correlation_matrix = numeric_df.corr()

#Heatmap of correlation using matplotlib
plt.figure(figsize=(8,6))
plt.imshow(correlation_matrix,cmap='coolwarm',interpolation='none')
plt.colorbar()
plt.xticks(range(len(correlation_matrix.columns)), correlation_matrix.columns,rotation=45)
plt.yticks(range(len(correlation_matrix.columns)),correlation_matrix.columns)
plt.title('Correlation Matrix')
plt.show()


# This correlation matrix shows us strong positive relationship with house price compared to the other variables.
# Insight: The house size and the number of bedrooms is the strong relationship in this graph, other variables are weaker relationship when compare with others.

## MY CONTRIBUTION (OWNED TASK 3-RUBY)
# ## Step 3: Creating a Multiple Linear Regression (MLR) Model
# In this step, we will use Multiple Linear Regression to predict the Price of the house based on the features. We will split the data into a training set and a testing set, fit the model, and evaluate its performance.
# 
# Task 3.1: Split the dataset into features (X) and target variable (y).
# 
# Task 3.2: Split the data into training (80%) and testing (20%) sets.
# 
# Task 3.3: Train the Multiple Linear Regression (MLR) model using the training data.
# 
# Task 3.4: Create a scatter plot comparing the actual prices and predicted prices for the test set.
# 
# Task 3.5: Evaluate the model using Root Mean Squared Error (RMSE) and interpret the results.
# 
# Task 3.6: Write 1–2 sentences explaining the insights from the visualisation.

# In[10]:


df_house_price.columns


# In[11]:


#Task 3.1 Split the Data into Features (x) and Target (y)

x = df_house_price[['Square_Feet', 'Num_Bedrooms', 'Num_Floors', 'Location_Score']]
y = df_house_price['Price']


# In[12]:


#Task 3.2 Split the data into training (80%) and testing (20%) sets


from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size= 0.2, random_state=32)
#display the split data
print(f"Training Data: {x_train.shape}, Testing Data: {x_test.shape}")


# In[13]:


#Task 3.3 Train the Multiple Linear Regression Model

from sklearn.linear_model import LinearRegression

#Initialize the Linear Model
model_lr = LinearRegression()

#fit the model on training data
model_lr.fit(x_train, y_train)

#Make predictions on the test data
y_pred_lr = model_lr.predict(x_test)


# In[14]:


#Task 3.4: Create a scatter plot comparing the actual prices and predicted prices for the test set.
plt.figure(figsize=(10,6))
plt.scatter(y_test, y_pred_lr, color='Blue')
plt.title('Multiple Linear Regression: Actual vs Predicted House Prices')
plt.xlabel('Actual_House_Prices')
plt.ylabel('Predicted_House_Prices')
plt.show()


# In[15]:


#Task 3.5: Evaluate the model using Root Mean Squared Error (RMSE) and interpret the results.
# Calculate RMSE for MLR
from sklearn.metrics import mean_squared_error
import numpy as np
rmse_lr = np.sqrt(mean_squared_error(y_test, y_pred_lr))
print(f"Root mean squared error(RMSE) for MLR: {rmse_lr}")


# #Task 3.6: Insights of Scatter plot and RMSE
# The Multiple Linear Regression model achieved an RMSE of approximately 68,386. 
# This indicates that there is a considerable difference between some actual and predicted house prices. 
# The Actual vs Predicted scatter plot shows a positive relationship, meaning that the model generally predicts higher prices for higher-priced houses. 
# However, the spread of the points indicates that the predictions are not perfectly accurate and there is room for improvement in the model.

# ## Step 4: Compare with Random Forest Regressor
# Task 4.1: Train a Random Forest Regressor model and evaluate its performance.
# 
# Task 4.2: Create a scatter plot comparing the actual prices and predicted prices for the Random Forest model.
# 
# Task 4.3: Compare the RMSE values of both the MLR and Random Forest models. Which model performs better?

# In[17]:


# Task 4.1: Train Random Forest Regressor

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np
from sklearn.model_selection import train_test_split

# Initialise Random Forest model
model_rf = RandomForestRegressor(
n_estimators=100,
random_state=32
)
x = df_house_price[['Square_Feet', 'Num_Bedrooms', 'Num_Floors', 'Location_Score']]
y = df_house_price['Price']
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size= 0.2, random_state=32)
# Train the model
model_rf.fit(x_train, y_train)

#Initialize the Linear Model
model_lr = LinearRegression()

#fit the model on training data
model_lr.fit(x_train, y_train)

#Make predictions on the test data
y_pred_lr = model_lr.predict(x_test)
# Make predictions
y_pred_rf = model_rf.predict(x_test)

# Evaluate model performance
rmse_rf = np.sqrt(mean_squared_error(y_test, y_pred_rf))
rmse_lr = np.sqrt(mean_squared_error(y_test, y_pred_lr))
r2_rf = r2_score(y_test, y_pred_rf)

# Display results
print("Random Forest RMSE:", rmse_rf)
print("Random Forest R2 Score:", r2_rf)

# Task 4.2: Actual vs Predicted House Prices - Random Forest

plt.figure(figsize=(10, 6))

plt.scatter(y_test, y_pred_rf, color='green', alpha=0.7)

# Add reference line
plt.plot(
[y_test.min(), y_test.max()],
[y_test.min(), y_test.max()],
color='red',
linestyle='--'
)

plt.title('Random Forest: Actual vs Predicted House Prices')
plt.xlabel('Actual House Prices')
plt.ylabel('Predicted House Prices')

plt.show()

#Task 4.3: Compare RMSE of both models

print("Multiple Linear Regression RMSE:", rmse_lr)
print("Random Forest RMSE:", rmse_rf)

# Compare model performance
if rmse_rf < rmse_lr:
    print("Random Forest performs better.")
elif rmse_lr < rmse_rf:
    print("Multiple Linear Regression performs better.")
else:
    print("Both models perform equally.")


# ## Step 5: Conclusion and Insights
# Task 5.1: Insights and Recommendations.
# 
# Based on the RMSE and visualisations, summarise which model performs better and why.
# 
# Discuss any improvements that could be made to both models.

# Task 5.1: Insights and Recommendations
# 1. Model Performance and Insights
# Based on the RMSE results and the model visualisations, Multiple Linear Regression performs slightly better than the Random Forest model in predicting house prices.
# 
# Multiple Linear Regression: Achieved an RMSE of 68,386.28, indicating a lower prediction error.
# 
# Random Forest: Achieved an RMSE of 69,677.46 and an R² score of 0.6337, meaning it explains approximately 63.37% of the variation in house prices.
# 
# The lower RMSE of Multiple Linear Regression indicates that its predicted house prices are slightly closer to the actual prices compared with Random Forest.
# 
# The visualisations can also help identify how closely the predicted prices match the actual house prices. A model with points closer to the diagonal reference line generally provides more accurate predictions.
# 
# 2. Possible Improvements to the Models
# 
# Multiple Linear Regression:
# 
# Perform feature selection to identify the most influential variables affecting house prices.
# 
# Check for multicollinearity between independent variables.
# 
# Include additional features such as property age, location, property condition and distance to amenities.
# 
# Identify and handle outliers that may affect prediction accuracy.
# 
# Apply feature transformations where relationships between variables are not linear.
# 
# Random Forest:
# 
# Tune hyperparameters such as n_estimators, max_depth and min_samples_split.
# 
# Experiment with different numbers of decision trees to improve prediction accuracy.
# 
# Use cross-validation to evaluate model performance more reliably.
# 
# Include additional relevant property features to improve predictions.
# 
# Adjust the maximum tree depth to reduce overfitting.
# 
