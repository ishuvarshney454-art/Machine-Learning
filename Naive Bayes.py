from sklearn.naive_bayes import GaussianNB

X = [[1,2], [2,3], [3,1], [6,5], [7,7], [8,6]]
y = [0,0,0,1,1,1]

model = GaussianNB()
model.fit(X, y)

print(model.predict([[5,5]]))