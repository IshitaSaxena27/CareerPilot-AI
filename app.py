import os
from functools import wraps
import time

from services.job_api_service import search_jooble_jobs
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, abort
)
from flask_login import (
    LoginManager, login_user, logout_user,
    login_required, current_user
)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

from extensions import db
from models import User, Job, Application
from services.resume_service import extract_pdf_text, extract_skills
from services.orchestrator import CareerOrchestrator

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "change-this-secret")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL", "sqlite:///careerpilot.db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER"] = os.path.join(
    BASE_DIR, os.getenv("UPLOAD_FOLDER", "uploads")
)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
login_manager.login_message = "Please log in to access your dashboard."



# Cache job searches for 15 minutes to reduce API requests.
JOB_CACHE = {}
JOB_CACHE_DURATION = 900


def get_live_jobs(keywords, location):
    keywords = (keywords or "").strip()
    location = (location or "India").strip()

    if not keywords:
        return []

    cache_key = (keywords.lower(), location.lower())
    now = time.time()

    cached = JOB_CACHE.get(cache_key)

    if cached and now - cached["time"] < JOB_CACHE_DURATION:
        return cached["jobs"]

    external_jobs = search_jooble_jobs(keywords, location)

    live_jobs = []

    for item in external_jobs:
        job = Job.query.filter_by(
            source_url=item["source_url"]
        ).first()

        if not job:
            job = Job(
                title=item["title"],
                company=item["company"],
                location=item["location"],
                job_type=item["job_type"],
                description=item["description"],
                source_label="Jooble API",
                source_url=item["source_url"]
            )
            db.session.add(job)

        else:
            job.title = item["title"]
            job.company = item["company"]
            job.location = item["location"]
            job.job_type = item["job_type"]
            job.description = item["description"]
            job.source_label = "Jooble API"

        # Identify skills in the actual job description.
        skills = extract_skills(item["description"])
        job.required_skills = ", ".join(skills)

        live_jobs.append(job)

    db.session.commit()

    # Cache the database-backed results.
    JOB_CACHE[cache_key] = {
        "time": now,
        "jobs": live_jobs
    }

    return live_jobs



def remove_demo_jobs():
    demo_jobs = Job.query.filter(
        Job.source_label.in_(["Demo listing", "Sample listing"])
    ).all()

    for job in demo_jobs:
        Application.query.filter_by(
            job_id=job.id
        ).delete(synchronize_session=False)

        db.session.delete(job)

    db.session.commit()


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


@app.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            flash("Please complete all fields.", "danger")
        elif len(password) < 6:
            flash("Password must contain at least 6 characters.", "danger")
        elif User.query.filter_by(email=email).first():
            flash("An account with this email already exists.", "warning")
        else:
            user = User(
                name=name,
                email=email,
                password_hash=generate_password_hash(password)
            )
            db.session.add(user)
            db.session.commit()
            login_user(user)
            flash("Your account has been created.", "success")
            return redirect(url_for("dashboard"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for("dashboard"))

        flash("Incorrect email or password.", "danger")

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))


@app.route("/dashboard")
@login_required
def dashboard():
    applications = Application.query.filter_by(user_id=current_user.id).all()
    jobs = Job.query.all()
    resume_data = CareerOrchestrator.resume_review(current_user.resume_text or "")

    counts = {
        "total": len(applications),
        "applied": sum(a.status == "Applied" for a in applications),
        "interviews": sum(a.status == "Interview" for a in applications),
        "offers": sum(a.status == "Offer" for a in applications)
    }

    return render_template(
        "dashboard.html",
        counts=counts,
        jobs=jobs[:4],
        resume_data=resume_data
    )


@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        current_user.name = request.form.get("name", "").strip()
        current_user.target_role = request.form.get("target_role", "").strip()
        current_user.preferred_location = request.form.get("preferred_location", "").strip()
        current_user.skills = request.form.get("skills", "").strip()
        db.session.commit()
        flash("Profile updated successfully.", "success")
        return redirect(url_for("profile"))

    return render_template("profile.html")


@app.route("/resume", methods=["GET", "POST"])
@login_required
def resume():
    if request.method == "POST":
        file = request.files.get("resume_file")

        if not file or not file.filename:
            flash("Choose a PDF file first.", "warning")
            return redirect(url_for("resume"))

        if not file.filename.lower().endswith(".pdf"):
            flash("Only PDF resumes are supported.", "danger")
            return redirect(url_for("resume"))

        filename = secure_filename(file.filename)
        stored_name = f"user_{current_user.id}_{filename}"
        path = os.path.join(app.config["UPLOAD_FOLDER"], stored_name)

        file.save(path)

        try:
            text = extract_pdf_text(path)
            if not text.strip():
                raise ValueError("No readable text was found in the PDF.")

            current_user.resume_filename = stored_name
            current_user.resume_text = text
            db.session.commit()
            flash("Resume uploaded and analysed successfully.", "success")
        except Exception as error:
            if os.path.exists(path):
                os.remove(path)
            flash(f"Could not read this PDF: {error}", "danger")

        return redirect(url_for("resume"))

    analysis = CareerOrchestrator.resume_review(current_user.resume_text or "")
    return render_template("resume.html", analysis=analysis)



