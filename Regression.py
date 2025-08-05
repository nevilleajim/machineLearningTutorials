# import pandas as pd
# import math, datetime
# import numpy as np
# from sklearn import preprocessing, model_selection, svm
# from sklearn.linear_model import LinearRegression
# import matplotlib.pyplot as plt
# from matplotlib import style

# style.use('ggplot')

# nasdaqdatalink.ApiConfig.api_key = "b4UmfsnSELoF5KbmNrCF"
# df = nasdaqdatalink.get_table("SHARADAR/SEP")

# df = df[['open', 'high', 'low', 'volume', 'closeadj']]
# df['HL_PCT'] = (df['high'] - df['closeadj']) / df['closeadj'] * 100.0
# df['PCT_change'] = (df['closeadj'] - df['open']) / df['open'] * 100.0
# # print(df[df['closeadj'] == 0])

# df = df[['closeadj', 'HL_PCT', 'PCT_change', 'volume']]  #this are the features
# # print(df.head())

# forecast_col = 'closeadj'
# df.fillna(-99999, inplace=True)

# forecast_out = int(math.ceil(0.001*len(df)))                  #ceil rounds up every number for e.g, 0.2 = 1
# df['label'] = df[forecast_col].shift(-forecast_out)
# # print(df.tail())

# X = np.array(df.drop(['label'], axis=1))
# X = preprocessing.scale(X)
# X = X[:-forecast_out]
# X_lately = X[-forecast_out:]

# df.dropna(inplace=True)
# y = np.array(df['label'])
# y = np.array(df['label'])

# # print(len(X), len(y))

# #Splitting the data into the test set and training set
# X_train, X_test, y_train, y_test = model_selection.train_test_split(X, y, test_size=0.1)

# # Training ang testing the model using Linear Regression
# clf = LinearRegression()
# clf.fit(X_train, y_train)
# accuracy = clf.score(X_test, y_test)

# print(accuracy)

# forecast_set = clf.predict(X_lately)
# print(forecast_set, accuracy, forecast_out)

# df['Forecast'] = np.nan

# last_date = df.iloc[-1].name
# last_unix = last_date.timestamp()
# one_day = 86400
# next_unix = last_unix + one_day

# for i in forecast_set:
#       next_day = datetime.datetime.fromtimestamp(next_unix)
#       next_unix += one_day
#       df.loc[next_day] = [np.nan for _ in range(len(df.columns)-1) + [i]]