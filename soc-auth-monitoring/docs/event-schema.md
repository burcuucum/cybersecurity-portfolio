# Event model

Each JSON line has an immutable event ID, ISO 8601 timestamp with timezone, host, account, source IP and one of three actions: failed_login, successful_login, privileged_group_add.

This simplified format intentionally avoids product-specific log fields. Example mapping for a later live lab:

| Normalized field | Example Windows source | Example Linux source |
| --- | --- | --- |
| timestamp | Event creation time | journal timestamp |
| host | Computer | hostname |
| user | Target account | authentication account |
| source_ip | Source network address when present | remote address when present |
| action | Event ID and message classification | message classification |

Do not fabricate a missing IP address. Treat missing fields as a data-quality issue and define how that record is handled before applying correlation. Authentication success and failure need to be associated with the same target identity.
