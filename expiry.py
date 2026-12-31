"""Only current automatic notifications. Manual and bot messages are independent."""
import time
TTL=60

def fresh(row):
    try:
        return 0 <= time.time()-float(row['published']) < TTL
    except (ValueError,TypeError,KeyError,IndexError):
        return False

def install(engine):
    cls=engine.Store
    ingest=cls.ingest
    def incoming(s,account,slot,gen,peer,mid,body,published,history=False):
        if not fresh(dict(published=published)):
            body=""  # advance history without creating a job
        return ingest(s,account,slot,gen,peer,mid,body,published,history)
    cls.ingest=incoming
    init,claim,complete=cls.__init__,cls.claim_job,cls.complete_job
    take,split,fail=cls.claim_outbox,cls.chunks,cls.fail_delivery
    def initialize(s,*a,**kw):
        init(s,*a,**kw)
        now=time.time()
        with s.db:
            for table,where in [('jobs',''),('outbox',"kind='alert' AND ")]:
                s.db.execute("UPDATE "+table+" SET state='cancelled',finished=? WHERE "+where+
                         "state IN ('pending','working','failed','parked') AND (published IS NULL OR published<=? OR published>? OR tries>0 OR state IN ('failed','parked'))",(now,now-TTL,now))
    def job(s):
        while True:
            r=claim(s)
            if not r or (fresh(r) and not r['tries']):return r
            s.cancel_job(r)
    def finish(s,row,*a,**kw):
        if not fresh(row):return s.cancel_job(row)
        return complete(s,row,*a,**kw)
    def cancel(s,r,*a,**kw):
        return s.cancel_job(r)
    def stop(s,row,*a,**kw):
        if row['kind']=='alert':
            return fail(s,row,'Автооповещение снято без повтора',cancelled=True)
        return fail(s,row,*a,**kw)
    def next_row(s,*a,**kw):
        while True:
            r=take(s,*a,**kw)
            if not r or r['kind']!='alert' or (fresh(r) and not r['tries']):return r
            stop(s,r)
    def parts(s,row):
        if row['kind']=='alert' and not fresh(row):
            stop(s,row)
            raise ValueError('Время автооповещения истекло')
        return split(s,row)
    cls.__init__,cls.claim_job,cls.complete_job=initialize,job,finish
    cls.retry_job,cls.claim_outbox,cls.chunks,cls.fail_delivery=cancel,next_row,parts,stop
