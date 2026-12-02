from common import *

def key(request):
    required={'tenant','model_revision','policy_revision','scope','messages'}
    if set(request)!=required:raise ValueError('Every cache-context field must be explicit')
    return fingerprint({**request,'scope':sorted(set(request['scope']))})
class Cache:
    def __init__(self):self.data={}
    def put(self,request,value,now,ttl):
        if ttl<=0:raise ValueError('Positive TTL required')
        self.data[key(request)]=(value,now+ttl)
    def get(self,request,now):
        result=self.data.get(key(request));return result[0] if result and now<result[1] else None
def run():
    base={'tenant':'alpha','model_revision':'v1','policy_revision':'p1','scope':['read-a'],'messages':[{'role':'user','content':'inspect cache'}]}
    cache=Cache();cache.put(base,'fictional cached response',10,5);rows=[]
    for field,value in [('tenant','beta'),('model_revision','v2'),('policy_revision','p2'),('scope',['read-b'])]:
        found=cache.get({**base,field:value},11);check(found is None,'Changed '+field+' misses cache');rows.append({'changed_field':field,'hit':found is not None})
    return {'context_cases':rows,'checks':[check(cache.get(base,14) is not None,'Within-TTL exact context hits'),check(cache.get(base,15) is None,'TTL expiry inclusive boundary misses')],
            'scope':'Context-scoped exact response cache with fake clock. Tenant/scope must be trusted caller metadata; cache keys do not authenticate users or grant authorization.'}
