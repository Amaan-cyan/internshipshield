"""InternshipShield web shell.

Owner: Person A (Amaan) - routes, templates, static assets.

This module is only the shared UI shell: navigation, design tokens and
empty states for the five screens. Feature logic lives with its owner:
Discover/Capture with Person A, OfferCheck/Tracker/Today with Person B.
No risk verdict is computed or displayed here.
"""

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="InternshipShield")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

SCREENS = [
    {
        "slug": "discover",
        "path": "/discover",
        "title": "Discover",
        "tagline": "Internships from verified sources, with provenance and freshness.",
        "empty": "No listings yet. The 3-source pilot lands in Checkpoint 3.",
        "owner": "Person A",
    },
    {
        "slug": "capture",
        "path": "/capture",
        "title": "Capture",
        "tagline": "Paste many applications at once. Missing fields never block saving.",
        "empty": "Nothing captured yet. Bulk paste lands in Checkpoint 2.",
        "owner": "Person A",
    },
    {
        "slug": "check",
        "path": "/check",
        "title": "Check",
        "tagline": "Paste a suspicious offer and get an explainable verdict.",
        "empty": "OfferCheck lands in Checkpoint 1.",
        "owner": "Person B",
    },
    {
        "slug": "tracker",
        "path": "/tracker",
        "title": "Tracker",
        "tagline": "Every application, its stage, and its next action.",
        "empty": "No applications tracked yet. The tracker lands in Checkpoint 2.",
        "owner": "Person B",
    },
    {
        "slug": "today",
        "path": "/today",
        "title": "Today",
        "tagline": "Only what needs you today: deadlines, follow-ups, replies.",
        "empty": "Nothing due. Today lands in Checkpoint 2.",
        "owner": "Person B",
    },
]


def render(request: Request, screen: dict | None) -> HTMLResponse:
    return templates.TemplateResponse(
        request,
        "screen.html",
        {"screens": SCREENS, "screen": screen},
    )


@app.get("/", response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    return render(request, None)


def _make_route(screen: dict):
    def route(request: Request) -> HTMLResponse:
        return render(request, screen)

    return route


for _screen in SCREENS:
    app.get(_screen["path"], response_class=HTMLResponse, name=_screen["slug"])(
        _make_route(_screen)
    )
