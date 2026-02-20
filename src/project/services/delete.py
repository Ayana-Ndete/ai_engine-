from  project.model import Project, ProjectDelete
from database.config import Session
from fastapi import HTTPException   

def delete_project(db:Session , project_delete:ProjectDelete):
    project = db.query(Project).filter(Project.id == project_delete.id).first()
    if project:
        db.delete(project)
        db.commit()
        return {
            "message": f"the project with id {project_delete.id} has been deleted successfully"
        }
    raise HTTPException(status_code= 404, detail = f"the project with id {project_delete.id} does not exist")
    

    