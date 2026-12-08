from flask import Flask, render_template
from db import db, JobPosts, User, Students, Businesses
from flask import Blueprint, render_template, abort, request, jsonify

bp = Blueprint('stellen_verwalten', __name__)

def stellen_erstellen (job_title, company_name, location, description, salary, duration_months, study_program_name):
    neue_stelle = JobPosts(
        job_title=job_title,
        company_name=company_name,
        location=location,
        description=description,
        salary=salary,
        duration_months=duration_months,
        study_program_id=study_program_name
    )
    db.session.add(neue_stelle)
    db.session.commit()
    return neue_stelle


def stellen_bearbeiten(stellen_id, job_title, company_name, location, description, salary, duration_months, study_program_name):
    stelle = JobPosts.query.get(stellen_id)
    if stelle:
        stelle.job_title = job_title
        stelle.company_name = company_name
        stelle.location = location
        stelle.description = description
        stelle.salary = salary
        stelle.duration_months = duration_months
        stelle.study_program_id = study_program_name
        db.session.commit()
        return stelle
    else:
        return None
    
def stellen_archivieren(stellen_id):
    stelle = JobPosts.query.get(stellen_id)
    if stelle:
        db.session.delete(stelle)
        db.session.commit()
        return True
    else:
        return False
    #überlegen wie man die stellen am besten archivieren kann und dann wieder "rausholen" bei Bedarf.#
        #hab überlegt eine "archiviert" Tabelle zu erstellen mit der ID von Jobposts als FK.