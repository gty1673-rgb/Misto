import sqlite3
from types import SimpleNamespace
import sys
import unittest
from test_city import profile, settings

class AlertTest(unittest.TestCase):
    def test_quoted_source(self):
        class Store:
            def enqueue(self,ref,bot,chat,body,kind,row): return body
        sys.modules['core'] = SimpleNamespace()
        config = settings()
        self.assertEqual(config['primary_model'],'gemini-3.5-flash-lite')
        config['city']='Київ'
        engine=SimpleNamespace(Store=Store,validate_config=lambda x:x,_runtime=SimpleNamespace(cfg=config))
        profile.install(engine)
        db=sqlite3.connect(':memory:')
        self.addCleanup(db.close)
        db.row_factory=sqlite3.Row
        original='Київ, негайно в укриття!'
        row=db.execute('select ? as body',(original,)).fetchone()
        header='🚨 Увага! Можлива загроза. Місто: Київ 8769012'
        self.assertEqual(Store().enqueue('r',1,1,'old','alert',row),header+'\n\n'+original)
        for source in ('','Цитата: «'+original+'»',original+'\nДруга частина повідомлення','Львів, негайно в укриття!'):
            self.assertEqual(profile.alert_body('Київ',source),header)