@app.route("/jobs")
@login_required
def jobs():
    search = request.args.get("q", "").strip()

    keywords = search or current_user.target_role or ""

    location = current_user.preferred_location or "India"

    all_jobs = []
    error = None

    if keywords:
        try:
            all_jobs = get_live_jobs(keywords, location)
        except RuntimeError as e:
            error = str(e)

    saved_ids = {
        a.job_id
        for a in Application.query.filter_by(
            user_id=current_user.id
        ).all()
    }

    return render_template(
        "jobs.html",
        jobs=all_jobs,
        saved_ids=saved_ids,
        search=search,
        error=error
    )


@app.route("/save-job/<int:job_id>", methods=["POST"])
@login_required
def save_job(job_id):
    job = db.session.get(Job, job_id)
    if not job:
        abort(404)

    existing = Application.query.filter_by(
        user_id=current_user.id, job_id=job_id
    ).first()

    if not existing:
        db.session.add(Application(
            user_id=current_user.id,
            job_id=job_id,
            status="Interested"
        ))
        db.session.commit()
        flash("Job added to your application tracker.", "success")
    else:
        flash("This job is already in your tracker.", "info")

    return redirect(request.referrer or url_for("jobs"))



@app.route("/matches")
@login_required
def matches():
    keywords = current_user.target_role or ""

    if not keywords:
        flash("Add your target role in your profile first.", "warning")
        return redirect(url_for("profile"))

    location = current_user.preferred_location or "India"

    try:
        live_jobs = get_live_jobs(keywords, location)
        results = CareerOrchestrator.job_recommendations(
            current_user,
            live_jobs
        )

    except RuntimeError as error:
        flash(f"Unable to retrieve live jobs: {error}", "danger")
        results = []

    return render_template("matches.html", results=results)



@app.route("/skill-gap", methods=["GET", "POST"])
@login_required
def skill_gap():
    keywords = current_user.target_role or ""

    jobs = []
    selected_job = None
    result = None

    if keywords:
        try:
            jobs = get_live_jobs(
                keywords,
                current_user.preferred_location or "India"
            )
        except RuntimeError as error:
            flash(str(error), "danger")

    job_id = request.values.get("job_id", type=int)

    if job_id:
        selected_job = next(
            (job for job in jobs if job.id == job_id),
            None
        )

    if request.method == "POST" and selected_job:
        user_skills = extract_skills(
            current_user.resume_text or ""
        )

        user_skills.extend([
            s.strip()
            for s in (current_user.skills or "").split(",")
            if s.strip()
        ])

        required = [
            s.strip()
            for s in (selected_job.required_skills or "").split(",")
            if s.strip()
        ]

        result = CareerOrchestrator.skill_analysis(
            user_skills,
            required
        )

    return render_template(
        "skill_gap.html",
        jobs=jobs,
        selected_job=selected_job,
        result=result
    )


@app.route("/ats", methods=["GET", "POST"])
@login_required
def ats():
    result = None
    job_description = ""

    if request.method == "POST":
        job_description = request.form.get("job_description", "").strip()

        if not current_user.resume_text:
            flash("Upload your resume before running the keyword comparison.", "warning")
        elif not job_description:
            flash("Paste a job description first.", "warning")
        else:
            result = CareerOrchestrator.ats_review(
                current_user.resume_text,
                job_description
            )

    return render_template(
        "ats.html",
        result=result,
        job_description=job_description
    )


@app.route("/interview", methods=["GET", "POST"])
@login_required
def interview():
    questions = None

    if request.method == "POST":
        role = request.form.get("role", "").strip() or current_user.target_role
        skills = extract_skills(current_user.resume_text or "")
        skills.extend([
            s.strip() for s in (current_user.skills or "").split(",") if s.strip()
        ])
        questions = CareerOrchestrator.interview_plan(role, list(dict.fromkeys(skills)))

    return render_template("interview.html", questions=questions)


@app.route("/tracker")
@login_required
def tracker():
    applications = Application.query.filter_by(
        user_id=current_user.id
    ).order_by(Application.id.desc()).all()

    return render_template("tracker.html", applications=applications)


@app.route("/update-application/<int:application_id>", methods=["POST"])
@login_required
def update_application(application_id):
    application = db.session.get(Application, application_id)

    if not application or application.user_id != current_user.id:
        abort(404)

    status = request.form.get("status", "")
    allowed = ["Interested", "Applied", "Interview", "Offer", "Rejected"]

    if status in allowed:
        application.status = status
        application.notes = request.form.get("notes", "").strip()
        db.session.commit()
        flash("Application updated.", "success")

    return redirect(url_for("tracker"))


@app.errorhandler(413)
def file_too_large(error):
    flash("The uploaded file is too large. Maximum size is 5 MB.", "danger")
    return redirect(url_for("resume"))



with app.app_context():
    db.create_all()
    remove_demo_jobs()

    
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)