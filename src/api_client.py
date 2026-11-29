
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("PREFECT_API_KEY")
ACCOUNT_ID = os.getenv("PREFECT_ACCOUNT_ID")
WORKSPACE_ID = os.getenv("PREFECT_WORKSPACE_ID")

if not all([API_KEY, ACCOUNT_ID, WORKSPACE_ID]):
    raise ValueError(
        "Missing Prefect credentials. Check the PREFECT_API_KEY, "
        "PREFECT_ACCOUNT_ID and PREFECT_WORKSPACE_ID values in .env"
    )

BASE_URL = (
    f"https://api.prefect.cloud/api/accounts/{ACCOUNT_ID}"
    f"/workspaces/{WORKSPACE_ID}"
)

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}


def call_api(method, endpoint, payload=None):
    """Execute a Prefect Cloud API request and return its JSON response."""

    url = f"{BASE_URL}{endpoint}"

    response = requests.request(
        method=method,
        url=url,
        headers=HEADERS,
        json=payload,
        timeout=30
    )

    print("\n" + "=" * 65)
    print(f"API Endpoint     : {endpoint}")
    print(f"HTTP Method      : {method}")
    print(f"HTTP Status Code : {response.status_code}")

    response.raise_for_status()
    return response.json()


def main():
    print("\nPREFECT CLOUD API TESTING")
    print("=" * 65)

    # API 1: Retrieve flow details
    flows = call_api(
        "POST",
        "/flows/filter",
        {
            "flows": {
                "name": {
                    "any_": ["adult-income-dataops-pipeline"]
                }
            }
        }
    )

    print("\nAPI 1 - FLOW DETAILS")

    if flows:
        flow = flows[0]
        print(f"Flow Name : {flow.get('name')}")
        print(f"Flow ID   : {flow.get('id')}")
    else:
        print("No matching flow found.")
        return

    # API 2: Retrieve deployment details
    deployments = call_api(
        "POST",
        "/deployments/filter",
        {
            "deployments": {
                "name": {
                    "any_": ["adult-income-dataops-deployment"]
                }
            }
        }
    )

    print("\nAPI 2 - DEPLOYMENT DETAILS")

    if deployments:
        deployment = deployments[0]
        schedule = deployment.get("schedule") or {}

        print(f"Deployment Name : {deployment.get('name')}")
        print(f"Deployment ID   : {deployment.get('id')}")
        print(f"Deployment Status : {deployment.get('status')}")
        print(f"Schedule Active : {deployment.get('is_schedule_active')}")
        print(f"Schedule Interval : {schedule.get('interval')} seconds")
        print(f"Schedule Timezone  : {schedule.get('timezone')}")
    else:
        print("No matching deployment found.")
        return

    # API 3: Retrieve flow-run details
    flow_runs = call_api(
        "POST",
        "/flow_runs/filter",
        {
            "sort": "START_TIME_DESC",
            "limit": 5
        }
    )

    print("\nAPI 3 - FLOW RUN DETAILS")

    if flow_runs:
        for index, run in enumerate(flow_runs, start=1):
            print(f"\nFlow Run {index}")
            print(f"  Run Name          : {run.get('name')}")
            print(f"  Run ID            : {run.get('id')}")
            print(f"  State              : {run.get('state_name')}")
            print(f"  Expected Start Time: {run.get('expected_start_time')}")
    else:
        print("No flow runs found.")

    # API 4: Retrieve details of an individual flow run
    if flow_runs:
        flow_run_id = flow_runs[0]["id"]

        flow_run = call_api(
            "GET",
            f"/flow_runs/{flow_run_id}"
        )

        print("\nAPI 4 - INDIVIDUAL FLOW RUN DETAILS")
        print(f"Run Name       : {flow_run.get('name')}")
        print(f"Run ID         : {flow_run.get('id')}")
        print(f"Flow Name      : {flow_run.get('flow_name')}")
        print(f"Flow ID        : {flow_run.get('flow_id')}")
        print(f"Deployment ID  : {flow_run.get('deployment_id')}")
        print(f"Run State      : {flow_run.get('state_name')}")
        print(f"Expected Start : {flow_run.get('expected_start_time')}")

    print("\n" + "=" * 65)
    print("PREFECT CLOUD API TESTING COMPLETED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()