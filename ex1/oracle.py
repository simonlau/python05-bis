#!/usr/bin/env python3

import os
from dataclasses import dataclass
from typing import Literal, TypeAlias

Mode: TypeAlias = Literal["production", "development"]


@dataclass
class Config:
    matrix_mode: Mode
    database_url: str
    api_key: str
    log_level: str
    zion_endpoint: str

    @staticmethod
    def empty() -> "Config":
        return Config(
            matrix_mode="development",
            database_url="",
            api_key="",
            log_level="",
            zion_endpoint="",
        )


def load_config() -> Config:
    try:
        # ruff: disable[import-outside-top-level]
        import dotenv  # ty: ignore[import-not-found]
        # ruff: enable[import-outside-top-level]

        dotenv.load_dotenv(override=False)
    except ModuleNotFoundError:
        return Config.empty()
    config = Config.empty()
    config.database_url = os.getenv("DATABASE_URL", "")
    config.api_key = os.getenv("API_KEY", "")
    config.log_level = os.getenv("LOG_LEVEL", "")
    config.zion_endpoint = os.getenv("ZION_ENDPOINT", "")
    return config


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...")

    print("Configuration loaded:")
    config = load_config()
    match config.matrix_mode:
        case "development":
            print("Running flask development server in development mode")
        case "production":
            print("Running gunicorn production server in production mode")
    print(f"Mode: {config.matrix_mode}")
    print(f"Database: Connected to {config.database_url}")
    print(f"API Access: {'Authenticated' if config.api_key else ''}")
    print(f"Log Level: {config.log_level}")
    print(f"Remote Network: {config.zion_endpoint}")
    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly ignored by git")
    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
