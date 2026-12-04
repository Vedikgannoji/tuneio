# Changelog

## 2.1.4

- Use an absolute URL for the Tuneio wordmark so it loads in the PyPI project description.

## 2.1.3

- Show separate review, progress and result screens for guided setup, policies and matched captures.
- Add confirmed cleanup of recognized project-local tuneio files.
- Label optimized workload runs correctly and show adaptive tuning as off when disabled.

## 2.1.0 - Stable package version

- Publish tuneio under the MIT license using a stable version identifier.
- Install with pip, pipx or uv using the package name `tuneio`.

## 2.1.0b3 - Registry publishing preparation

- Publish under the MIT license.
- Add a manual TestPyPI and PyPI workflow that verifies release distributions against their tag before uploading.

## 2.1.0b2 - One-window terminal workspace

- Select capture stages, environments, invalidating write methods and approvals by number or with arrow keys. Paths and other custom values use editable text fields.
- Run the demo and proxy from the workspace. Quitting stops the processes started there.
- Read and compare live or saved metrics in scrollable tables. Open detailed evidence in the workspace and export full JSON when needed.

## 2.1.0b1 - Terminal workflow candidate

- Add a purple, keyboard-driven workspace with a block-letter title, guided setup and policy approvals.
- Preview and save adaptive cache policy revisions with pause, disable and rollback.
- Monitor request metrics, cache state, findings and resources in a live terminal. Export a snapshot and retained tuning decisions as JSON.
- Capture matched read workloads with stable-response verification and compare latency, throughput and cache hits.
- Add installed-wheel journeys for disposable RAM and SQLite upstreams, installer lifecycle checks and release evidence guidance.

- Save passive proxy baselines or preview and approve a bounded GET workload. Baseline JSON separates workload timings from rolling metrics and advisory findings.

- Discover direct FastAPI route candidates and import local or explicitly requested loopback OpenAPI descriptions.
- Preview selected operations and save a reviewed observe configuration to a new project-root JSON file.

- Add a keyboard-operated terminal workspace for configuration, session insights, cache controls and exports.
- Keep help, version and menu startup independent of proxy/database imports; interactive entry adds no runtime dependency.
- Support offline menu descriptions with `tuneio menu --json` and explicit non-interactive operation with `--no-input`.
- Wait for bounded server-side completion before benchmark checkpoints; keep leaks and accounting mismatches as failures.
- Fix cache waiter counts when lock acquisition is deferred, including on Python 3.11.
- Use product features and version information in public documentation and session metadata.
- Advertise supported capabilities while remaining compatible with older local servers.

## 2.0.0b2 — API Monitoring & Adaptive Caching

- Reserve scenario report destinations before submitting requests, preventing mutations when an output already exists or cannot be opened.
- Keep an incomplete report with its run ID when execution cannot be confirmed; no automatic replay.
- Reject ambiguous, duplicate, non-finite, overly nested and invalid-schema release evidence. Bound soak duration checks without integer-to-float overflow.
- Checkpoint prerelease only; qualification, licensing, registry publication and independent pilots remain pending.

## 2.0.0b1 — unreleased

- Installable observation proxy, local dashboard and ordered API scenarios.
- Explicit fixed-TTL/adaptive public-read caching and dependent write invalidation.
- Bounded SQLite telemetry, JSON/CSV reports and isolated benchmarks.
- Packaged disposable demo and offline candidate-evidence review.
- Release preparation only: qualification, compatibility CI, licensing, publisher setup and independent pilots remain open.

The original FastAPI demo remains available separately. Historical evidence lives in docs/product.
