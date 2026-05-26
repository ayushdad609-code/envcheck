# envcheck

[![CI](https://github.com/ayushdad609-code/envcheck/actions/workflows/ci.yml/badge.svg)](https://github.com/ayushdad609-code/envcheck/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version](https://img.shields.io/github/v/release/ayushdad609-code/envcheck)](https://github.com/ayushdad609-code/envcheck/releases)

> Validates .env files against a typed schema so missing or misconfigured variables fail loudly before your app boots.

<!-- DEMO GIF OR SCREENSHOT — MANDATORY. See section 1.5 for how to generate -->
![demo](docs/demo.gif)

## Why I built this
I was constantly debugging production crashes caused by a missing `STRIPE_API_KEY` or a malformed `DATABASE_URL` in the `.env` file. Existing tools were either too heavy, tightly coupled to a framework, or didn't validate the types (just the presence) of the variables. `envcheck` fixes this by making environment validation a single step in your build or boot process.

## Install

```bash
# npm (global)
npm install -g envcheck-cli

# npx (run without installing)
npx envcheck-cli

# curl (Linux/macOS)
curl -fsSL https://raw.githubusercontent.com/ayushdad609-code/envcheck/main/install.sh | sh
```

> Windows: see [docs/windows.md](docs/windows.md)

## Quick start

Create a `schema.json` (or let the tool generate one from your `.env.example`):

```bash
envcheck init
```

Validate your `.env` against the schema:

```bash
envcheck validate
# Output:
# ❌ Error: DATABASE_URL must be a valid URI.
# ❌ Error: PORT must be a number.
```

## Usage

### Common commands

| Command | What it does |
|---------|-------------|
| `envcheck validate` | Validates `.env` against `schema.json` |
| `envcheck init` | Generates a base schema from your `.env.example` |

### Pre-commit hook or CI pipeline
```bash
# Fails the build if .env doesn't match the required schema
envcheck validate --ci
```

## Why not Zod/Joi directly?

| | envcheck | Zod/Joi (Custom Script) | dotenv-safe |
|---|---|---|---|
| Language-agnostic | ✅ | ❌ | ❌ |
| Zero config CLI | ✅ | ❌ | ❌ |
| Single binary/command | ✅ | ❌ | ✅ |
| Type validation | ✅ | ✅ | ❌ |

## Limitations
- Does not automatically inject variables into your app (it only validates).
- Windows support is experimental.

## Contributing
PRs welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for setup.
Good first issues labeled [`good-first-issue`](https://github.com/ayushdad609-code/envcheck/issues?q=is%3Aissue+is%3Aopen+label%3A%22good-first-issue%22).

## License
MIT © Ayush Das

---
*If this saved you time, a ⭐ helps others find it.*