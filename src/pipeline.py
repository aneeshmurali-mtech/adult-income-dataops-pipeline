
import sys
import subprocess
from pathlib import Path

from prefect import flow, task
from prefect.logging import get_run_logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def execute_script(module_name: str):
    logger = get_run_logger()

    logger.info(f"Starting execution: {module_name}")

    try:
        result = subprocess.run(
            [sys.executable, "-m", module_name],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=True
        )

        # Forward the script's output to Prefect logs.
        for line in result.stdout.splitlines():
            logger.info(line)

        for line in result.stderr.splitlines():
            logger.warning(line)

        logger.info(f"Completed execution: {module_name}")

    except subprocess.CalledProcessError as error:
        logger.error(f"Execution failed: {module_name}")

        if error.stdout:
            logger.error(error.stdout)

        if error.stderr:
            logger.error(error.stderr)

        raise


@task(name="preprocess-adult-dataset")
def preprocess_data():
    execute_script("src.preprocess")
    return "Preprocessing completed"


@task(name="perform-exploratory-data-analysis")
def perform_eda():
    execute_script("src.eda")
    return "EDA completed"


@flow(name="adult-income-dataops-pipeline", log_prints=True)
def adult_income_dataops_pipeline():

    logger = get_run_logger()
    logger.info("Starting Adult Income DataOps pipeline")

    preprocessing_status = preprocess_data()
    eda_status = perform_eda()

    logger.info("All DataOps activities completed successfully")

    return {
        "preprocessing": preprocessing_status,
        "eda": eda_status
    }


if __name__ == "__main__":
    adult_income_dataops_pipeline.serve(
        name="adult-income-dataops-deployment",
        interval=120
    )