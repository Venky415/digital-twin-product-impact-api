from services.funnel_service import compute_funnel
from services.prediction_service import predict_impact
from fastapi import FastAPI, UploadFile, File
from services.analytics_service import save_analytics_file
from services.doc_service import save_doc_file

app = FastAPI(title="Product Change Digital Twin API")

@app.get("/")
def root():
    return {"status": "PCDT API running"}

@app.post("/upload/analytics")
async def upload_analytics(file: UploadFile = File(...)):
    path = save_analytics_file(file)
    return {
        "message": "Analytics file uploaded successfully",
        "path": path
    }

@app.post("/upload/docs")
async def upload_docs(file: UploadFile = File(...)):
    path = save_doc_file(file)
    return {
        "message": "Document uploaded successfully",
        "path": path
    }
@app.get("/analytics/funnel")
def get_funnel():
    return compute_funnel()

@app.post("/predict/impact")
def predict(change_type: str):
    return predict_impact(change_type)


