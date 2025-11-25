import json
import os

from utilities.driver_setup import get_driver
from utilities.common_utils import take_screenshot


def before_all(context):
    print("🎯 Starting browser once for all features")

    # Get project root (parent folder of 'features')
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Load config.json once
    config_path = os.path.join(project_root, "config", "config.json")
    with open(config_path) as f:
        context.config_data = json.load(f)

    # Init driver
    context.driver = get_driver()
