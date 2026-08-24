from inference_sdk import InferenceHTTPClient


client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="9y9uDeGfnHMZnj2XAlFg"
)

result = client.run_workflow(
    workspace_name="hemanath-t",
    workflow_id="rumble-strip-detection-vrumble-strip-detection-2-rfdetr-small-t1-logic",
    images={
        "image": r"C:\Users\HEMANATH\rumble_strip_project\test.png"
    },
    use_cache=True
)

print(result)
