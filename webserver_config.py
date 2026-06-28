import os
from flask_appbuilder.security.manager import AUTH_DB

# Enable anonymous access (Bypass login screen)
AUTH_TYPE = AUTH_DB
AUTH_ROLE_PUBLIC = 'Admin'
