# Verification evidence

Source: preserved 4.2.0 project archive, tests/results.txt and README.md. The archived results were independently rerun on 31 December 2026 under CPython 3.11.18. The original signed APK and separate reconstructed unsigned build each passed 42 checks and the seven-virtual-day simulation.

| Recorded test suite | Passed |
|---|---:|
| Subscriber and preference handling | 12 |
| Connectivity and lifecycle | 16 |
| Gemini routing and response handling | 10 |
| City and update unit tests | 4 |
| Total | 42 |

Separate accelerated simulation: virtual duration seven days; 40,322 checks; 30,236 polls; 3 reconnects; 2 poll restarts. The recorded result says no orphan tasks or duplicate clients.

Tests used simulated third-party responses and accelerated time. They do not establish production availability, precision, recall, subscriber adoption, latency percentiles, or successful behavior on all devices. The archive expressly says the build was not tested on a physical device, a Telegram account or a user Google key. Subsequent reruns used synthetic data, not real accounts or physical devices. Comparison of the recovery build and original established matching reviewed code properties for 157 objects across six reconstructed modules, not complete functional equivalence.

Maintain future evidence using synthetic non-emergency cases, versioned build identifiers and clear separation among simulation, physical-device tests and field observations. Do not include live messages, personal identifiers, account data or secrets in public test records.
