
from flask_login import UserMixin
from extensions import db


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    target_role = db.Column(db.String(120), default="")
    preferred_location = db.Column(db.String(120), default="")
    skills = db.Column(db.Text, default="")

    resume_filename = db.Column(db.String(255))
    resume_text = db.Column(db.Text)


class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(150), nullable=False)
    company = db.Column(db.String(150), nullable=False)

    location = db.Column(db.String(100))
    job_type = db.Column(db.String(80))

    required_skills = db.Column(db.Text)
    description = db.Column(db.Text)

    source_label = db.Column(
        db.String(100),
        default="Sample listing"
    )

    source_url = db.Column(db.String(500))


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    job_id = db.Column(
        db.Integer,
        db.ForeignKey("job.id"),
        nullable=False
    )

    status = db.Column(
        db.String(50),
        default="Interested"
    )

    notes = db.Column(db.Text, default="")

    job = db.relationship("Job")

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "job_id",
            name="unique_user_job"
        ),
    )
