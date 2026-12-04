<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7c5cfc,100:f472b6&height=180&section=header&text=MuseAi-Glasses&fontSize=42&fontColor=ffffff&animation=fadeIn" alt="MuseAi-Glasses banner" />
# MuseAi-Glasses
![Muse AI Glasses hero banner](assets/hero.svg)
> Muse AI Glasses — a privacy-first, phone-mediated media pipeline to inspect captures quickly and keep only what matters.
![Muse AI](https://img.shields.io/badge/Muse%20AI-7c5cfc?style=for-the-badge)
![museai](https://img.shields.io/badge/museai-7c5cfc?style=flat-square)
![FedPromptly](https://img.shields.io/badge/FedPromptly-fedpromptly.com-ff7a59?style=flat-square)
</div>
---

# Muse AI Glasses

<img width="896" height="504" alt="Muse AI Glasses commercial GIF" src="https://github.com/user-attachments/assets/bf30c667-1f96-432d-ba40-5defbec7d5c0" />

> A privacy-first, phone-mediated media pipeline that helps you inspect captures quickly and keep only what matters.

![Python >=3.10](https://img.shields.io/badge/python-%3E%3D3.10-3776AB?logo=python&logoColor=white) ![Version 0.1.0](https://img.shields.io/badge/version-0.1.0-5B46D8)

Muse AI Glasses is a small, local-first reference implementation for the workflow around Ray-Ban Meta glasses:

```text
glasses → phone camera roll → sync tool → Muse-controlled Drive inbox → inspect → curate
```

The glasses do not run this code. The runnable core starts with a local inbox and gives you a safe preview of what the curator would do with each media file.

## Why this exists

Glasses make capture easy. Deciding what to keep is the part that becomes repetitive: duplicated photos, large videos, voice notes, private material, and ordinary moments all land together. A useful system needs to make everything available quickly without turning the long-term library into an unreviewed dump.

Muse AI Glasses is for someone who wants a phone-mediated path into a Muse-controlled media library, with selective retention as the default idea. The current implementation deliberately stays small and inspectable: it fingerprints supported files, classifies them as photo, video, or audio, adds low-risk deterministic tags, and previews a retain-or-quarantine decision.

This is intentionally not a claim that code runs on the glasses, that the glasses can upload directly to Drive without a phone, or that Meta cloud history is available through an API. Those boundaries are documented rather than hidden.

## See it work

**Live demo:** no public deployment is verified for this checkout. The repository does contain static `index.html` and `404.html` pages that can be published from the repository root on GitHub Pages or Cloudflare Pages, but there is no deployment workflow, Git remote, or verified public URL here.

The short demo below is generated from the real CLI output. It creates a temporary runtime, scans a real image file, and previews the safe quarantine decision without moving or deleting anything.

![Real CLI demo: initialize, scan, and preview curation](assets/demo/demo.gif)

### Fastest local demo

```bash
# install the package and test dependency
python3 -m venv .venv
. .venv/bin/activate
pip install -e '.[dev]'

# run the real dry-run demo
./scripts/demo.sh
```

The same demo is available as a readable script at [`scripts/demo.sh`](scripts/demo.sh). The main executable entry point is [`muse_glasses.cli`](src/muse_glasses/cli.py), also exposed as the `muse-glasses` console command after installation.

For a manual run with your own media:

```bash
muse-glasses init --root ./runtime
cp /path/to/capture.jpg ./runtime/inbox/
muse-glasses scan --root ./runtime/inbox
muse-glasses process --root ./runtime --dry-run
```

`process` previews actions by default. Use `muse-glasses process --root ./runtime --apply` only when you intend to copy retained items, move unmarked items to quarantine, and write the audit log.

## Screenshots

These are terminal captures from the working CLI, not mock product screens.

| Initialize | Inspect the inbox | Preview curation |
|---|---|---|
| ![Terminal showing runtime initialization](assets/demo/01-init.png) | ![Terminal showing a scanned photo with metadata and SHA-256 fingerprint](assets/demo/02-scan.png) | ![Terminal showing an unmarked capture routed to quarantine in dry-run mode](assets/demo/03-dry-run.png) |

## What is working today

The core package is a local filesystem pipeline with no cloud credentials required. It supports photo, video, and audio extensions; computes SHA-256 fingerprints; records file size and modification time; adds deterministic media-type tags; and applies a conservative curation policy.

Unmarked media is quarantined by the policy rather than silently treated as important. Items marked `important`, `keep`, or `memory` are eligible for retention. Sensitive tags such as `medical` or `financial` remain review-oriented. Dry-run mode performs no moves, copies, deletes, or audit writes.

The repository also includes a journal module, a voice-journal gate, device-state/sync-rule examples, a connector specification, privacy documentation, and static support pages. These are boundaries and scaffolding around the runnable core—not proof of a finished Drive, DAT, transcription, or mobile integration.

## Quick start

```bash
# install
python3 -m venv .venv
. .venv/bin/activate
pip install -e '.[dev]'

# run the demo
./scripts/demo.sh

# test
pytest
```

If you do not want to install the package yet, run from a checkout with `PYTHONPATH=src`:

```bash
PYTHONPATH=src python3 -m muse_glasses.cli --help
```

## Project map

| Path | Purpose |
|---|---|
| [`src/muse_glasses/`](src/muse_glasses/) | Runnable Python package: CLI, ingest, tagging, curation, storage, and journal helpers. |
| [`scripts/demo.sh`](scripts/demo.sh) | The quickest real workflow, using a temporary runtime and dry-run processing. |
| [`scripts/build_demo_assets.py`](scripts/build_demo_assets.py) | Recreates the README screenshots and GIF from actual CLI output. |
| [`tests/`](tests/) | Offline tests for ingest, curation, and sync rules. |
| [`docs/`](docs/) | Architecture, privacy, hardware limits, operations, hosting, support, and footer policy. |
| [`configs/policy.example.json`](configs/policy.example.json) | Example retention-policy shape; the current Python policy is intentionally conservative and code-defined. |
| [`dat-app/`](dat-app/) | Future phone/DAT boundary; not a published or complete companion app. |
| [`voice-journal/`](voice-journal/) | Future tap-gated voice-journal boundary. |
| [`connector/spec.md`](connector/spec.md) | Proposed controlled connector operations for a later library integration. |
| [`index.html`](index.html) | Static landing page suitable for a future GitHub Pages or Cloudflare Pages deployment. |

## What is not included yet

There is no verified Google Drive API adapter, phone companion app, Meta Wearables Device Access Toolkit app, automatic background watcher, cloud captioning/transcription provider, public deployment, or live demo URL in this repository. The current path is local-first and command-driven.

The project also does not promise code running on the glasses, direct glasses-to-Drive transfer without a phone, a custom wake word, GPS tracking, display features, always-on capture, access to Meta cloud history, facial recognition, or a public release of experimental DAT features. See [`docs/not-buildable.md`](docs/not-buildable.md).

## Privacy and safety

Treat every inbox file as potentially private. The repository intentionally keeps credentials, OAuth tokens, Drive IDs, and personal media out of source control. Start with a Muse-controlled account or private storage location, use the least privilege available, and inspect dry-run output before enabling filesystem changes.

The optional [`support/index.html`](support/index.html) page contains third-party support and donation controls behind an 18+ self-attestation. It is separate from the media pipeline and does not process payment information itself.

## License and project status

No license file is present in this checkout, so the project should not be treated as open-source licensed until a license is added. Current package version: `0.1.0`. This is an early scaffold intended for inspection, local experimentation, and careful extension.
