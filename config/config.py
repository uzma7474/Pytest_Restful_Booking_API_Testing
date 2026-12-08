import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

load_dotenv()


class Config:
    """
    Centralized configuration manager.

    Reads environment-specific configuration
    from config/environments.yaml.

    Environment can be selected using:

        ENVIRONMENT=qa
    """

    _config_data = None


#===============================================================================================================================

    @classmethod
    def load_config(cls):
        """
        Loads configuration for the selected environment.
        """

        if cls._config_data is not None:
            return cls._config_data

        config_file = Path(__file__).parent / "environments.yaml"

        if not config_file.exists():
            raise FileNotFoundError(f"Configuration file not found: " f"{config_file}")

        with open(config_file, "r", encoding="utf-8") as file:

            environments = yaml.safe_load(file)

        if not environments:
            raise ValueError("environments.yaml is empty.")

        environment = os.getenv("ENVIRONMENT", "qa").lower()

        available_environments = environments.get("environments", {})

        if environment not in available_environments:
            raise ValueError(
                f"Invalid environment: '{environment}'. "
                f"Available environments: "
                f"{list(available_environments.keys())}"
            )

        cls._config_data = available_environments[environment]

        return cls._config_data


#===============================================================================================================================

    @classmethod
    def get_environment(cls) -> str:
        """
        Returns the current environment.
        """

        return os.getenv("ENVIRONMENT", "qa").lower()



#===============================================================================================================================

    @classmethod
    def get_base_url(cls) -> str:
        """
        Returns API base URL.
        """

        return cls.load_config()["base_url"]


#===============================================================================================================================

    @classmethod
    def get_username(cls) -> str:
        """
        Returns authentication username.

        Environment variable takes precedence
        over environments.yaml.
        """

        return os.getenv(
            "AUTH_USERNAME", cls.load_config().get("auth_username", "admin")
        )




#===============================================================================================================================

    @classmethod
    def get_password(cls) -> str:
        """
        Returns authentication password.

        Environment variable takes precedence
        over environments.yaml.
        """

        return os.getenv(
            "AUTH_PASSWORD", cls.load_config().get("auth_password", "password123")
        )



#===============================================================================================================================

    @classmethod
    def get_timeout(cls) -> int:
        """
        Returns API timeout in seconds.
        """

        return int(os.getenv("API_TIMEOUT", cls.load_config().get("timeout", 30)))


#===============================================================================================================================