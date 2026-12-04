"""
Copyright (c) Cutleast
"""

from typing import override

from cutleast_core_lib.core.utilities.logger import Logger
from cutleast_core_lib.ui.widgets.about_dialog import AboutDialog
from cutleast_core_lib.ui.widgets.extended_main_window import ExtendedMainWindow
from PySide6.QtGui import QCloseEvent, QShowEvent
from PySide6.QtWidgets import QApplication, QMessageBox

from core.config.config import Config
from core.config.patch_creator_config import PatchCreatorConfig
from core.patch_creator.patch_creator import PatchCreator
from core.patcher.patcher import Patcher
from core.utilities.licenses import LICENSES

from .main_widget import MainWidget
from .menubar import MenuBar
from .statusbar import StatusBar


class MainWindow(ExtendedMainWindow):
    """
    Main window of the patcher; the menu bar sits in the native title bar.
    """

    INITIAL_WIDTH: int = 1000
    """Width of the window when it is first shown."""

    INITIAL_CONTENT_HEIGHT: int = 600
    """Height of the window below the title bar when it is first shown."""

    __initial_size_applied: bool

    __menu_bar: MenuBar
    __main_widget: MainWidget

    def __init__(
        self,
        logger: Logger,
        config: Config,
        patch_creator_config: PatchCreatorConfig,
        patcher: Patcher,
        patch_creator: PatchCreator,
    ) -> None:
        """
        Args:
            logger (Logger): Application logger.
            config (Config): General configuration.
            patch_creator_config (PatchCreatorConfig): Patch creator configuration.
            patcher (Patcher): The patcher.
            patch_creator (PatchCreator): The patch creator.
        """

        super().__init__()

        self.__initial_size_applied = False

        self.__init_ui(logger, config, patch_creator_config, patcher, patch_creator)

        self.__menu_bar.exit_signal.connect(self.close)
        self.__menu_bar.about_signal.connect(self.__show_about)
        self.__menu_bar.about_qt_signal.connect(self.__show_about_qt)

    def __init_ui(
        self,
        logger: Logger,
        config: Config,
        patch_creator_config: PatchCreatorConfig,
        patcher: Patcher,
        patch_creator: PatchCreator,
    ) -> None:
        self.__init_menu_bar()
        self.__init_main_widget(
            logger, config, patch_creator_config, patcher, patch_creator
        )
        self.__init_status_bar()

    def __init_menu_bar(self) -> None:
        self.__menu_bar = MenuBar()
        self.setMenuBar(self.__menu_bar)

    def __init_main_widget(
        self,
        logger: Logger,
        config: Config,
        patch_creator_config: PatchCreatorConfig,
        patcher: Patcher,
        patch_creator: PatchCreator,
    ) -> None:
        self.__main_widget = MainWidget(
            logger, config, patch_creator_config, patcher, patch_creator
        )
        self.setCentralWidget(self.__main_widget)

    def __init_status_bar(self) -> None:
        self.__status_bar = StatusBar()
        self.setStatusBar(self.__status_bar)

    @override
    def showEvent(self, event: QShowEvent) -> None:
        """
        Applies the initial window size when the window is first shown. The native
        title bar creates the window with Qt's default size, which replaces any size
        set before; it also lies inside the window, so its height is added.

        Args:
            event (QShowEvent): The show event.
        """

        if not self.__initial_size_applied:
            self.__initial_size_applied = True
            self.resize(
                MainWindow.INITIAL_WIDTH,
                MainWindow.INITIAL_CONTENT_HEIGHT + self.titleBar().height(),
            )

        super().showEvent(event)

    @override
    def closeEvent(self, event: QCloseEvent) -> None:
        event.ignore()

        if self.__main_widget.close():
            QApplication.quit()

    def __show_about(self) -> None:
        AboutDialog(
            app_license="GNU General Public License v3.0",
            licenses=LICENSES,
            parent=self,
        ).exec()

    def __show_about_qt(self) -> None:
        QMessageBox.aboutQt(self, self.tr("About Qt"))
