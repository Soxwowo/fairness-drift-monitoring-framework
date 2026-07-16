from sklearn.metrics import accuracy_score,f1_score

def metrics(model,X,y):
    p=model.predict(X)
    g=X.group.values
    dp=abs(p[g==0].mean()-p[g==1].mean())
    return {"accuracy":accuracy_score(y,p),"f1":f1_score(y,p),"dp":dp}
