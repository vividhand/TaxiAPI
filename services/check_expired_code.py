from repositories import EmailVerifyRepositories, OrderVerifyRepositories, RefreshTokensRepositories
from datetime import datetime, UTC

def deactivate_expired_email_tokens():
    connect = EmailVerifyRepositories()
    rows = connect.get_all()
    detected_id = []
    for row in rows:
        row = row[0]
        expires_at = row.expires_at
        expires_at = expires_at.replace(tzinfo = UTC)
        if datetime.now(UTC)>=expires_at and not(row.it_expired):
            detected_id.append(row.id)
    if len(detected_id) != 0:
        connect.deactivate_old_codes(detected_id)
        print("INFO:     Email verification tokens have been expired.")

def deactivate_expired_order_tokens():
    connect = OrderVerifyRepositories()
    rows = connect.get_all()
    detected_id = []
    for row in rows:
        row = row[0]
        expires_at = row.expires_at
        expires_at = expires_at.replace(tzinfo = UTC)
        if datetime.now(UTC)>=expires_at and not (row.it_expired):
            detected_id.append(row.id)
    if len(detected_id) != 0:
        connect.deactivate_old_codes(detected_id)
        print("INFO:     Order verification tokens have been expired.")


def deactivate_expired_refresh_tokens():
    connect = RefreshTokensRepositories()
    rows = connect.get_all()
    detected_id = []
    for row in rows:
        row = row[0]
        expires_at = row.expires_at
        expires_at = expires_at.replace(tzinfo = UTC)
        if datetime.now(UTC)>=expires_at and not (row.it_expired):
            detected_id.append(row.id)
    if len(detected_id) != 0:
        connect.deactivate_old_codes(detected_id)
        print("INFO:     Refresh tokens have been expired.")



