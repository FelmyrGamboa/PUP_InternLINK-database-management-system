from fastapi import FastAPI
from routers import (
    applications,
    colleges,
    companies,
    company_supervisors,
    departments,
    evaluations,
    faculties,
    internship_opportunities,
    internship_placements,
    progress_reports,
    programs,
    requirements,
    section_assignments,
    student_submissions,
    students,
    users,
)
import uvicorn 

app = FastAPI(
    title="PUP InternLINK API", 
    description="Backend API for the PUP InternLINK System",
    version="1.0.0")

for api_router in (
    colleges.router,
    applications.router,
    companies.router,
    company_supervisors.router,
    departments.router,
    evaluations.router,
    faculties.router,
    internship_opportunities.router,
    internship_placements.router,
    progress_reports.router,
    programs.router,
    requirements.router,
    section_assignments.router,
    students.router,
    student_submissions.router,
    users.router,
):
    app.include_router(api_router)

@app.get("/")
def root():
    return {
        "message" : "PUP InternLINK API is running successfully."
    }

if __name__ == "__main__": 
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
