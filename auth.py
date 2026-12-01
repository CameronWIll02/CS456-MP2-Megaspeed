"""AUTHENTICATION & SESSION MANAGEMENT  -- owner: Groupmate A

Contract the rest of the app relies on (keep these names/signatures):
    bp                   Flask blueprint with /login (GET, POST) and /logout (POST)
    get_current_user()   -> sqlite3.Row of the logged-in user (id, username, role) or None
    SESSION_COOKIE       name of the cookie holding the session ID

TODO (Groupmate A):
  [ ] POST /login: look up user, verify with werkzeug check_password_hash
  [ ] On success: generate a NEW id with secrets.token_urlsafe(32), INSERT into sessions,
      delete any session id the client already had (prevents session fixation)
  [ ] Set cookie: httponly=True, samesite="Strict" (secure=True only if serving HTTPS)
  [ ] get_current_user(): read cookie, look up sessions row, enforce idle + absolute
      timeouts (delete expired rows), update last_seen, return the joined user row
  [ ] POST /logout: DELETE the sessions row server-side, then clear the cookie
  [ ] Generic "invalid username or password" message (no user enumeration)
"""
from flask import Blueprint, render_template

bp = Blueprint("auth", __name__)

SESSION_COOKIE = "sid"
IDLE_TIMEOUT_SECONDS = 15 * 60
ABSOLUTE_TIMEOUT_SECONDS = 8 * 60 * 60


def get_current_user():
    # TODO (Groupmate A): replace stub. Until then everyone is anonymous.
    return None


@bp.route("/login", methods=["GET", "POST"])
def login():
    # TODO (Groupmate A): handle POST
    return render_template("login.html", error=None)


@bp.route("/logout", methods=["POST"])
def logout():
    # TODO (Groupmate A)
    return "Not implemented yet", 501
