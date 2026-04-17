# L3_LOG_EXTRACTION_PROTOCOL v1.0

## PURPOSE

Define a step-by-step, checkpoint-driven protocol for L3 to process large-volume test logs while preserving temporal ordering and repetition semantics.

Designed for:
- Tens of thousands of lines (post tool-level filtering)
- Degraded L3 capability scenarios
- Zero architectural inference requirement
- Frequent file write checkpoints to prevent context loss

---

# APPLICABILITY

Use this protocol when:

1. Test log exceeds 2000 lines (L1 cannot process directly).
2. Temporal ordering carries diagnostic value (no deduplication allowed).
3. Repetition frequency is a signal, not noise.
4. L3 must produce a compressed timeline report for L1 review.

---

# CONFIGURATION BLOCK

L1 or L2 must fill this block before handing to L3.

```
LOG_SOURCE: Governence/Feedback/MOBILE-GAMING_MMS_IME.log
LOG_TOTAL_LINES: 63381
CHUNK_SIZE: 600
OUTPUT_DIR: Governence/Feedback/extraction/

LOG_FORMAT_DESCRIPTION: >
  Each line follows: <SEQ_NUM>\t<TIMESTAMP_SEC>\t[<THREAD_ID>] MMS_IME: <MESSAGE>
  SEQ_NUM: zero-padded 8-digit global sequence number (from DebugView capture)
  TIMESTAMP_SEC: seconds since system boot (float, 8 decimal places)
  THREAD_ID: Windows thread ID (decimal)
  MESSAGE: free text, optionally prefixed with a [TAG] category bracket

LOG_LINE_EXAMPLE_NORMAL: >
  00000006  284.50067139  [40024] MMS_IME: ThreadMgrEventSink registered.

LOG_LINE_EXAMPLE_TAGGED: >
  00001201  302.91812134  [22644] MMS_IME: [SHAPE] After Join, bufLen=1

LOG_LINE_EXAMPLE_ERROR: >
  00000635  289.96926880  [44688] MMS_IME: [RES] EXCEPTION during creation: System.Runtime.InteropServices.COMException (0x887A0022)

LOG_LINE_EXAMPLE_DIAG: >
  00002738  303.02352905  [22644] MMS_IME: [BUG012-DIAG] NotifyFrameReady called. _hwnd=0x26091E, _windowVisible=False, _inErrorState=False

TAG_DISTRIBUTION: >
  [GSUB]          55520  (87.6% - font shaping lookups, HIGH VOLUME)
  [BUG013-DIAG]    1926  (rendering pipeline diagnostics)
  [SHAPE]          1570  (shaping engine events)
  [GPOS]           1413  (glyph positioning)
  [BUG012-DIAG]     929  (candidate window lifecycle diagnostics)
  [WNDPROC]         215  (window message processing)
  [FRONTEND-UI]      96  (UI state changes)
  [BACKEND]          82  (backend worker events)
  [RES]              43  (resource/COM operations)
  [FRONTEND-PAINT]   37  (paint/render events)
  [ERROR]             4  (explicit errors)
  [WARN]              1  (warnings)
  (untagged)       1545  (lifecycle events: Activate, OnSetFocus, LoadMappings, etc.)

NOISE_FILTER: >
  [GSUB] lines are font shaping lookup iterations.
  They are useful ONLY when analyzing shaping correctness or performance.
  For general behavioral analysis, [GSUB] lines can be summarized as:
    "[GSUB] <N> lookups processed in <timestamp_start>-<timestamp_end>"
  Do NOT copy individual [GSUB] lines into chunk summaries unless they contain ERROR or unexpected bufLen values.

FOCUS_AREAS:
  - 1. Exception/error occurrences ([ERROR], [WARN], [RES] EXCEPTION, HRESULT failures)
  - 2. Candidate window lifecycle ([BUG012-DIAG]: show/hide/create/destroy, _windowVisible, _inErrorState transitions)
  - 3. Rendering pipeline health ([BUG013-DIAG], [FRONTEND-PAINT], EndDraw failures)
  - 4. State snapshot flow ([BUG012-DIAG] EnqueueInput -> NotifyFrameReady -> Update_Candidates chain)
  - 5. Thread safety signals (same timestamp different thread IDs, interleaved operations)
  - 6. Abnormal repetition patterns (same event repeating in tight loop - potential recursion/spin)
  - 7. Focus/activation lifecycle (OnSetFocus, TextService.Activate, ClassFactory.CreateInstance - multi-instance behavior)
  - 8. Resource lifecycle (GCProtection, RegisterWindowClass/Unregistered class pairs)

TIMESTAMP_FIELD: Column 2, float seconds since boot (e.g. 302.91812134)
THREAD_ID_FIELD: Column 3, inside brackets (e.g. [22644])
SEVERITY_FIELD: Embedded in message as [TAG] - see TAG_DISTRIBUTION above
ESCALATION_KEYWORDS: "EXCEPTION", "_inErrorState=True", "FATAL", "CONTRACT", "INVARIANT", "AccessViolation", "StackOverflow", "OutOfMemory"
```

