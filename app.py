from workflow import build_graph
from mlflow_utils import start_mlflow_run, end_mlflow_run
import json
import mlflow

if __name__ == "__main__":
    start_mlflow_run()

    graph = build_graph()

    result = graph.invoke({
        "company_name": "Tesla"
    })

    print(result["final_output"])

    with open("sample_output.json", "w") as f:
        json.dump(result["final_output"], f, indent=2, default=str)

    mlflow.log_artifact("sample_output.json")

    end_mlflow_run()