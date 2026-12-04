# tuneio

![Tuneio pixel wordmark](https://raw.githubusercontent.com/Vedikgannoji/tuneio/main/docs/tuneio-logo.svg)

Measure HTTP API performance from your terminal, then speed up eligible reads with adaptive caching. tuneio runs as a local proxy between your client and API so you can see request counts, latency, errors, and cache hits by endpoint.

## Install

Use Python 3.11, 3.12, or 3.13. Choose one installer.

| Installer | Command |
| --- | --- |
| pip in a virtual environment | `python -m pip install tuneio` |
| pipx | `pipx install tuneio` |
| uv | `uv tool install tuneio` |

Run `tuneio` from your API project's directory. Use the arrow keys or numbered shortcuts to select actions, **b** to go back, and **h** for help. For line prompts, run `tuneio menu --plain`.

## Quick start

1. **Start your API** as you normally would. If you want to start with sample data, follow the [bundled demo walkthrough](docs/TERMINAL_GUIDE.md#run-the-demo-in-one-tuneio-window).
2. **Set up the proxy.** In **Setup and configuration**, choose **Discover and set up this project** to scan a FastAPI project or import OpenAPI JSON. Select the operations you want to track, enter your API's base URL, and approve the observe configuration. Then choose **Start or restart workspace proxy**.
3. **Send traffic through tuneio.** Use the proxy URL shown in the workspace, usually `http://127.0.0.1:8080`, as your client's base URL. For example, if you started the demo, open `http://127.0.0.1:8080/api/products`.
4. **See what happened.** Open **Session and insights**, then **Endpoint metrics** or **Open live monitor**. Observe mode records requests with cache serving off.

## Measure the effect of caching

1. In **Session and insights**, use **Capture matched GET workload** and choose **Baseline**. This records a repeatable set of reads.
2. In **Cache and policies**, approve adaptive caching for an eligible public GET. Review which writes should invalidate the stored response. Save the policy, then restart the workspace proxy to load it.
3. Repeat the capture with **Optimized**. Use the same path, request counts, app version, and test data so the runs are comparable.
4. In **Reports and history**, choose **Compare baseline and optimized captures** to see how latency and cache hits changed.

The API's response headers must allow caching. tuneio bypasses requests with credentials and tracks eligible reads before deciding whether caching is worthwhile. You can explain a route's policy, pause serving while learning continues, disable caching and learning, or roll back a saved policy.

## Clear project data

In **Setup and configuration**, choose **Clear tuneio project data** with **x**. Review the list before confirming permanent removal of recognized local configs, policy revisions, reports, and telemetry. To empty just the response cache, use **Cache and policies → Clear stored responses**.

## Scope and help

tuneio is designed for a local, single-worker HTTP/1.x proxy. Telemetry is stored locally in bounded SQLite storage. See the [terminal guide](docs/TERMINAL_GUIDE.md) for the full demo, command reference, and troubleshooting.

[Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
