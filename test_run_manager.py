from utils.run_manager import (
    RunManager
)

manager = (
    RunManager()
)

run_dir = (
    manager.create_run_folder()
)

print(
    run_dir
)