---

# EXECUTION PROTOCOL

## Phase A - Preparation

L3 executes these steps in order. Write result after each step.

### Step A1: Verify Input

```
Action: Confirm LOG_SOURCE file exists and is readable.
Write: Nothing. Print confirmation to console.
Stop if: File not found or not readable.
```

### Step A2: Count Lines

```
Action: Count total lines in LOG_SOURCE.
         Compare with LOG_TOTAL_LINES from configuration.
Write: Nothing. Print line count to console.
Stop if: Count differs significantly from expected (>10% deviation). Report to L1.
```

### Step A3: Calculate Chunks

```
Action: Divide LOG_TOTAL_LINES by CHUNK_SIZE.
         Record total chunk count.
         Record line ranges for each chunk:
           Chunk 001: line 1 - line CHUNK_SIZE
           Chunk 002: line (CHUNK_SIZE+1) - line (CHUNK_SIZE*2)
           ...
Write: OUTPUT_DIR/00_chunk_index.md
Format:
  TOTAL_LINES: <N>
  CHUNK_SIZE: <N>
  TOTAL_CHUNKS: <N>
  CHUNK_001: line 1 - <CHUNK_SIZE>
  CHUNK_002: line <CHUNK_SIZE+1> - <CHUNK_SIZE*2>
  ...
```

### Step A4: Create Output Directory Structure

```
Action: Create OUTPUT_DIR if not exists.
         Create OUTPUT_DIR/chunks/ subdirectory.
Write: Nothing. Print confirmation.
```

---

## Phase B - Chunk Processing Loop

**CRITICAL: Process chunks in strict sequential order. Do NOT skip chunks. Do NOT process out of order.**

**CRITICAL: Write checkpoint file IMMEDIATELY after processing each chunk, BEFORE reading the next chunk.**

For each chunk (001, 002, ..., N):

### Step B1: Read Chunk

```
Action: Read lines [START_LINE] to [END_LINE] of LOG_SOURCE.
         Do NOT read any other chunk.
         Do NOT refer to previous chunk content from memory - use checkpoint files if needed.
```

### Step B2: Extract Per-Chunk Summary

```
Action: Analyze the chunk content and produce a structured summary.
         Follow the PER-CHUNK EXTRACTION TEMPLATE below exactly.
         Do NOT add commentary, recommendations, or architectural observations.
         Facts only.
```

### Step B3: Write Checkpoint

```
Action: Write extraction result to file.
Write: OUTPUT_DIR/chunks/chunk_<NNN>.md
         where NNN is zero-padded chunk number (001, 002, 003...).
Verify: File written successfully before proceeding.
```

### Step B4: Progress Report

```
Action: Print to console:
         "Chunk NNN/TOTAL complete. Written to chunk_<NNN>.md"
Proceed to next chunk.
```

---

## Phase C - Merge

After ALL chunks are processed:

### Step C1: Verify All Checkpoints

```
Action: List all files in OUTPUT_DIR/chunks/.
         Confirm count matches TOTAL_CHUNKS.
         Confirm no gaps in numbering.
Write: Nothing. Print confirmation or report missing chunks.
Stop if: Any chunk file is missing. Report to L1.
```

### Step C2: Sequential Merge

