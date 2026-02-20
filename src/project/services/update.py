from project.model import Project, ProjectUpdate
from database.config import Session
from fastapi import HTTPException   

def update_project(db:Session, project_update:ProjectUpdate):
    project = db.query(Project).filter(Project.id == project_update.id).first()
    
    if not project:
        raise HTTPException(status_code = 404 , detail = "the project with the id {project_update.id} was not found")
    if project_update.name is not None:
        project.name = project_update.name
    if project_update.description is not None:
        project.description = project_update.description    
    if project_update.prompt_id is not None:
        project.prompt_id = project_update.prompt_id 

    db.commit()
    db.refresh(project)
    
    return project


