###linear regression

# import numpy as np
# from sklearn.linear_model import LinearRegression
# age=np.array([5,6,7,8,9,10]).reshape(1,-1)
# student_class=np.array([1,2,3,4,5,6])
# model=LinearRegression()
# model.fit(age,student_class)
# result=model.predict([[age]])
# print("preddicted class:",result)



###polynomial regression 


  # polynomail regression


# import numpy as np
# import matplotlib.pyplot as plt
# from sklearn.linear_model import LinearRegression
# from sklearn.preprocessing import PolynomialFeatures
# from sklearn.metrics import r2_score
# x=np.array([1,2,3,4,5,6,7,8,9,10]).reshape(-1,1)
# y=np.array([1,4,9,16,25,36,49,64,81,100])
# poly=PolynomialFeatures(degree=2)
# x_poly=poly.fit_transform(x)
# model=LinearRegression()
# model.fit(x_poly,y)
# y_pred=model.predict(x_poly)
# print("intercept:",model.intercept_)
# print("coefficients:",model.coef_)
# print("r2 score:",r2_score(y,y_pred))
# plt.scatter(x,y,color='blue',label='actual')
# plt.plot(x,y_pred,color='red',label='polynomial fit')
# plt.title("polynomial regression (Degree=2)")
# plt.xlabel("x")
# plt.ylabel("y")
# plt.legend()
# plt.grid(True)
# plt.show()




# ###logistic regression


# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LogisticRegression
# from sklearn.metrics import accuracy_score
# data={
#     'hours_studied': [1,2,3,4,5,6,7,8,9,10],
#     'result': [0,0,0,0,1,1,1,1,1,1]
# }
# df=pd.DataFrame(data)
# x=df[['hours_studied']]
# y=df['result']
# x_train,x_test,y_train,y_test=train_test_split(x,y, test_size=0.2,random_state=42)
# model=LogisticRegression()
# model.fit(x_train,y_train)
# y_pred=model.predict(x_test)
# print("predictions:",y_pred)
# print("accuracy:",accuracy_score(y_test,y_pred))
# hours=float(input("ente rthe number of hours"))
# # prediction=model.predict([[hours]])
# # prob=model.predict)prob([[hours]])[0][1]
# prediction=model.predict([[hours]])[0]
# if prediction>=0.5:
#   print("you RE LIKELY to pass")
# else:
#   print("you ARE likely to fail")




# ###Decision trees

# import pandas as pd
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.model_selection import train_test_split
# from sklearn import tree
# import matplotlib.pyplot as plt
# data={
#         'hours_studied': [1,2,3,4,5,6,7,8,9,10],
#         'result': [0,0,0,0,1,1,1,1,1,1]
# }
# df=pd.DataFrame(data)
# x=df[['hours_studied']]
# y=df['result']
# x_train,x_test,y_train,y_test=train_test_split(x,y, test_size=0.2,random_state=42)
# model=DecisionTreeClassifier()
# model.fit(x_train,y_train)
# hour=float(input("enter the number of hours you studied:"))
# prediction=model.predict([[hours]])
# if prediction[0]==1:
#   print("you ARE LIKELY to pass")
# else:
#   print("you ARE likely to fail")




# ###TASK using LR

# import numpy as np
# from sklearn.linear_model import LogisticRegression
# X = np.array([
#     [3, 5, 4],
#     [0, 0, 0],
#     [4, 6, 5],
#     [0, 1, 0],
#     [3, 4, 4],
#     [0, 0, 1]
# ])

# y = np.array([1,0,1,0,1,0])
# model = LogisticRegression()
# model.fit(X,y)
# links = int(input("Enter number of links in email: "))
# spam_words = int(input("Enter number of spam words: "))
# special = int(input("Enter number of special characters: "))
# prediction = model.predict([[links,spam_words,special]])
# if prediction[0] == 1:
#     print("This Email is SPAM")
# else:
#     print("This Email is NOT SPAM")





# ###TASK 2 using decision tree
# import numpy as np
# from sklearn.tree import DecisionTreeClassifier
# X = np.array([
#     [3,5,4],
#     [0,0,0],
#     [4,6,5],
#     [0,1,0],
#     [3,4,4],
#     [0,0,1]
# ])

# y = np.array([1,0,1,0,1,0])
# model = DecisionTreeClassifier()
# model.fit(X,y)
# links = int(input("Enter number of links in email: "))
# spam_words = int(input("Enter number of spam words: "))
# special = int(input("Enter number of special characters: "))

# prediction = model.predict([[links,spam_words,special]])

# if prediction[0] == 1:
#     print("This Email is SPAM")
# else:
#     print("This Email is NOT SPAM")


#using logistc regression TEXT
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

data = {
    "email": [
        "lotterywinner123@gmail.com",
        "freegiftpromo@yahoo.com",
        "winmoneyfast@spam.com",
        "offerprize@deal.com",
        "johnsmith@gmail.com",
        "projectteam@company.com",
        "student2024@college.edu",
        "meetingupdate@office.com"
    ],

    "label": [
        "spam","spam","spam","spam",
        "ham","ham","ham","ham"
    ]
}

df = pd.DataFrame(data)

df["label"] = df["label"].map({"ham":0, "spam":1})

X = df["email"]
y = df["label"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(X)

model = LogisticRegression()
model.fit(X, y)

email = input("Enter an email address: ")

email_vector = vectorizer.transform([email])

prediction = model.predict(email_vector)

if prediction[0] == 1:
    print("This email address is likely SPAM")
else:
    print("This email address is NOT spam")




##using decision tree TEXT
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.tree import DecisionTreeClassifier
data = {
    "email":[
        "lotterywinner123@gmail.com",
        "freegiftpromo@yahoo.com",
        "winmoneyfast@spam.com",
        "offerprize@deal.com",
        "johnsmith@gmail.com",
        "projectteam@company.com",
        "student2024@college.edu",
        "meetingupdate@office.com"
    ],
    
    "label":[
        "spam","spam","spam","spam",
        "ham","ham","ham","ham"
    ]
}

df = pd.DataFrame(data)
df['label'] = df['label'].map({'ham':0,'spam':1})

X = df['email']
y = df['label']

# Convert email text into numeric features
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(X)

model = DecisionTreeClassifier()
model.fit(X,y)
email = input("Enter an email address: ")
email_vector = vectorizer.transform([email])
prediction = model.predict(email_vector)
if prediction[0] == 1:
    print("This email address is likely SPAM")
else:
    print("This email address is NOT spam")