```
Action: Read chunk files in order (001, 002, ..., N).
         For each chunk file, extract the structured fields.
         Concatenate into a single timeline.
         Do NOT reorder events.
         Do NOT deduplicate.
         Merge adjacent chunks' REPETITION entries if they span a chunk boundary
           (same pattern continues from end of chunk N into start of chunk N+1).
Write: OUTPUT_DIR/01_timeline_merged.md
Format: Follow MERGED TIMELINE TEMPLATE below.
```

### Step C3: Frequency Summary

```
Action: Read 01_timeline_merged.md.
         Count total occurrences of each unique event type across all chunks.
         Rank by frequency descending.
         For each event type, record:
           - Total count across all chunks
           - First occurrence (chunk + line)
           - Last occurrence (chunk + line)
           - Longest consecutive run (chunk + count)
Write: OUTPUT_DIR/02_frequency_summary.md
```

---

## Phase D - Final Report

### Step D1: Generate L1 Report

```
Action: Read 01_timeline_merged.md and 02_frequency_summary.md.
         Produce final compressed report.
         Follow FINAL REPORT TEMPLATE below.
         Maximum 200 lines.
         Facts only. No architectural inference. No recommendations.
Write: OUTPUT_DIR/03_final_report.md
```

### Step D2: Escalation Check

```
Action: Scan 03_final_report.md for any ESCALATION_KEYWORDS matches.
         If found, add ESCALATION section at end of report.
Write: Append to OUTPUT_DIR/03_final_report.md (if escalation found).
Print: "ESCALATION: YES - see report" or "ESCALATION: NONE"
```

---

# PER-CHUNK EXTRACTION TEMPLATE

L3 must produce exactly this structure for each chunk. No deviation.

```md
# CHUNK <NNN>
LINE_RANGE: <start> - <end>
TIMESTAMP_RANGE: <first timestamp> - <last timestamp> (or N/A)

## EVENTS (in temporal order)
- [line <N>] <EVENT_TYPE>: <one-line factual description>
- [line <N>] <EVENT_TYPE>: <one-line factual description>
...

## ERRORS
- [line <N>] <SEVERITY>: <error message, truncated to 200 chars>
- [line <N>] <SEVERITY>: <error message, truncated to 200 chars>
...
(or: NONE)

## REPETITION DETECTION
- <PATTERN_SIGNATURE>: repeated <N> times in lines <start>-<end>
  - First: [line <N>] <content>
  - Suggests: <loop|recursion|retry|expected> (pick one, factual only)
...
(or: NONE)

## STATE CHANGES
- [line <N>] <old_state> -> <new_state> (or N/A if not applicable)
...
(or: NONE)

## FOCUS AREA HITS
For each FOCUS_AREA from configuration:
- <FOCUS_AREA_NAME>: <count> occurrences
  - [line <N>] <brief content>
  - [line <N>] <brief content>
  (list up to 5 most significant, with line numbers)
...
(or: NONE for this focus area)

## CHUNK ANOMALY FLAG
- NORMAL | ABNORMAL_REPETITION | ERROR_CLUSTER | STATE_ANOMALY
```

---

# MERGED TIMELINE TEMPLATE

```md
# MERGED TIMELINE

TOTAL_LINES: <N>
TOTAL_CHUNKS: <N>
TIMESTAMP_RANGE: <first> - <last> (or N/A)
PROCESSING_DATE: <date>

## TIMELINE (sequential, all chunks merged)

### Phase: <group label if detectable, e.g. "Initialization", "Test Execution", "Teardown">
- [chunk <NNN>, line <N>] <EVENT_TYPE>: <description>
- [chunk <NNN>, line <N>] <EVENT_TYPE>: <description>
...

## CROSS-CHUNK REPETITION PATTERNS
- <PATTERN_SIGNATURE>: total <N> times across chunks <NNN>-<NNN>
  - Longest consecutive run: <N> times in chunk <NNN>
  - Assessment: <loop|recursion|retry|expected>
...

## ERROR TIMELINE
- [chunk <NNN>, line <N>] <SEVERITY>: <message>
- [chunk <NNN>, line <N>] <SEVERITY>: <message>
...

## ANOMALY SUMMARY
- Chunks flagged ABNORMAL_REPETITION: <list>
- Chunks flagged ERROR_CLUSTER: <list>
- Chunks flagged STATE_ANOMALY: <list>
```

---

# FINAL REPORT TEMPLATE

