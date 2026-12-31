# Misto · Місто

**Supplementary civil-safety notifications for Ukrainian cities** · [Українською](#українською)

Misto is an Android application that helps residents notice reports relevant to their city. This repository publishes three Python modules from Misto 4.2.0 under the [MIT license](LICENSE), with offline tests, default settings and a prompt template. The full Android application, Telegram service and APK build are outside this release.

> Always follow official civil-protection alerts. Reports can be wrong, delayed or missed. Silence does not mean it is safe.

## Why this matters

A related Telegram bot has repeatedly sent warnings to residents of Dnipro. The maintainer reports that these messages helped people take protective action and believes they may have saved lives. These outcomes have not been independently verified. Misto extends the approach to other Ukrainian cities.

A delayed message can make an old warning look current. The expiry module rejects timestamps in the future and messages aged 60 seconds or more. You can check this behavior without a phone, API keys or network access.

## Run locally

From the repository root with Python 3.12 and its standard library, run

```sh
python3 -B -m unittest discover -v
```

All ten offline tests passed in the publication copy. They cover city matching, prompt substitution, notification formatting and timestamp boundaries. Engine integrations use test doubles. These results do not establish real-world accuracy or delivery reliability.

| Source | Purpose |
| --- | --- |
| [city_profile.py](city_profile.py) | Match city names and configured terms, render prompts and format alerts |
| [expiry.py](expiry.py) | Check freshness at several stages of automatic delivery |
| [model_profiles.py](model_profiles.py) | Define model request settings used by the application |

See [component notes](COMPONENTS.md) for scope. The architecture, historical tests and release notes describe the wider application. Earlier publication checklists and license proposals are historical. The MIT license covers the published components and accompanying materials only.

## Contributing

Use synthetic examples in issues and pull requests. Include the Python version, reproduction steps and expected behavior. Keep private messages, credentials and personal identifiers out of reports. See [security guidance](SECURITY.md).

## Українською

Місто допомагає мешканцям українських міст помічати важливі повідомлення про небезпеку. За словами автора, окремий бот у Дніпрі неодноразово попереджав людей і допомагав їм вчасно реагувати. Незалежної оцінки цих випадків немає.

Тут опубліковано три модулі версії 4.2.0 за ліцензією MIT, шаблон запиту, початкові налаштування й десять автономних тестів. Команда вище запускає їх без ключів і мережі. Повна збірка Android до цього випуску не входить.

**Завжди дотримуйтеся офіційних оповіщень. Відсутність повідомлення не означає безпеку.**
