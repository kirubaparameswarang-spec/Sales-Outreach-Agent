import os
import sys
from pathlib import Path
from datetime import datetime, timezone
from html import escape

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy import Column, Integer, String, Text, DateTime

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[2]

FIRST_HALF_DIR = (
    PROJECT_DIR
    / "FirstHalf"
    / "Task - 2 Draft Personalised Emails"
)

if not FIRST_HALF_DIR.exists():
    raise FileNotFoundError(
        f"FirstHalf folder not found: {FIRST_HALF_DIR}"
    )

# Ensure relative SQLite paths resolve from FirstHalf.
os.chdir(FIRST_HALF_DIR)

sys.path.insert(0, str(FIRST_HALF_DIR))

from dotenv import load_dotenv

load_dotenv(FIRST_HALF_DIR / ".env")

# Correct imports
from database import engine, SessionLocal
from models import Base, EmailDraft, Research


# --------------------------------------------------
# FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(title="Sales Outreach Approval UI")


# --------------------------------------------------
# APPROVAL AUDIT TABLE
# --------------------------------------------------

class ApprovalAudit(Base):

    __tablename__ = "approval_audit"

    id = Column(Integer, primary_key=True, index=True)

    draft_id = Column(Integer, nullable=False, index=True)

    run_id = Column(String(100), nullable=False, index=True)

    reviewer = Column(String(200), nullable=False)

    decision = Column(String(50), nullable=False)

    timestamp = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    reason = Column(Text, nullable=True)


Base.metadata.create_all(bind=engine)


# --------------------------------------------------
# HTML TEMPLATE
# --------------------------------------------------

def page(content):

    return f"""
    <!DOCTYPE html>
    <html>
    <head>

        <title>Sales Outreach Approval Dashboard</title>

        <style>

            body {{
                font-family: Arial, sans-serif;
                background: #f4f6f9;
                margin: 30px;
                color: #222;
            }}

            .container {{
                max-width: 1000px;
                margin: auto;
            }}

            .draft {{
                background: white;
                padding: 22px;
                margin-bottom: 20px;
                border-radius: 10px;
                border: 1px solid #ddd;
            }}

            input, textarea {{
                width: 100%;
                padding: 10px;
                margin: 8px 0 15px;
                box-sizing: border-box;
            }}

            textarea {{
                min-height: 130px;
            }}

            button {{
                padding: 10px 18px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                margin-right: 8px;
                color: white;
            }}

            .approve {{
                background: #198754;
            }}

            .edit {{
                background: #0d6efd;
            }}

            .reject {{
                background: #dc3545;
            }}

            .status {{
                font-weight: bold;
                color: #b7791f;
            }}

            a {{
                text-decoration: none;
            }}

        </style>

    </head>

    <body>

        <div class="container">

            <h1>Sales Outreach Approval Dashboard</h1>

            {content}

        </div>

    </body>
    </html>
    """


# --------------------------------------------------
# HOME: DISPLAY DRAFT EMAILS
# --------------------------------------------------

@app.get("/", response_class=HTMLResponse)
def list_drafts():

    db = SessionLocal()

    try:

        drafts = (
            db.query(EmailDraft)
            .filter(EmailDraft.status == "DRAFT")
            .order_by(EmailDraft.id)
            .all()
        )

        content = f"""
<h2>Pending Drafts: {len(drafts)}</h2>
<p><a href="/history">View Approval History</a></p>
"""

        if not drafts:

            content += "<p>No pending drafts.</p>"

        for draft in drafts:

            research = (
                db.query(Research)
                .filter(
                    Research.run_id == draft.run_id,
                    Research.company == draft.company
                )
                .first()
            )

            summary = (
                research.research_notes
                if research and research.research_notes
                else "No research summary available."
            )

            company = escape(draft.company)
            prospect = escape(draft.prospect_name)
            subject = escape(draft.subject)
            body = escape(draft.body)
            summary = escape(summary)

            content += f"""

            <div class="draft">

                <h2>{company}</h2>

                <p>
                    <b>Prospect:</b> {prospect}
                </p>

                <p>
                    <b>Research Summary:</b> {summary}
                </p>

                <p>
                    <b>Subject:</b> {subject}
                </p>

                <p><b>Email Body:</b></p>

                <p>{body}</p>

                <p class="status">
                    Status: {draft.status}
                </p>

                <form method="post"
                      action="/approve/{draft.id}">

                    <input
                        name="reviewer"
                        placeholder="Reviewer name"
                        required
                    >

                    <button class="approve">
                        Approve
                    </button>

                </form>

                <a href="/edit/{draft.id}">

                    <button class="edit">
                        Edit and Approve
                    </button>

                </a>

                <form method="post"
                      action="/reject/{draft.id}">

                    <input
                        name="reviewer"
                        placeholder="Reviewer name"
                        required
                    >

                    <input
                        name="reason"
                        placeholder="Reason for rejection"
                        required
                    >

                    <button class="reject">
                        Reject
                    </button>

                </form>

            </div>

            """

        return page(content)

    finally:

        db.close()


# --------------------------------------------------
# EDIT EMAIL PAGE
# --------------------------------------------------

