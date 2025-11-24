#!/usr/bin/env python
# coding: utf-8

# In[2]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression


# In[3]:


df=pd.read_excel("superstore.xlxs.xlsx")


# In[4]:


df.describe()


# In[5]:


df.columns


# In[6]:


df.info()


# In[7]:


df.shape


# In[8]:


df.isnull().sum()


# In[9]:


df.duplicated().sum()


# In[10]:


df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month_name()
df['Month_Number'] = df['Order Date'].dt.month
df['Profit_Ratio'] = df['Profit'] / df['Sales']
df['Cost_Price'] = df['Sales'] - df['Profit']


# In[11]:


df.columns


# In[12]:


df['Year']


# In[13]:


df['Month']


# In[14]:


df['Month_Number']


# In[15]:


df['Profit_Ratio']


# In[16]:


df['Cost_Price']


# In[17]:


df["Sales"].sum()


# In[18]:


df["Profit"].sum()


# sales by category

# In[19]:


df.groupby('Region')['Sales'].sum().sort_values(ascending=False)


# In[20]:


df.groupby('Category')['Sales'].sum().sort_values(ascending=False)


# In[21]:


df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)


# In[22]:


Monthly=df.groupby('Month_Number')['Sales'].sum().sort_values(ascending=False)


# In[23]:


# 1)best selling product
import matplotlib.pyplot as plt
prod = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)
colors=["grey"]*len(prod)
colors[0]="red"
plt.text(prod.values[0],0,prod.values[0],color="black")
plt.barh(prod.index, prod.values,color=colors)
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.show()



# In[24]:


prod


# In[25]:


df.columns


# In[26]:


#2) peak sales month
import matplotlib.pyplot as plt
mon = df.groupby('Month_Number')['Sales'].sum().sort_values(ascending=False)
colors=["grey"]*len(mon)
peak_index=0
low_index=-1
colors[peak_index]="red"
colors[low_index]="blue"
plt.text(mon.index[0], mon.values[0],mon.values[0], color='black')
plt.text(mon.index[-1], mon.values[-1],mon.values[-1], color='black')

plt.bar(mon.index, mon.values,color=colors)
plt.title("peak sales month")
plt.ylabel("Sales")
plt.xlabel("Month_Number")
plt.show()


# In[27]:


mon


# In[28]:


# 3)categories and regions contributing revenue

import matplotlib.pyplot as plt
cat = df.groupby('Category')['Sales'].sum().sort_values(ascending=False).head(10)
colors=["grey"]*len(cat)
colors[0]="red"
colors[-1]="blue"
plt.text(cat.index[0], cat.values[0],cat.values[0], color='black')
plt.text(cat.index[-1], cat.values[-1],cat.values[-1], color='black')

plt.bar(cat.index, cat.values,color=colors)
plt.title("category wise sales")
plt.ylabel("Sales")
plt.xlabel("Category")
plt.show()


# In[29]:


import matplotlib.pyplot as plt
reg= df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
colors=["grey"]*len(reg)
colors[0]="red"
colors[-1]="blue"
plt.text(reg.index[0], reg.values[0],reg.values[0], color='black')
plt.text(reg.index[-1], reg.values[-1],reg.values[-1], color='black')

plt.bar(reg.index, reg.values,color=colors)
plt.title("region wise sales")
plt.ylabel("Sales")
plt.xlabel("Region")
plt.show()


# In[ ]:




