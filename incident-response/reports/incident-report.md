# Incident IR-01 — preliminary investigation

**Priority:** High (suspected endpoint compromise)  
**Scope:** WS-03 and account a.reed; fictional tabletop exercise  
**Time:** 1 December 2026, UTC

## Executive summary

A suspicious message preceded a browser request, an unfamiliar process and network activity on the same workstation. The sequence is sufficiently concerning to contain and investigate in a real environment. It does not establish malware execution, credential theft or data loss.

## Evidence

- IR01: External invoice-related mail was delivered despite a failed authentication result.
- IR02–IR03: A request for the associated domain and a DNS resolution were observed.
- IR04: A process named invoice-viewer.exe started. A name alone is not proof of malicious code.
- IR05–IR06: An outbound connection and a related endpoint alert warrant investigation.
- IR08: The employee reported the email.
- IR07: Unrelated host and destination; excluded from the incident timeline.

Potential indicators: invoice-check.example, 203.0.113.17 and invoice-viewer.exe. They are synthetic observations, not threat intelligence to distribute or block on real systems.

## Response plan

1. Preserve relevant email headers, endpoint process details, volatile evidence where policy allows, and logs. Record collection times and hashes for acquired files.
2. Escalate to the incident owner; isolate the affected workstation if authorised and operationally appropriate. Review sign-ins and revoke sessions if credential compromise is suspected.
3. Check other recipients, matching process activity, network connections and any confirmed malicious artefacts. Do not classify unrelated alerts as part of the incident without a supporting link.
4. Remove verified malicious artefacts, recover through an approved build if required, and validate endpoint health before reconnecting.
5. Review mail filtering, user reporting and detection coverage. Document lessons and owner-approved follow-up actions.

## Open questions

What was the file hash? Was the connection encrypted? Did the user enter credentials? Did the process make changes to the system? Was any data transferred? The fixture does not answer these questions, so impact and root cause remain unconfirmed.
