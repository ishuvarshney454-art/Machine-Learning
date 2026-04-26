from sklearn.preprocessing import StandardScaler

X = [[1,2], [2,3], [3,1], [6,5], [7,7], [8,6]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print(X_scaled)