@app.get("/edit/{draft_id}", response_class=HTMLResponse)
def edit_draft(draft_id: int):

    db = SessionLocal()

    try:

        draft = (
            db.query(EmailDraft)
            .filter(
                EmailDraft.id == draft_id,
                EmailDraft.status == "DRAFT"
            )
            .first()
        )

        if not draft:

            return HTMLResponse(
                "Draft not found or not editable.",
                status_code=404
            )

        subject = escape(draft.subject, quote=True)
        body = escape(draft.body)

        content = f"""

        <h2>Edit Email - {escape(draft.company)}</h2>

        <form method="post"
              action="/edit/{draft.id}">

            <label>Reviewer</label>

            <input
                name="reviewer"
                placeholder="Reviewer name"
                required
            >

            <label>Email Subject</label>

            <input
                name="subject"
                value="{subject}"
                required
            >

            <label>Email Body</label>

            <textarea
                name="body"
                required
            >{body}</textarea>

            <button class="approve">
                Save Changes and Approve
            </button>

        </form>

        <a href="/">Back to Dashboard</a>

        """

        return page(content)

    finally:

        db.close()


# --------------------------------------------------
# APPROVE EMAIL
# --------------------------------------------------

@app.post("/approve/{draft_id}")
def approve_draft(
    draft_id: int,
    reviewer: str = Form(...)
):

    db = SessionLocal()

    try:

        draft = (
            db.query(EmailDraft)
            .filter(EmailDraft.id == draft_id)
            .with_for_update()
            .first()
        )

        if not draft or draft.status != "DRAFT":

            return HTMLResponse(
                "Only DRAFT emails can be approved.",
                status_code=409
            )

        if not reviewer.strip():

            return HTMLResponse(
                "Reviewer name is required.",
                status_code=400
            )

        draft.status = "APPROVED"

        audit = ApprovalAudit(

            draft_id=draft.id,
            run_id=draft.run_id,
            reviewer=reviewer.strip(),
            decision="APPROVED",
            reason="Approved without changes"

        )

        db.add(audit)

        db.commit()

        return RedirectResponse("/", status_code=303)

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()


# --------------------------------------------------
# EDIT AND APPROVE EMAIL
# --------------------------------------------------

@app.post("/edit/{draft_id}")
def save_edit(

    draft_id: int,
    reviewer: str = Form(...),
    subject: str = Form(...),
    body: str = Form(...)

):

    db = SessionLocal()

    try:

        draft = (
            db.query(EmailDraft)
            .filter(EmailDraft.id == draft_id)
            .with_for_update()
            .first()
        )

        if not draft or draft.status != "DRAFT":

            return HTMLResponse(
                "Only DRAFT emails can be edited.",
                status_code=409
            )

        if not reviewer.strip() or not subject.strip() or not body.strip():

            return HTMLResponse(
                "Reviewer, subject and body are required.",
                status_code=400
            )

        draft.subject = subject.strip()

        draft.body = body.strip()

        draft.status = "APPROVED"

        audit = ApprovalAudit(

            draft_id=draft.id,
            run_id=draft.run_id,
            reviewer=reviewer.strip(),
            decision="EDITED_AND_APPROVED",
            reason="Email edited and approved"

        )

        db.add(audit)

        db.commit()

        return RedirectResponse("/", status_code=303)

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()


# --------------------------------------------------
# REJECT EMAIL
# --------------------------------------------------

@app.post("/reject/{draft_id}")
def reject_draft(

    draft_id: int,
    reviewer: str = Form(...),
    reason: str = Form(...)

):

    db = SessionLocal()

    try:

        draft = (
            db.query(EmailDraft)
            .filter(EmailDraft.id == draft_id)
            .with_for_update()
            .first()
        )

        if not draft or draft.status != "DRAFT":

            return HTMLResponse(
                "Only DRAFT emails can be rejected.",
                status_code=409
            )

        if not reviewer.strip() or not reason.strip():

            return HTMLResponse(
                "Reviewer and rejection reason are required.",
                status_code=400
            )

        draft.status = "REJECTED"

        audit = ApprovalAudit(

            draft_id=draft.id,
            run_id=draft.run_id,
            reviewer=reviewer.strip(),
            decision="REJECTED",
            reason=reason.strip()

        )

        db.add(audit)

        db.commit()

        return RedirectResponse("/", status_code=303)

    except Exception:

        db.rollback()
        raise

    finally:

        db.close()


# --------------------------------------------------
# HEALTH CHECK
# --------------------------------------------------

@app.get("/health")
def health():

    return {
        "status": "ok",
        "service": "approval-ui"
    }
# --------------------------------------------------
# APPROVAL HISTORY PAGE
# --------------------------------------------------

@app.get("/history", response_class=HTMLResponse)
def approval_history():

    db = SessionLocal()

    try:
        records = (
            db.query(ApprovalAudit, EmailDraft)
            .join(
                EmailDraft,
                ApprovalAudit.draft_id == EmailDraft.id
            )
            .order_by(ApprovalAudit.timestamp.desc())
            .all()
        )

        content = """
        <h2>Approval History</h2>
        <p><a href="/">Back to Dashboard</a></p>
        """

        if not records:
            content += "<p>No approval decisions recorded yet.</p>"

        for audit, draft in records:

            content += f"""
            <div class="draft">
                <h3>{escape(draft.company)}</h3>

                <p><b>Prospect:</b>
                {escape(draft.prospect_name)}</p>

                <p><b>Decision:</b>
                {escape(audit.decision)}</p>

                <p><b>Current Status:</b>
                {escape(draft.status)}</p>

                <p><b>Reviewer:</b>
                {escape(audit.reviewer)}</p>

                <p><b>Timestamp:</b>
                {escape(str(audit.timestamp))}</p>

                <p><b>Reason:</b>
                {escape(audit.reason or "No reason provided")}</p>

                <p><b>Run ID:</b>
                {escape(audit.run_id)}</p>
            </div>
            """

        return page(content)

    finally:
        db.close()