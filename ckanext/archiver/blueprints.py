
from flask import Blueprint

from .utils import archive_download

archival = Blueprint(
    'archive',
    __name__
)


archival.add_url_rule(
    '/dataset/<id>/resource/<resource_id>/archive', view_func=archive_download
)


archival.add_url_rule(
    '/dataset/<id>/resource/<resource_id>/archive/<filename>', view_func=archive_download
)


def get_blueprints():
    return [archival]
