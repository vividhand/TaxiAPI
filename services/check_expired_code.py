from repositories import EmailVerifyRepositories
from datetime import datetime, UTC

def deactivate_expired_tokens():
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


