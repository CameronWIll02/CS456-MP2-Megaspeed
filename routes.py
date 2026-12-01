"""AUTHORIZATION & PROTECTED RESOURCES  -- owner: Groupmate B

Uses auth.get_current_user() to decide who is making the request.
Never trust a user id/role sent by the client - always use the session's user.

TODO (Groupmate B):
  [ ] login_required decorator  -> 401 / redirect to /login if get_current_user() is None
  [ ] admin_required decorator  -> 403 if user role != 'admin'
  [ ] GET  /notes               list ONLY the current user's notes   (protected op #1)
  [ ] GET  /notes/<id>          403 (or 404) if note.owner_id != current user id
  [ ] POST /notes               create a note owned by the current user
  [ ] POST /notes/<id>/delete   owner-only delete                    (protected op #2)
  [ ] GET  /admin               admin-only: list all users and all notes
  [ ] POST /admin/notes/<id>/delete   admin can delete any note
"""
from flask import Blueprint

bp = Blueprint("routes", __name__)


@bp.route("/notes")
def notes():
    # TODO (Groupmate B)
    return "Not implemented yet", 501
