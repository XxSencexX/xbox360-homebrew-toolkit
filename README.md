# Xbox 360 Homebrew Toolkit

An MIT-licensed, safety-first toolkit for Xbox 360 owners and homebrew developers.

## What it does

- Runs local network diagnostics (DNS, gateway, and HTTPS reachability).
- Builds a manifest for a directory of user-owned homebrew or backup files using SHA-256.
- Lists and validates files against a previously created manifest.
- Keeps all operations local and transparent; it does not contact Xbox Live or any game-download service.

## What it does not do

This project does not contain commercial games, copyrighted game assets, title updates, license keys, or DRM circumvention. Use it only with homebrew and backups you are legally entitled to use, and follow the laws and terms that apply where you live.

## Requirements

Python 3.10+

## Usage

```powershell
python -m xbox360_toolkit network-check
python -m xbox360_toolkit manifest create .\my-homebrew --output manifest.json
python -m xbox360_toolkit manifest verify .\my-homebrew manifest.json
```

Run `python -m xbox360_toolkit --help` for all commands.

## Development

```powershell
python -m pip install -e ".[dev]"
python -m pytest
```

## License

MIT. See [LICENSE](LICENSE).

