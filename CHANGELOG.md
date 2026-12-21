# Changelog

## [Unreleased]

### Added
- `providers.get_list()` takes an optional `unpublished` argument: `False` returns only published providers, `True` only unpublished ones. Both are still returned by default.

### Fixed
- The README, docstrings and basic example read provider and institution fields that the API doesn't return (`display_name`, `auth_type`, `provider`, `balances`). They now use the real ones.

## [1.0.0] - 2026-02-14

### Added
- Initial release of the Wealthica Python SDK
- Provider APIs: `get_list()`, `get_one()`
- Team APIs: `info()`
- Institution APIs: `get_list()`, `get_one()`, `sync()`, `remove()`
- Transaction APIs: `get_list()`, `get_one()`
- Position APIs: `get_list()`
- History APIs: `get_list()`
- JWT-based token authentication with automatic refresh
- Context manager support
- Typed exception classes for error handling
- Basic usage example
- Flask server example
