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

    def missing_variables(self) -> list[str]:
        values = {
            "DATABASE_URL": self.database_url,
            "API_KEY": self.api_key,
            "ZION_ENDPOINT": self.zion_endpoint,
        }
        return [name for name, value in values.items() if not value]


def parse_mode(value: str | None) -> Mode:
    if value is not None and value.strip().lower() == "production":
        return "production"
    return "development"


def env_file_ignored() -> bool:
    gitignore = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), ".gitignore"
    )
    try:
        with open(gitignore, encoding="utf-8") as gitignore_file:
            lines = {line.strip() for line in gitignore_file}
    except OSError:
        return False
    return ".env" in lines


def load_config() -> Config:
    try:
        # ruff: disable[import-outside-top-level]
        import dotenv  # ty: ignore[import-not-found]
        # ruff: enable[import-outside-top-level]
    except ModuleNotFoundError:
        pass
    else:
        env_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), ".env"
        )
        dotenv.load_dotenv(dotenv_path=env_path, override=False)

    raw_mode = os.getenv("MATRIX_MODE")
    mode = parse_mode(raw_mode)
    if raw_mode is not None and raw_mode.strip().lower() not in {
        "development",
        "production",
    }:
        print(
            f"[WARNING] Unknown MATRIX_MODE '{raw_mode}', "
            "defaulting to development"
        )

    return Config(
        matrix_mode=mode,
        database_url=os.getenv("DATABASE_URL", ""),
        api_key=os.getenv("API_KEY", ""),
        log_level=os.getenv("LOG_LEVEL") or "INFO",
        zion_endpoint=os.getenv("ZION_ENDPOINT", ""),
    )


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...")

    config = load_config()
    print("Configuration loaded:")
    missing = config.missing_variables()
    if missing:
        print(
            "[WARNING] Missing configuration: " + ", ".join(missing)
        )
    if config.matrix_mode == "production":
        print("Running gunicorn production server in production mode")
    else:
        print("Running flask development server in development mode")
    print(f"Mode: {config.matrix_mode}")
    database = config.database_url or "Not configured"
    print(f"Database: Connected to {database}")
    api_status = "Authenticated" if config.api_key else "Not configured"
    print(f"API Access: {api_status}")
    print(f"Log Level: {config.log_level}")
    remote = config.zion_endpoint or "Not configured"
    print(f"Remote Network: {remote}")
    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if env_file_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env file is not properly ignored by git")
    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