```md
# LOG ANALYSIS REPORT

SOURCE: <file path>
TOTAL_LINES: <N>
TIMESTAMP_RANGE: <first> - <last>
ANALYSIS_DATE: <date>

## 1. OVERALL STATUS
- Total events: <N>
- Total errors: <N>
- Total warnings: <N>
- Anomalous chunks: <N> / <TOTAL_CHUNKS>

## 2. TEST RESULTS (if applicable)
- Pass: <N>
- Fail: <N>
- Skip: <N>
- Failed test IDs: <list>

## 3. ERROR SUMMARY (by frequency)
| Rank | Error Signature | Count | First (chunk:line) | Last (chunk:line) |
|------|----------------|-------|---------------------|-------------------|
| 1 | ... | ... | ... | ... |
| 2 | ... | ... | ... | ... |
...

## 4. REPETITION ANOMALIES
| Pattern | Total Count | Longest Run | Location | Assessment |
|---------|-------------|-------------|----------|------------|
| ... | ... | ... | chunk NNN | loop/recursion/retry |
...

## 5. STATE TRANSITION SUMMARY
| Transition | Count | Normal? |
|-----------|-------|---------|
| A -> B | ... | YES/NO |
...

## 6. TEMPORAL ANOMALIES
- <description of any temporal ordering issues, gaps, or unexpected sequences>
(or: NONE DETECTED)

## 7. FOCUS AREA FINDINGS
For each configured FOCUS_AREA:
### <FOCUS_AREA_NAME>
- Total hits: <N>
- Key observations (factual, max 3 bullet points):
  - ...

## 8. ESCALATION
- HARD_INVARIANT risk detected: YES/NO
  - If YES: <keyword>, [chunk:line], <context>
- Contract drift detected: YES/NO
- Scope concern: YES/NO

## 9. RAW EVIDENCE POINTERS
For L1 targeted read if needed:
- <chunk_NNN.md, lines X-Y>: <reason this section may warrant raw read>
...
```

---

# CHECKPOINT RULES

1. NEVER process more than one chunk without writing a checkpoint file.
2. If context is running low, STOP at the current chunk boundary and write a progress marker:
   ```
   Write: OUTPUT_DIR/PROGRESS_MARKER.md
   Content: "LAST_COMPLETED_CHUNK: <NNN>"
   ```
   L3 can resume from PROGRESS_MARKER in a new session.
3. If an error occurs during chunk processing, write what was extracted so far and mark the chunk as PARTIAL:
   ```
   Write: OUTPUT_DIR/chunks/chunk_<NNN>_PARTIAL.md
   ```
4. Merge phase (Phase C) must not begin until all chunk files are verified present.

---

# L3 BEHAVIORAL CONSTRAINTS

During this protocol, L3 must:

1. Follow steps in exact order. No skipping. No reordering.
2. Write to file after every extraction. No batching.
3. Report facts only. No architectural inference. No redesign suggestions.
4. Truncate individual log lines to 200 characters maximum in output.
5. Not attempt to correlate findings with ARCH_STATE or invariants - that is L1 scope.
6. Not attempt to fix, patch, or suggest code changes based on log findings.
7. Stop and report if ESCALATION_KEYWORDS are detected - do not attempt resolution.

---

# RESUMABILITY

If L3 context is exhausted mid-processing:

1. Check OUTPUT_DIR/PROGRESS_MARKER.md for last completed chunk.
2. Check OUTPUT_DIR/chunks/ for existing checkpoint files.
3. Resume from the next unprocessed chunk.
4. Do NOT re-read already-processed chunks unless merge phase requires it.

New session instruction:

```
Resume LOG_EXTRACTION_PROTOCOL.
Configuration: <path to config>
Progress: Check OUTPUT_DIR/PROGRESS_MARKER.md
Resume from next unprocessed chunk.
```

---

# INTEGRATION WITH PIPELINE

This protocol is a sub-task within Phase 8 or post-Phase 8 evidence gathering.

Output consumption:
- `03_final_report.md` -> L1 for governance judgment
- `01_timeline_merged.md` -> L1 targeted read (only if escalation or HIGH risk)
- `chunks/*.md` -> raw evidence archive, not for L1 unless specifically requested

---

# END OF DOCUMENT
