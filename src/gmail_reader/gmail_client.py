from google.auth.external_account_authorized_user import Credentials as ExternalCreds
from google.oauth2.credentials import Credentials as OAuthCredentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from typing import Dict, Iterator, Union

from src.core.config import TOKEN_FILE, CREDENTIALS_FILE, SCOPES, OAUTH_PORT


def get_credentials() -> Union[OAuthCredentials, ExternalCreds] | None:
    try:
        creds = None
        if TOKEN_FILE.exists():
            creds = OAuthCredentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                #helper class for desktop/command-line applications
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(CREDENTIALS_FILE), SCOPES
                )
                flow.run_local_server(
                    port=OAUTH_PORT, access_type="offline", prompt="consent"
                )
                creds = flow.credentials

            TOKEN_FILE.write_text(creds.to_json())
        return creds
    except Exception as e:
        raise Exception(f"Credential error: {e}")


def read_inbox() -> Iterator[list[Dict[str, str]]]:
    try:
        service = build("gmail", "v1", credentials=get_credentials())
        email_service = service.users().messages()
        results = email_service.list(
            userId="me", labelIds=["INBOX"], maxResults=10
        ).execute()
        messages = results.get("messages", [])
        for msg_meta in messages:
            message = email_service.get(
                userId="me",
                id=msg_meta["id"],
                format="metadata",
                metadataHeaders=["From", "Subject", "Date"],
            ).execute()
            yield message["payload"]["headers"]

    except Exception as e:
        raise Exception(f"Gmail API error: {e}")
