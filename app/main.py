from fastapi import FastAPI

from app.schemas import AgentRequest

from app.planner import Planner
from app.executor import Executor
from app.reflector import Reflector
from app.document_generator import DocumentGenerator


planner = Planner()
executor = Executor()
reflector = Reflector()
doc_generator = DocumentGenerator()

app = FastAPI(
    title="Autonomous AI Agent",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "AI Agent Running"
    }


@app.post("/agent")
def run_agent(data: AgentRequest):

    try:

        plan = planner.create_plan(data.request)

        document = executor.execute(
            data.request,
            plan
        )

        improved_document, reflection = reflector.review(document)

        file_path = doc_generator.generate(improved_document)

        return {
            "status": "completed",
            "plan": plan,
            "reflection": reflection,
            "document_path": file_path,
            "document": improved_document
        }

    except Exception as e:

        return {
            "status": "failed",
            "error": str(e)
        }