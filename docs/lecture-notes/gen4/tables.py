import sys, pickle
sys.path.insert(0,'../../../agents/bothends')
from check import verify
t={}
with open('/tmp/both.txt') as f:
    for a,b,w in verify(f): t[a,b]=w
pickle.dump(t,open('./tables.pkl','wb'))
print(len(t))
