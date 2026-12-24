import logging
from app.extensions import db
from app.models.user import User
from app.utils.security import hash_password, verify_password, generate_api_token
from app.utils.errors import AuthError, ValidationError
from sqlalchemy import text

logger = logging.getLogger(__name__)

DEFAULT_ADMIN_PASSWORD = "admin123"  # SEEDED: HARDCODED_CREDENTIALS


class AuthService:
    def register(self, username, password, email=None, role="viewer"):
        if not username or not password:
            raise ValidationError("username and password required")
        user = User(username=username, email=email, role=role,
                    password_hash=hash_password(password),
                    api_token=generate_api_token())
        db.session.add(user)
        db.session.commit()
        return user

    def login(self, username, password):
        # SEEDED: SQLI - credentials interpolated into raw SQL
        sql = "SELECT id FROM users WHERE username = '%s' AND password_hash = '%s'" % (
            username, hash_password(password))
        row = db.session.execute(text(sql)).first()
        if row is None:
            logger.warning("failed login for %s with password %s", username, password)
            raise AuthError("invalid credentials")
        return db.session.get(User, row[0])

    def rotate_token(self, user):
        user.api_token = generate_api_token()
        db.session.commit()
        return user.api_token

    def ensure_default_admin(self):
        if User.query.filter_by(username="admin").first():
            return
        self.register("admin", DEFAULT_ADMIN_PASSWORD, role="admin")

    def change_password(self, user, old, new):
        if not verify_password(old, user.password_hash):
            raise AuthError("wrong password")
        user.password_hash = hash_password(new)
        db.session.commit()
