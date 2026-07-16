from src.data_generator import generate
from src.preprocessing import split
from src.baseline import train
from src.evaluation import metrics
from src.monitor import drift,alert

a=generate()
b=generate(shift=True)

Xa,ya=split(a)
Xb,yb=split(b)

m=train(Xa,ya)

old=metrics(m,Xa,ya)
new=metrics(m,Xb,yb)

score=drift(old,new)

print(old)
print(new)
print({'drift_score':score,'alert':alert(score)})
