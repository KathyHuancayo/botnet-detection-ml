# -*- coding: utf-8 -*-
"""
Created on Fri May  8 10:17:37 2020

@author: Sony
"""

#PROCESSING
import time
import os
import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
plt.style.use('fivethirtyeight')
import warnings
warnings.filterwarnings('ignore')
#LOAD THE DATA
os.getcwd()


os.chdir("C://Users//Sony//Desktop//TESIS 2")

df = pd.read_csv('CIC_AWS_Filtrado.csv', keep_default_na=False, na_values=[""])
df.head(10)

#PREPARE THE DATA
from sklearn.model_selection import train_test_split
from sklearn.model_selection import cross_val_score, cross_val_predict, KFold
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn import tree
import sklearn.metrics
from sklearn.metrics import confusion_matrix, multilabel_confusion_matrix
from sklearn.metrics import classification_report
from sklearn import metrics


df1 = df[['Dst_Port','Protocol','Flow_Duration','Tot_Fwd_Pkts','Tot_Bwd_Pkts',
          'TotLen_Fwd_Pkts','TotLen_Bwd_Pkts','Fwd_Pkt_Len_Mean','Fwd Pkt Len Max','Fwd Pkt Len Min',
          'Bwd_Pkt_Len_Mean','Flow_Byts/s','Flow_Pkts/s','Fwd_Pkts/s','Bwd_Pkts/s','Subflow_Fwd_Byts','Subflow_Bwd_Byts','Subflow_Bwd_Pkts','Subflow_Fwd_Pkts']]   

features =  ['Dst_Port','Protocol','Flow_Duration','Tot_Fwd_Pkts','Tot_Bwd_Pkts',
             'TotLen_Fwd_Pkts','TotLen_Bwd_Pkts','Fwd_Pkt_Len_Mean','Fwd Pkt Len Max','Fwd Pkt Len Min',
             'Bwd_Pkt_Len_Mean','Flow_Byts/s','Flow_Pkts/s','Fwd_Pkts/s','Bwd_Pkts/s','Subflow_Fwd_Byts','Subflow_Bwd_Byts','Subflow_Bwd_Pkts','Subflow_Fwd_Pkts']

y=df.Output
print(y)


df.shape
df.dtypes
df.dtypes

print("NUMBER OF SAMPLES PER CLASS: ")
print(df.groupby('Output').size())

#GETTING TEST AND TRAIN DATA
X_train, X_test, y_train, y_test = train_test_split( df1, y, test_size = 0.2,
                                                    random_state =0 )

X_train.shape
X_test.shape
y_train.shape
y_test.shape

start = time.time()
from sklearn.ensemble import RandomForestClassifier

# Create the model 
model = RandomForestClassifier( bootstrap=True, ccp_alpha=0.0, class_weight=None,
                       criterion='gini', max_depth=22, max_features=19,
                       max_leaf_nodes=None, max_samples=None,
                       min_impurity_decrease=0.0, min_impurity_split=None,
                       min_samples_leaf=10, min_samples_split=10,
                       min_weight_fraction_leaf=0.0, n_estimators=12,
                       n_jobs=None, oob_score=False, random_state=0, verbose=0,
                       warm_start=False)
# train!
model.fit(X_train, y_train)
end = time.time()
print ("Random Forest", end - start)
predictions = model.predict(X_test)

print(model.score(X_test,y_test))

list(zip(X_train, model.feature_importances_))

#------------------------------RESULTS REPORT BY CLASS-------------------------------
print(classification_report(y_test,predictions))
print("PRECISION FOR DETECTING BENIGN TRAFFIC ", metrics.precision_score(y_test, predictions, pos_label=0)*100)

print("PRECISION FOR DETECTING THE BOTNET ", metrics.precision_score(y_test, predictions, pos_label=1)*100)

print("RECALL FOR DETECTING BENIGN TRAFFIC: ", metrics.recall_score(y_test, predictions, pos_label=0)*100)

print("RECALL FOR DETECTING THE BOTNET: ", metrics.recall_score(y_test, predictions, pos_label=1)*100)

print ("MODEL ACCURACY:  ", sklearn.metrics.accuracy_score(y_test, predictions, normalize=True)*100)

# VALIDATE MODEL
name='RANDOM FOREST'
results = cross_val_score(model, X_train, y_train,scoring='accuracy', cv=5)
print("Accuracy: %.3f%% (%.3f%%)" % (results.mean()*100, results.std()*100))
print ('CROSS-VALIDATION SCORES:')
print(results)

# PREDICT BENIGN

X_test = pd.DataFrame(columns=('Dst_Port','Protocol','Flow_Duration','Tot_Fwd_Pkts','Tot_Bwd_Pkts',
          'TotLen_Fwd_Pkts','TotLen_Bwd_Pkts','Fwd_Pkt_Len_Mean','Fwd Pkt Len Max','Fwd Pkt Len Min',
          'Bwd_Pkt_Len_Mean','Flow_Byts/s','Flow_Pkts/s','Fwd_Pkts/s','Bwd_Pkts/s','Subflow_Fwd_Byts','Subflow_Bwd_Byts','Subflow_Bwd_Pkts','Subflow_Fwd_Pkts','Output'))
X_test.loc[0] = (3389,17,119996043,40,56,1175,45187,0,0,29.375,806.9107143,386.3627403,0.800026381,0.333344325,0.466682056,1175,45187,56,40,0)
y_pred = model.predict(X_test.drop(['Output'], axis = 1))
print("Prediction: " + str(y_pred))
y_proba = model.predict_proba(X_test.drop(['Output'], axis = 1))
print("Probability of correct prediction: " + str(np.round(np.asarray(y_proba[0][y_pred])* 100, 2)))

# PREDICT BOT

X_test = pd.DataFrame(columns=('Dst_Port','Protocol','Flow_Duration','Tot_Fwd_Pkts','Tot_Bwd_Pkts',
          'TotLen_Fwd_Pkts','TotLen_Bwd_Pkts','Fwd_Pkt_Len_Mean','Fwd Pkt Len Max','Fwd Pkt Len Min',
          'Bwd_Pkt_Len_Mean','Flow_Byts/s','Flow_Pkts/s','Fwd_Pkts/s','Bwd_Pkts/s','Subflow_Fwd_Byts','Subflow_Bwd_Byts','Subflow_Bwd_Pkts','Subflow_Fwd_Pkts','Output'))
X_test.loc[0] = (8080,6,10869,3,4,326,129,0,0,108.6666667,32.25,41862.17683,644.0334897,276.0143527,368.019137,326,129,4,3,1)
y_pred = model.predict(X_test.drop(['Output'], axis = 1))
print("Prediction: " + str(y_pred))
y_proba = model.predict_proba(X_test.drop(['Output'], axis = 1))
print("Probability of correct prediction: " + str(np.round(np.asarray(y_proba[0][y_pred])* 100, 2)))

