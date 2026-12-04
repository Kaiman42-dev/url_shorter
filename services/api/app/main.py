from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session
from sqlalchemy.sql import text

from app.db import get_session
from app.models import Link
from app.schemas import LinkCreate, LinkOut
from app.shortcode import generate_code

app = FastAPI()


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/readyz")
def readyz(session: Annotated[Session, Depends(get_session)]):
    try:
        session.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        raise HTTPException(status_code=503, detail="database unavailable") from exc
    return {"status": "ready"}


@app.post("/links", response_model=LinkOut, status_code=201)
def create_link(payload: LinkCreate, session: Annotated[Session, Depends(get_session)]):
    for _ in range(5):
        link = Link(code=generate_code(), target_url=str(payload.target_url))
        session.add(link)
        try:
            session.commit()
            return LinkOut(code=link.code, target_url=link.target_url)
        except IntegrityError:
            session.rollback()
    raise HTTPException(status_code=500, detail="could not generate a unique code")
