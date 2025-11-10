"""
Page Object: Google Tasks - Task List Page
Converted to structured Page Object pattern with type hints and DriverEX utilities
"""

from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.webdriver import WebDriver
from config.config import Config
from utils.web_driver_extension import DriverEX


class TasksListPage:
    """Page Object for the main task list screen in Google Tasks."""

    def __init__(self, driver: WebDriver) -> None:
        self.__driver = driver

        # Locators (private attributes for encapsulation)
        self.__add_task_button = (AppiumBy.ID, f"{Config.APP_PACKAGE}:id/add_task_title")
        self.__task_input = (AppiumBy.ID, f"{Config.APP_PACKAGE}:id/add_task_title")
        self.__save_button = (AppiumBy.ID, f"{Config.APP_PACKAGE}:id/add_task_done")
        self.__task_item = (AppiumBy.ID, f"{Config.APP_PACKAGE}:id/task_name")

    # -----------------------------
    # ACTION METHODS
    # -----------------------------
    def click_add_task_button(self) -> None:
        """Tap the 'Add Task' button."""
        DriverEX.force_click(self.__driver, by=self.__add_task_button)

    def input_task_name(self, task_name: str) -> None:
        """Type a new task name."""
        DriverEX.send_keys_auto(self.__driver, self.__task_input, task_name)

    def save_task(self) -> None:
        """Tap the Save (✓) button."""
        DriverEX.force_click(self.__driver, by=self.__save_button)

    # -----------------------------
    # COMBINED ACTIONS
    # -----------------------------
    def add_new_task(self, task_name: str) -> None:
        """Full flow: add a new task."""
        self.click_add_task_button()
        self.input_task_name(task_name)
        self.save_task()

    # -----------------------------
    # VERIFICATION METHODS
    # -----------------------------
    def get_all_tasks(self) -> list[str]:
        """Return all task names visible in the list."""
        elements = DriverEX.search_elements(self.__driver, self.__task_item)
        return [e.text.strip() for e in elements if e.text]

    def verify_task_exists(self, task_name: str) -> bool:
        """Check whether a task with the given name exists."""
        tasks = self.get_all_tasks()
        return task_name in tasks
