import os
import yaml
from pathlib import Path


class Config:

    _config_data = None

#===============================================================================================================================
    @classmethod
    def load_config(cls):

        if cls._config_data is not None:
            return cls._config_data

        config_file = Path(__file__).parent / "environments.yaml"

        with open(config_file, "r", encoding="utf-8") as file:
            environments = yaml.safe_load(file)

        environment = os.getenv("ENVIRONMENT", "qa").lower()

        if environment not in environments["environments"]:
            raise ValueError(
                f"Invalid environment: {environment}. "
                f"Available environments: "
                f"{list(environments['environments'].keys())}"
            )

        cls._config_data = environments["environments"][environment]

        return cls._config_data
    
    
#===============================================================================================================================
    @classmethod
    def get_environment(cls):

        return os.getenv("ENVIRONMENT", "qa").lower()
    
#===============================================================================================================================    

    @classmethod
    def get_base_url(cls):

        return cls.load_config()["base_url"]
    
#===============================================================================================================================    

    @classmethod
    def get_username(cls):

        return os.getenv("AUTH_USERNAME", cls.load_config()["auth_username"])

#===============================================================================================================================

    @classmethod
    def get_password(cls):

        return os.getenv("AUTH_PASSWORD", cls.load_config()["auth_password"])

#===============================================================================================================================

    @classmethod
    def get_timeout(cls):

        return int(os.getenv("API_TIMEOUT", cls.load_config()["timeout"]))


#===============================================================================================================================