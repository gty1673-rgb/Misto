# Architecture — preserved stable release 4.2.0

The released app is not modified by these documentation materials.

| Layer | Evidence in the preserved archive |
|---|---|
| Android UI | Java, resources and native Android service helpers in smali |
| Local runtime | Chaquopy / CPython 3.11 integration |
| Configuration | JSON defaults and local storage; city, source and model preferences |
| Account and network | Telegram client, Bot API and Gemini API are independent external integrations |
| Processing | Local text selection followed by AI classification; subscriber preferences and notification delivery |
| Persistence | Local saved state including settings and subscriber data |
| Diagnostics | Independent connection status, lifecycle and model diagnostics |
| Build | Python packaging scripts, DEX/resources and precompiled runtime archive |

High-level data flow:

```mermaid
flowchart LR
 A[User-selected text sources] --> B[Local selection and preferences]
 B --> C[Text classification service]
 C --> D[Notification decision]
 D --> E[Telegram delivery]
 F[Android settings and consent] --> B
 F --> E
 G[Connection diagnostics] --- C
 G --- E
```

The phone hosts the application service; external APIs remain necessary. It is not an offline emergency warning infrastructure. No guarantee of complete or timely coverage is made. Setup credentials are supplied locally; the app must not be represented as independently verifying third-party reports.

The original packaging archive provides build.py, compile_ui.py, java/, smali/, res/, app/, assets/, base/, legacy/ and tests/. It is not the full original Android Studio project. Earlier core modules in base/runtime.zip are compiled; review and recover their corresponding source before declaring the entire distribution open source.

## Environment

Android 8.0+, arm64-v8a; package ua.ivan.monitor.city41, version code 40200; SDK target 35. Runtime model access depends on each provider account. An update does not restore a revoked Telegram authorization.
