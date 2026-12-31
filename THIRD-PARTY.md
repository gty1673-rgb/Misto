# Source and third-party distribution status

The existing build incorporates Chaquopy, CPython runtime components, Telethon, cryptographic and HTTP-related Python dependencies and Android build/runtime components. The external Telegram and Gemini services are dependencies, not components owned by this project.

The supplied archive packages compiled components and some third-party license notices; the full provenance and license inventory are not established. No blanket relicensing of bundled dependencies is proposed.

The private recovery review reconstructed the six earlier first-party Python modules in textual CPython 3.11 assembly, and produced an unsigned APK. Conventional high-level source remains incomplete. The Android manifest, resources, DEX and bundled libraries still require build and provenance review.

Before public source distribution:
1. Identify all first-party and third-party components and their exact versions.
2. Recover corresponding source for first-party compiled modules and verify rights.
3. Confirm the licenses and distribution obligations of every bundled component; retain all required notices.
4. Separate independently maintained source and third-party artifacts where appropriate, without altering the working APK.
5. Confirm author/rights holder and choose an appropriate license for the code demonstrably owned or licensed by the maintainer.

A proposed MIT license for eligible original code is supplied for review; it is not an adopted license. An APK download or a build archive is not, by itself, evidence that the whole project is open source.
