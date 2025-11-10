"""
Page Object Model for Google Tasks
"""
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from config.config import Config
import logging

logger = logging.getLogger(__name__)


class TasksListPage(BasePage):
    """Google Tasks page object"""

    # Generic locators - we'll update these after testing
    ADD_TASK_BUTTON = (AppiumBy.XPATH, "//*[@content-desc='Create new task']")
    TASK_INPUT = (AppiumBy.CLASS_NAME, "android.widget.EditText")
    TASK_ITEM = (AppiumBy.CLASS_NAME, "android.widget.TextView")

    def add_new_task(self, task_name):
        """
        Add a new task

        Args:
            task_name: Name of the task to create
        """
        logger.info(f"Adding new task: {task_name}")
        try:
            # Click add button
            self.click(self.ADD_TASK_BUTTON)

            # Enter task name
            self.send_keys(self.TASK_INPUT, task_name)

            # Press Enter (Google Tasks auto-saves)
            self.driver.press_keycode(66)  # Enter key

            logger.info(f"Task added: {task_name}")
        except Exception as e:
            logger.error(f"Failed to add task: {str(e)}")
            raise

    def get_all_tasks(self):
        """Get list of all task names"""
        try:
            tasks = self.find_elements(self.TASK_ITEM)
            # Filter out non-task TextViews
            task_names = [task.text for task in tasks if task.text and len(task.text) > 0]
            logger.info(f"Found {len(task_names)} tasks")
            return task_names
        except Exception as e:
            logger.error(f"Failed to get tasks: {str(e)}")
            return []

    def verify_task_exists(self, task_name):
        """Verify if task exists in the list"""
        tasks = self.get_all_tasks()
        exists = task_name in tasks
        logger.info(f"Task '{task_name}' exists: {exists}")
        return exists