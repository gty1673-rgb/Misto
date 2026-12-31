# Misto 4.2.0 · Offline components

Run from this directory with Python 3.12 and the standard library.

    python3 -B -m unittest discover -s . -v

The city profile selects local candidates, renders a city-specific prompt and formats notifications. The expiry module checks publication timestamps against a 60-second window. The model profiles record generation settings used by the application. Model availability depends on the provider.

The three application modules and two assets are unchanged copies from the 4.2.0 recovery archive. The two original test files use paths adjusted for this flat directory. Six additional clock-controlled tests in test_expiry.py exercise the freshness predicate. Integration tests use substitutes for the engine. These checks do not measure live delivery, AI accuracy or Android service uptime.

This directory contains a subset of the Android product. It excludes the account, messaging and Android runtimes. It cannot build the APK. Always follow official alerts.

## Українською

Ці модулі відповідають за локальний відбір повідомлень, підготовку запиту для вибраного міста, налаштування моделі й перевірку часу публікації. Команда вище запускає тести без мережі, облікових записів і ключів. За цими файлами неможливо зібрати повний Android-застосунок. Відсутність повідомлення не означає безпеку. Дотримуйтеся офіційних сповіщень.
