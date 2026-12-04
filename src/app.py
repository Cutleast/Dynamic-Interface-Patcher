"""
Copyright (c) Cutleast
"""

from argparse import Namespace
from typing import Optional, override

from cutleast_core_lib.base_app import BaseApp
from cutleast_core_lib.core.config.app_config import AppConfig as BaseAppConfig
from cutleast_core_lib.core.config.manager import ConfigManager
from cutleast_core_lib.core.utilities.exe_info import get_current_path
from cutleast_core_lib.core.utilities.singleton import Singleton
from cutleast_core_lib.ui.theme.manager import ThemeManager
from PySide6.QtGui import QIcon

import resources_rc as resources_rc
from core.config.app_config import AppConfig
from core.config.config import Config
from core.config.patch_creator_config import PatchCreatorConfig
from core.patch_creator.patch_creator import PatchCreator
from core.patcher.patcher import Patcher
from core.utilities import filesystem as filesystem
from ui.main_window import MainWindow


class App(BaseApp, Singleton):
    """
    Main application class.
    """

    APP_NAME: str = "Dynamic Interface Patcher"
    APP_VERSION: str = "development"

    config: Config
    """General configuration, extended by the commandline arguments."""

    patch_creator_config: PatchCreatorConfig
    """Configuration of the patch creator, read from the resources."""

    patcher: Patcher
    """The patcher."""

    patch_creator: PatchCreator
    """The patch creator."""

    @override
    def __init__(self, args: Namespace) -> None:
        Singleton.__init__(self)
        super().__init__(args)

    @override
    def _init(self) -> None:
        self.setApplicationName(App.APP_NAME)
        self.setApplicationVersion(App.APP_VERSION)
        self.setWindowIcon(QIcon(":/icons/icon.ico"))

        # DIP writes its log next to the executable instead of into the data folder.
        self.log_path = get_current_path()

        # TODO: Cutleast/cutleast-core-lib#14 - Remove once the WidgetStateManager
        # creates the data folder itself; without it, saving the UI states on exit
        # fails because nothing else creates the data folder.
        self.data_path.mkdir(parents=True, exist_ok=True)

        super()._init()

    @override
    def _init_app_config_manager(self) -> ConfigManager[BaseAppConfig]:
        return ConfigManager(AppConfig, self.config_path)

    @override
    def _init_main_window(self) -> MainWindow:
        ThemeManager(
            app=self,
            initial_primary_color=self.app_config.accent_color,
            initial_ui_mode=self.app_config.ui_mode,
            qss_files=ThemeManager.CORE_RES_QSS_FILES + [":/style.qss"],
        )

        config_manager: ConfigManager[Config] = ConfigManager(Config, self.config_path)
        self.config = config_manager.config
        self.config.apply_from_namespace(self.args)
        config_manager.print_settings_to_log()

        self.patch_creator_config = ConfigManager(
            PatchCreatorConfig, self.res_path / "config"
        ).config

        self.patcher = Patcher(self.config)
        self.patch_creator = PatchCreator(self.config, self.patch_creator_config)

        return MainWindow(
            logger=self.logger,
            config=self.config,
            patch_creator_config=self.patch_creator_config,
            patcher=self.patcher,
            patch_creator=self.patch_creator,
        )

    @override
    def exec(self) -> int:  # pyright: ignore[reportIncompatibleMethodOverride]
        silent: bool = self.config.auto_patch and self.config.silent

        return super().exec(show_main_window=not silent)

    @override
    def clean(self) -> None:
        super().clean()

        self.patcher.clean()
        self.patch_creator.clean()

    @override
    @classmethod
    def get_repo_owner(cls) -> Optional[str]:
        return

    @override
    @classmethod
    def get_repo_name(cls) -> Optional[str]:
        return

    @override
    @classmethod
    def get_repo_branch(cls) -> Optional[str]:
        return
