# Misto (Місто)

**Supplementary civil-safety notifications for Ukrainian cities.**

Misto is a working Android application that helps civilians notice relevant public-safety information for a city they configure. The preserved stable release is **4.2.0**. Its goal is to make information more accessible while respecting user privacy and the limitations of automated classification.

> **Safety:** Misto supplements official civil-protection alerts. It never replaces them. A missing notification is not an all-clear. AI, source reports, connectivity and delivery can fail. Always follow official guidance.

## Humanitarian impact

Misto grew out of a practical need for civilian safety in Ukraine. A related city-specific Telegram bot developed by the maintainer has repeatedly delivered warnings to people in Dnipro. The maintainer reports that these notifications have helped residents take protective action and believes they may have saved lives. These reports have not been independently verified, and no number of lives saved or users reached is claimed.

The purpose of Misto is to make this supplementary safety tool accessible to residents of other Ukrainian cities. When timely and accurate information helps someone respond to danger, it can make a meaningful difference. Stable maintenance, privacy, reliable testing and clear communication of limitations are therefore especially important. The project seeks long-term support for an existing working product; official civil-protection alerts remain essential.

## Documentation

[Architecture](ARCHITECTURE.md) · [Test evidence](TESTING.md) · [Release notes](RELEASE-4.2.0.md) · [Version history](CHANGELOG.md) · [Maintainer statement](MAINTAINERS.md)

[Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Source and licensing](THIRD-PARTY.md) · [Publication checklist](PUBLICATION-CHECKLIST.md)

![Archived Misto 4.1.0 interface preview with demonstration values](interface-preview-4.1.0.png)

*Historical 4.1.0 interface preview. It is not a screenshot of 4.2.0 and does not establish adoption.*

## Product overview

- Configurable city and user-selected information sources.
- Android background service, local preferences and connection diagnostics.
- Gemini-assisted text classification and Telegram notification delivery.
- Subscriber administration and notification preferences.
- Supported preserved build: Android 8.0+, arm64-v8a.

## Verification evidence

| Verification | Result |
| --- | --- |
| Automated regression tests, original stable APK | 42/42 passed |
| Automated regression tests, separate unsigned recovery build | 42/42 passed |
| Simulated connectivity, 7 virtual days | Both runs passed |
| Comparison of reconstructed Python code objects | 157 matched reviewed properties |

The reruns were performed on 31 December 2026 using synthetic data. Simulated tests establish neither real-world alert accuracy nor uptime or field adoption. No physical-device or live-account validation was performed in that review.

## Source and licensing status

This repository is currently private and being prepared for maintainer review. The original signed release has been preserved without modification. The recovered packaging project includes editable Python modules and textual CPython 3.11 assembly for six earlier first-party modules. An unsigned APK was rebuilt successfully. Conventional high-level source for those six modules is still missing, and Android rebuilding still depends on prepared components. A complete corresponding-source build and third-party license inventory remain to be verified before public release. The entire APK is not currently represented as open source. No license has yet been adopted.

## Maintenance and community roadmap

1. Complete readable corresponding source and document dependency provenance and reproducible builds.
2. Review licensing, privacy and security; establish a contribution and responsible-disclosure process.
3. Maintain offline regression tests and perform controlled physical-device tests.
4. Track Android and service compatibility, triage issues, and publish verified release notes.

Codex could support ongoing code review, test maintenance, security checks, documentation and community issue triage. Misto is an existing product with a maintenance roadmap; it is not a proposal for a first prototype.

Do not include credentials, session files, personal identifiers, private messages or sensitive live information in public reports. Use authorized accounts and synthetic examples when testing.

---

## Українською

**Місто** — готовий Android-застосунок для додаткових сповіщень цивільної безпеки в обраному місті України. Збережена стабільна версія — **4.2.0**. Він підтримує персональні налаштування, фонову роботу, аналіз тексту та доставку сповіщень через Telegram.

**Гуманітарна мета.** Створений автором окремий бот для Дніпра неодноразово надсилав мешканцям попередження. За повідомленням автора, ці сповіщення допомагали людям вчасно реагувати на небезпеку та могли врятувати життя. Незалежної перевірки цих випадків і підтвердженої кількості врятованих людей немає. «Місто» поширює цей підхід на інші міста України.

**Важливо:** застосунок доповнює офіційні сповіщення цивільного захисту та не замінює їх. Відсутність повідомлення не означає безпеку. Завжди дотримуйтеся офіційних рекомендацій.

Оригінальна й окрема відновлена збірки пройшли по 42 автоматизовані перевірки та симуляцію семи днів віртуального часу. Це не польові вимірювання точності або безперебійності.

Репозиторій поки приватний. Повноту вихідного коду, відтворюваність Android-збірки та права поширення компонентів ще потрібно підтвердити. Мета подальшої роботи — прозоре, відповідальне супроводження, документація, перевірка безпеки й підтримка спільноти.
