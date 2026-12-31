"""Generation settings shared by the Python service and the Android test client."""
FLASH25 = 'gemini-2.5-flash'
LITE25 = 'gemini-2.5-flash-lite'
LITE31 = 'gemini-3.1-flash-lite'
LITE35 = 'gemini-3.5-flash-lite'

# Dnipro 3.3.0's generateContent parameters for the 2.5 Flash family.
DNIPRO = dict(maxOutputTokens=100, responseMimeType='text/plain', temperature=0.1,
              topP=0.95, topK=64, thinkingConfig=dict(thinkingBudget=0))
# Gemini 3.x counts additional tokens toward the response budget.
FAST = dict(maxOutputTokens=1024, responseMimeType='text/plain',
            thinkingConfig=dict(thinkingLevel='MINIMAL'))
COMPATIBLE = dict(maxOutputTokens=1024, responseMimeType='text/plain')
PROFILES = {FLASH25: DNIPRO, LITE25: DNIPRO, LITE31: FAST, LITE35: FAST,
            'compatible': COMPATIBLE}

# Limit a single compatibility retry to explicit schema errors for known fields.
CONFIG_FIELDS = ['thinkingbudget', 'thinkinglevel', 'thinkingconfig', 'topk',
                 'topp', 'temperature', 'maxoutputtokens']
CONFIG_ERRORS = ['unsupported', 'not supported', 'does not support',
                 'not allowed', 'not permitted', 'cannot be set', 'only supports',
                 'invalid value', 'must be', 'not available for', 'unknown name', 'not enabled']
MANIFEST = dict(profiles=PROFILES, fields=CONFIG_FIELDS, errors=CONFIG_ERRORS)
