
# Kinetra

**An open-source, local-first AI video generation platform.**

Kinetra aims to build a powerful, transparent and community-driven ecosystem for AI-powered video creation.

## Founding Principles

- Hosting: Local-first
- Donations: Not accepted
- Governance: Foundation
- Source code: Open source
- Privacy: User-focused
- Architecture: Modular and extensible

## Vision

Build an independent AI video generation ecosystem that prioritizes local execution, user privacy and freedom of technology.

## Planned Features

- Text-to-video generation
- Image-to-video generation
- Video editing and rendering
- AI-powered scene generation
- Local AI model execution
- Modular AI backend integration
- Offline-friendly architecture
- Automated video processing

## Architecture

Kinetra is designed around independent components:

- Core engine: Job management and generation workflow
- AI inference: Local and optional online models
- Video rendering: Frame processing and video assembly
- Media processing: Image, audio and video utilities
- User interface: Future desktop and mobile interfaces
- Backend integrations: Modular model adapters

## AI Runtime

The initial AI runtime will integrate the Wan video generation model.

Local inference requires:
- Compatible GPU hardware
- Installed model checkpoints
- Required Python dependencies
- Sufficient system memory and storage

Creating the backend integration does not automatically install model weights.

## Development Status

Early development.

Features are being implemented and tested incrementally.

## Installation

Development installation:

```bash
git clone https://github.com/YousufKasbati/AI-Motion-Studio.git
cd AI-Motion-Studio
pip install -e ".[dev]"
```

Note: Update the repository URL if the Kinetra repository uses a different address.

## Testing

Run automated tests:

```bash
pytest -v
```

Check code quality:

```bash
ruff check .
```

## License

Apache License 2.0.

See LICENSE for details.

## Contributions

Contributions are welcome through GitHub issues and pull requests.

## Privacy

Kinetra is designed to prioritize user control, local execution and transparent processing.
