"""City-aware local screening and model settings for public installations."""
import hashlib
import re
from functools import lru_cache

def terms(value):
    return tuple(dict.fromkeys(x.strip().casefold() for x in re.split(r'[,;\n]', value) if x.strip()))

# Explicit forms avoid matching region adjectives or neighbouring city names by prefix.
CITY_NAMES = (
    ('дніпро','дніпра'),
    ('київ','києва','києві','києву','київом','киев','киева','киеве','киеву'),
    ('харків','харкова','харкові','харкову','харьков','харькова','харькове','харькову'),
    ('одеса','одеси','одесі','одесу','одесою','одесса','одессы','одессе','одессу'),
    ('запоріжжя','запоріжжі','запорожье','запорожья','запорожью'),
    ('львів','львова','львові','львову','львов','львове'),
    ('миколаїв','миколаєва','миколаєві','николаев','николаева','николаеве'),
    ('кривий ріг','кривого рогу','кривому розі','кривой рог','кривого рога','кривом роге'),
    ('біла церква','білої церкви','білій церкві','білу церкву','белая церковь','белой церкви','белую церковь'),
    ('херсон','херсона','херсоні','херсоне','херсону'),
    ('суми','сумах','сум','сумы'),
    ('чернігів','чернігова','чернігові','чернигов','чернигова','чернигове'),
)

def triggers(cfg):
    explicit = terms(cfg['triggers'])
    if explicit:
        return explicit
    city = cfg['city'].strip().casefold()
    return next((forms for forms in CITY_NAMES if city in forms), (city,))

@lru_cache(maxsize=64)
def pattern(words):
    return re.compile(r'(?<!\w)(?:' + '|'.join(re.escape(x) for x in sorted(words,key=len,reverse=True)) + r')(?!\w)')

def eligible(cfg, text):
    text = text.casefold()
    ignored = terms(cfg['excluded'])
    if ignored and pattern(ignored).search(text):
        return False
    needed = 1 + sum(bool(pattern((word,)).search(text)) for word in terms(cfg['modifiers']))
    return sum(1 for _ in pattern(triggers(cfg)).finditer(text)) >= needed

def configure(cfg):
    city = cfg['city'].strip()
    if not city or len(city)>100 or any(x in city for x in '{}\r\n'):
        raise ValueError('Введите название города (до 100 символов, одной строкой).')
    cfg['city'] = city
    for name in ('triggers','excluded','modifiers'):
        if len(cfg[name])>1200 or any(c in cfg[name] for c in '{}'):
            raise ValueError('Список слов слишком длинный или содержит фигурные скобки.')
    if '{city}' not in cfg['prompt']:
        raise ValueError('Сохраните {city} в шаблоне для подстановки города.')
    groups = [', '.join(words) or 'немає' for words in (triggers(cfg),terms(cfg['excluded']),terms(cfg['modifiers']))]
    rules = 'Цілі слова та фрази. Тригери: %s. Виключення: %s. Поріг 1; кожне різне слово з цього списку додає 1: %s.' % tuple(groups)
    cfg['prompt'] = cfg['prompt'].replace('{city}',city).replace('{filter}',rules)
    scope = hashlib.sha256(city.casefold().encode()).hexdigest()[:16]
    for channel in cfg['channels']:
        if not (cfg.get('legacy_generation') and city.casefold() == 'дніпро'):
            channel['generation'] += ':' + scope
        if not channel['enabled'] and not channel['name'].strip():
            channel['name'] = '(выключен)'
    return cfg

@lru_cache(maxsize=32)
def shelter_notice(city):
    place = re.escape(city)
    separator = r"[\s,.!:–—-]+"
    action = (r"(?:(?:негайно|терміново|срочно|немедленно)\s+)?"
              r"(?:(?:пройдіть|прямуйте|проследуйте|пройдите)\s+)?"
              r"(?:в укриття|до укриття|в укрытие)|"
              r"залишайтеся в укриттях|перебувайте в укриттях|оставайтесь в укрытии")
    return re.compile(r"[🚨⚠️!\s]*(?:" + place + separator + r")?(?:" + action +
                      r")[.!🚨⚠️\s]*", re.IGNORECASE)

def alert_body(city, source):
    heading = '🚨 Увага! Можлива загроза. Місто: ' + city + ' 8769012'
    if source and shelter_notice(city).fullmatch(source):
        return heading + '\n\n' + source
    return heading

def install(engine):
    import core
    validate = engine.validate_config
    def settings(raw):
        return validate(configure(raw))
    def local(text):
        return eligible(engine._runtime.cfg, text)
    enqueue = engine.Store.enqueue
    def enqueue_city(store, ref, bot, chat, body, kind='reply', row=None):
        if kind == 'alert':
            source = row['body'] if row is not None and 'body' in row.keys() else ''
            body = alert_body(engine._runtime.cfg['city'], source)
        return enqueue(store, ref, bot, chat, body, kind, row)
    def strict(text):
        if text == 'ДА 156755478': return True
        if text == 'НЕТ': return False
        raise ValueError('Gemini вернул ответ вне заданного формата.')
    engine.validate_config = settings
    core.eligible = engine.eligible = local
    engine.Store.enqueue = enqueue_city
    engine.parse_answer = strict
