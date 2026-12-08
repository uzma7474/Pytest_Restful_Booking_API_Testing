from pathlib import Path
from typing import Any

import yaml


class ConfigReader:
    """
    Reads configuration from environments.yaml.
    """


#========================================================================================================================

    def __init__(self, config_file: str = "environments.yaml") -> None:

        self.config_path = Path(__file__).parent.parent / "config" / config_file

        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: " f"{self.config_path}"
            )

        self.config = self._load_config()


#======================================================================================================================== 
 
    def _load_config(self) -> dict[str, Any]:
        """
        Loads YAML configuration.
        """

        with open(self.config_path, "r", encoding="utf-8") as file:

            data = yaml.safe_load(file)

        if not data:
            raise ValueError(f"Configuration file is empty: " f"{self.config_path}")

        return data


#========================================================================================================================

    def get_environment(self, environment: str) -> dict[str, Any]:
        """
        Returns configuration for an environment.
        """

        environments = self.config.get("environments", {})

        if environment not in environments:
            raise ValueError(
                f"Environment '{environment}' "
                f"does not exist. "
                f"Available environments: "
                f"{list(environments.keys())}"
            )

        return environments[environment]




#========================================================================================================================

    def get(self, environment: str, key: str, default: Any = None) -> Any:
        """
        Gets one configuration value.
        """

        environment_config = self.get_environment(environment)

        return environment_config.get(key, default)



#========================================================================================================================