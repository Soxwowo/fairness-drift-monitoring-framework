def drift(old,new):
    return abs(old['dp']-new['dp'])

def alert(score,threshold=.1):
    return score>threshold
