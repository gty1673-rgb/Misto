import copy
import itertools
import json
import re
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import city_profile as profile

def settings():
    cfg = json.loads((ROOT/'settings.json').read_text())
    cfg['city']='Дніпро'
    cfg['prompt'] = (ROOT/'prompt.txt').read_text()
    return cfg

class CityTest(unittest.TestCase):
    def test_original_thresholds(self):
        cfg = settings()
        for size in range(4):
            for mods in itertools.combinations(['ну','моніторинг','монітор'],size):
                for count in range(5):
                    body = ' '.join([*mods] + ['Дніпра']*count)
                    self.assertEqual(profile.eligible(cfg,body),count>=1+size)
        self.assertFalse(profile.eligible(cfg,'БПЛА на Дніпро'))
        self.assertFalse(profile.eligible(cfg,'Дніпровський'))
        self.assertTrue(profile.eligible(cfg,'ДНІПРО!'))
    def test_new_city(self):
        cfg = settings()
        cfg.update(city='Київ',triggers='Київ, Киева\nКиєві',excluded='навчання',modifiers='')
        self.assertTrue(profile.eligible(cfg,'У Києві чутно вибухи'))
        self.assertFalse(profile.eligible(cfg,'навчання у Києві'))
        self.assertFalse(profile.eligible(cfg,'Дніпро'))
        rendered = profile.configure(copy.deepcopy(cfg))
        self.assertNotIn('Дніпро',rendered['prompt'])
        self.assertEqual(rendered['prompt'].count('{text}'),1)
        self.assertNotIn('{city}',rendered['prompt'])
        self.assertIn('Київ',rendered['prompt'])
        self.assertNotEqual(rendered['channels'][0]['generation'],profile.configure(settings())['channels'][0]['generation'])
        cfg.update(city='Біла Церква',triggers='')
        self.assertTrue(profile.eligible(cfg,'Біла Церква!'))
    def test_integration_hooks(self):
        class Store:
            def enqueue(self,ref,bot,chat,body,kind,row):return body
        sys.modules['core'] = SimpleNamespace()
        engine=SimpleNamespace(Store=Store,validate_config=lambda x:x,_runtime=SimpleNamespace(cfg=settings()))
        profile.install(engine)
        self.assertTrue(sys.modules['core'].eligible('курс на Дніпро'))
        self.assertFalse(engine.parse_answer('НЕТ'))
        self.assertTrue(engine.parse_answer('ДА 156755478'))
        for text in ('ДА','ДА 8769012','НЕТ\n',''):
            with self.assertRaises(ValueError):engine.parse_answer(text)
        alert=Store().enqueue('ref',123,1,'исходный пост','alert',{})
        self.assertIn('Дніпро',alert)
        self.assertIn('8769012',alert)
        self.assertNotIn('исходный пост',alert)
        self.assertEqual(Store().enqueue('ref',123,1,'test','reply',None),'test')
