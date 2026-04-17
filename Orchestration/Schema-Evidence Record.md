# EVIDENCE_RECORD_SCHEMA v1.2

## PURPOSE

Define one minimal machine-readable record for automatically or semi-automatically captured evidence events.

An evidence record is not itself a full governed artifact.
It is a reusable raw capture unit that later evidence-bearing artifacts may reference.

---

## REQUIRED STRUCTURE

### 1. `record_id`

One stable identifier for the captured record.

### 2. `captured_at`

Timestamp in ISO 8601 format.

### 3. `surface_id`

The canonical surface identifier used by the consuming evidence object or markdown artifact.

### 4. `surface_type`

Allowed examples:

- `FILE`
- `ARTIFACT`
- `COMMAND`
- `LOG`
- `TEST_OUTPUT`
- `DOC`
- `CRITIQUE_PACKET`
- `HANDOFF_PACKET`
- `CRITIQUE_ASSESSMENT`
- `BUNDLE_SCAN`

### 5. `reference`

Exact locator for the captured surface.

Examples:

- file path
- artifact path
- command string
- log name

### 6. `capture_mode`

Allowed examples:

- `FILE_SNAPSHOT`
- `COMMAND_EXECUTION`
- `MANUAL_OBSERVATION`
- `AUTO_CLOSEOUT_CAPTURE`
- `BUNDLE_SCAN_SUMMARY`

### 7. `observation`

The exact observed output, excerpt, or bounded manual note captured from the surface.

### 8. `why_inspected`

State why this surface was inspected.

### 9. `content_sha256`

Use a digest when available.

If unavailable:

> NONE

### 10. `exit_code`

Required for command execution capture.

If not applicable:

> NONE

---

## RULES

1. Evidence records are appendable raw capture units and should not be rewritten to improve narrative quality.
2. The record must preserve exact surface identity and timestamp.
3. A record may be referenced by a later evidence object or markdown artifact, but the later artifact must still explain what the record proves and does not prove.
4. One evidence record does not by itself authorize a high-confidence conclusion.
5. When a project-local `Governance/` root exists, the default append ledger for automatically or semi-automatically captured evidence records should be:

`Governance/EVIDENCE_RECORDS.jsonl`

6. A tool may still emit one standalone JSON record elsewhere for inspection or transport, but that does not replace the default append-ledger expectation when governed work is active.
7. Under the stronger-critic and deeper-automation baseline, the preferred one-key close-out path should append bounded records for:

- generated critique packet,
- generated `CRITIQUE_REPORT`,
- gate summary,
- critique-response assessment when present,
- generated `HANDOFF_PACKET`,
- post-write bundle-scan summary.

8. Evidence-ledger capture is a traceability surface, not a replacement for governed artifacts. Review / handoff decisions still belong in the governed markdown artifacts.

---

New clarification added in v1.2:

| Section | Source |
|---|---|
| Section surface_type / Section capture_mode / Section RULES one-key close-out capture | Formalized stronger-critic / deeper-automation evidence-ledger expectations for critique packet, critique assessment, handoff packet, and post-write bundle scan surfaces |

---

# END OF DOCUMENT
