from sklearn.linear_model import LogisticRegression

def train(X,y):
    m=LogisticRegression()
    m.fit(X,y)
    return m
