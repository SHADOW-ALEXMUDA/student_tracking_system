from extensions import db

from models.project import Project


def create_project(
    title,
    description,
    user_id,
    file_name=None
):

    project = Project(

        title=title,

        description=description,

        file_name=file_name,

        user_id=user_id
    )

    db.session.add(
        project
    )

    db.session.commit()

    return project


def delete_project(
    project
):

    db.session.delete(
        project
    )

    db.session.commit()