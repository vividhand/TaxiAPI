from core.setting import engine
from sqlalchemy.orm import Session
from sqlalchemy import select, update
from models import UsersOrm, EmailVerificationOrm

class UserRepositories:
    def __init__(self):
        self.session = Session(engine)

    def add_user(self, full_name: str, email: str, password: str):
            with self.session as sess:
                new_user = UsersOrm(fullname=full_name, email=email, password=password)
                sess.add(new_user)
                sess.commit()

    def select_user_by_verification_token(self, token: str) -> UsersOrm:
        with self.session as sess:
            request = select(UsersOrm).select_from(UsersOrm).join(EmailVerificationOrm, EmailVerificationOrm.user_id == UsersOrm.id).where(EmailVerificationOrm.token == token)
            response = sess.execute(request).scalars().first()
            return response

    def select_user_by_email(self, email: str) -> UsersOrm:
        with self.session as sess:
            request = select(UsersOrm).where(UsersOrm.email == email)
            response = sess.execute(request).scalars().first()
            return response

    def select_user_by_id(self, user_id: int) -> UsersOrm:
        with self.session as sess:
            request = select(UsersOrm).where(UsersOrm.id == user_id)
            response = sess.execute(request).scalars().first()
            return response
    def make_admin(self, user_id: int):
        with self.session as sess:
            request = update(UsersOrm).where(UsersOrm.id == user_id).values(is_admin = True)
            sess.execute(request)
            sess.commit()