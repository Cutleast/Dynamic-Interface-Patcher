"""
Copyright (c) Cutleast
"""

from cutleast_core_lib.core.config.app_config import AppConfig as BaseAppConfig
from cutleast_core_lib.core.utilities.dynamic_default_model import default_factory


class AppConfig(BaseAppConfig):
    """
    App configuration with DIP's defaults.
    """

    @default_factory("accent_color")
    @classmethod
    def get_default_accent_color(cls) -> str:
        """
        Returns:
            str: Default accent color.
        """

        return "#0070e0"

    @default_factory("log_file_name")
    @classmethod
    def get_default_log_file_name(cls) -> str:
        """
        Returns:
            str: Default log file name.
        """

        return "DIP.log"
