"""Data source connectors for Deep Research."""

from strawberry.connectors._stubs import (
    Attachment,
    BaseConnector,
    Document,
    SyncStatus,
)
from strawberry.connectors.store import KnowledgeStore

__all__ = ["Attachment", "BaseConnector", "Document", "KnowledgeStore", "SyncStatus"]

# Auto-register built-in connectors
import strawberry.connectors.obsidian  # noqa: F401

try:
    import strawberry.connectors.gmail  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.gmail_imap  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.gdrive  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import strawberry.connectors.notion  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.granola  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.gcontacts  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.imessage  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.apple_notes  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.apple_music  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.apple_contacts  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.apple_calendar  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.slack_connector  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.outlook  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.imap  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.gcalendar  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.dropbox  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import strawberry.connectors.whatsapp  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.oura  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.apple_health  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.strava  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.spotify  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.google_tasks  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.weather  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.github_notifications  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.hackernews  # noqa: F401
except ImportError:
    pass

try:
    import strawberry.connectors.news_rss  # noqa: F401
except ImportError:
    pass
