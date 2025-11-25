import os
from datetime import datetime


def take_screenshot(driver, name: str):
    """
    Takes screenshot and stores it under:
    <project_root>/reports/screenshots/<step_name>_<timestamp>.png
    """
    # project_root = parent of 'utilities' folder
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    screenshots_dir = os.path.join(project_root, "reports", "screenshots")

    os.makedirs(screenshots_dir, exist_ok=True)

    safe_name = name.replace(" ", "_").replace("/", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(screenshots_dir, f"{safe_name}_{timestamp}.png")

    driver.save_screenshot(file_path)
    print(f"[Screenshot] Saved to: {file_path}")


def after_step(context, step):
    if step.status == "failed":
        print(f"❌ Step failed: {step.name} – capturing screenshot")
        take_screenshot(context.driver, step.name)
