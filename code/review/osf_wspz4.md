VERDICT: PASS

# QA review: osf_wspz4 (NIRx NIRScout parent-child hyperscanning -> SNIRF), snapshot c23d9f42a1, tree of 2026-11-05T08:02Z

## Summary
The re-run fixes every P1/P2 point of the previous review (kept below): both dyad members (NIRx Subject1 and
Subject2 folders) are now converted, 40 recordings / 40 person-level subjects (20 dyads), task `problemsolving`,
trigger codes and the probeInfo.mat positions are described in Known gaps. Data are exact against an independent
parse of the staged .wl1/.wl2 + S-D-Mask, including a Subject2 set. Only P3 wording points remain.

## Findings

### P3-1 README "Participants" says the group column comes from "the source participants.tsv or the recording file headers"
- Evidence: README Participants paragraph, 2nd bullet; config `group_regex` takes the dyad number from the archive
  folder name (`MCARE_NN/`), not from a participants file or the hdr. The next bullet (config participants_note) states
  it correctly. participants.json `group` Description "Group as given in the source" is likewise vague.
- Fix (code, dataset_text): when the group comes from group_regex, say "from the source folder names"; optional
  sidecar_extra/participants description "Dyad number (source folder MCARE_NN)".

### P3-2 coordsystem.json description contradicts the Known gaps line
- Evidence: every `*_coordsystem.json` NIRSCoordinateSystemDescription says "The source file stores no optode
  positions", while README Known gaps (correctly) says positions exist in probeInfo.mat (NIRSite template) and were not
  converted. The recording files (.hdr/.wl) indeed hold none, so this is a wording scope issue.
- Fix (code or `coord_description`): "The NIRx recording files store no optode positions; template positions in the
  release probeInfo.mat files were not converted; coordinates are n/a."

### P3-3 "Original description" is cut mid-sentence
- README line 7 ends "... Data Analysis\" in". Fix: end the shortened text at a sentence boundary or add "(...)".

## Checks performed
- Packet (08:02:51, newer than gate_report 08:02:24), config `configs/osf_wspz4.json` in snapshot c23d9f42a1,
  convert.log / gate.log / gate_report / privacy.json, l7/codeB-E RESULT.tsv row.
- Gate: validator 0 errors (warnings only: recommended keys), roundtrip 40/40 data_exact/time_equal/mne_ok, events
  640 = 640 (16 per run), privacy 0 findings over 246 files, subjects 40 = subjects_expected 40.
- Independent parse (h5py/numpy, python -c): staged MCARE_01 Subject1 (hdr Subject=1) and Subject2 (hdr Subject=2):
  wl1/wl2 columns selected by S-D-Mask, pair-major/wavelength-minor, equal to SNIRF dataTimeSeries for sub-M01S1 and
  sub-M01S2 (12589 x 32 each); the two wl1 files differ (md5), so S2 is not a copy of S1. Stim groups 1,2,3,5,7.
- metaDataTags: MeasurementDate/Time `unknown`, SubjectID = BIDS label; no free text. grep of README/json/tsv for the
  source folder prefix and ISO dates: no hits. Label M<dyad>S<member> derives from plain folder numbers (no names).
- Subject grouping vs census/paper: 20 dyads x 2 members = 40; README states parent/child roles are not identified.
- dataset_description: Name, CC-BY-4.0, authors, OSF DOI + paper DOI, GeneratedBy, SourceDatasets present.

## Not covered
- Bytes of the staged nirx copies were not re-compared with rawData.zip members in this pass (previous review compared
  the archive contents for 3 dyads). Paper full text not re-read. MNE load check is the coordinator's (loadcheck).

--- previous review ---
VERDICT: FIX

# QA review: osf_wspz4 (NIRx NIRScout hyperscanning -> SNIRF, converter fb068e7744, no dataset config)

## Summary
A parent-child hyperscanning release (20 dyads, NIRScout, 760/850 nm, 7.8125 Hz). The 20 converted recordings are
exact: I parsed .wl1/.wl2 + S-D-Mask myself and they match the SNIRF files, and the events match the hdr marker table. But only the
`Subject1` folder of each dyad was converted. Every dyad folder in rawData.zip also has a `Subject2` folder with
its own full NIRx set (different signals, gains and dark noise; `Subject=2` in the hdr), so half the participants
(20 of 40 people) are missing. The BIDS subjects are also labelled as if each were a whole participant/dyad. Task label is `unknown`
although the release scripts and paper name the conditions.

## Findings

### P1-1 Second member of every dyad left out (20 recordings, 50% of participants)
- Evidence: rawData.zip has 500 members: `MCARE_NN/Subject1/*` (240) and `MCARE_NN/Subject2/*` (240), each with
  .hdr/.wl1/.wl2/.evt/.inf/.set/.tpl/_probeInfo.mat. Checked MCARE_01, _13, _24: Subject1 vs Subject2 .wl1/.wl2/.hdr
  differ (hdr differs in `Subject=`, gains, dark noise; .evt identical = shared triggers); the wl1 arrays are not
  equal. The release pipeline loads both (`MATLAB scripts/CARE_Pipeline.m:69-72` Subject1/ and Subject2/ ->
  data_raw.sub1 / data_raw.sub2). The census measure record (measure3/rec/osf_wspz4.json) lists only the 20
  Subject1 .wl1 files, and `select_recordings` (convert.py) uses only census records, so Subject2 never reaches the
  converter. Gate: subjects 20 = census 20, so the gate cannot see the gap.
- Fix (NEEDS_CODE): add the 20 Subject2 sets (re-measure the census record, or let NIRx selection take every .hdr/.wl1
  set in the archive, not only the census-listed one). Then name one BIDS subject per person, e.g. dyad + member
  (`sub-p001m1`, `sub-p001m2`, or two labels with a `dyad` column in participants.tsv), and add participants.tsv
  columns `dyad` and `dyad_member` (1/2 as in the hdr `Subject=`). Do not call member 1/2 "parent"/"child" unless the
  source says so (I did not find it stated in the hdr or scripts). Set subjects_expected 40 (config below).

### P2-1 Task label `unknown` although the conditions are documented
- Evidence: gate warning "task label unknown"; census tasks_src is a keyword guess, so the converter correctly refused
  it. The paper abstract quoted in the census says "cooperative versus individual problem-solving task", and
  `CARE_getTrl.m:31-39` gives marker column 1 = collaboration, column 2 = individual, 120 s each.
- Fix (config): `"task": "problemsolving"`; describe codes in known_gaps (below). Durations stay n/a in events.tsv
  (the 120 s comes from the analysis script, not the recording), stated as a script value.

### P2-2 README says no positions exist in the source, but probeInfo.mat holds template-head positions
- Evidence: README "Optode positions: The converted files carry no optode positions (none stored in the source
  files)", while the reader note says "positions (probeInfo.mat) not converted" and the census found NIRx probeInfo
  coords_s3/d3/c3 (NIRSite template head) in `MCARE_01_probeInfo.mat` / `MCARE_07_probeInfo.mat`. The two statements
  contradict each other.
- Fix: code (dataset_text.readme, dims == {0}): when the reader note mentions probeInfo.mat, say "positions exist in
  the source probeInfo.mat (NIRSite template head) and were not converted". Until then, a known_gaps line (config below).
  Optional NEEDS_CODE: read probeInfo coords_s3/d3 (stated as template/MNI-like by NIRSite) into optodes template_*.

### P2-3 Gate cannot detect reader errors (non-SNIRF path; same design issue as other converted formats)
- `compare()` checks the reader's Recording against the re-read file; `events_expected` for nirx is the reader's own
  count. README claims events were counted "independently in the source". Here my independent parse matched (see
  checks). Fix (NEEDS_CODE): independent wl/hdr parse for the event count, or reword the README sentence.

### P3-1 The 6 `.nirs` files are Homer2 toolbox sample/test data, not study data
- Evidence: all 6 sit in `MATLAB scripts/toolboxes.zip!homer2/PACKAGES/...` (SDgui sample_data, Test-Homer2). README
  lists `{'nirs': 6, 'nirx': 20}` as "fNIRS recording files found" without saying this. Fix: not_converted_note (below).

### P3-2 Processed data and scripts not mentioned explicitly
- Data/procData (preprocessed .mat, wtc.csv, rpa.csv) and analysis scripts stay at the source; covered generically
  by the "Other files" line. Optional note in config.

## Checks performed
- Read BRIEF + addenda, packet, snapshot fb068e7744 (read_nirx, convert.select_recordings/entities/Labeler,
  dataset_text, gate), census row (paper 10.3390/s21124075 confirmed, 20 dyads, children 5-6 y) and measure record.
- Listed rawData.zip (Subject1/Subject2 structure); compared Subject1 vs Subject2 files for 3 dyads.
- Independent parse for sub-p001 (MCARE_01) and sub-p020 (MCARE_24): wl1/wl2 (64 cols = S-D-Key) with S-D-Mask
  selecting 16 pairs, pair-major/wavelength-minor = SNIRF dataTimeSeries exactly; measurementList (src, det, wl)
  matches; time = n/7.8125 from 0. hdr Events sample/fs = events.tsv onsets (e.g. 971/7.8125 = 124.288); 16 per run,
  codes 1,2,3,5,7 (.evt bit pattern agrees).
- Gate: validator 0 errors, roundtrip 20/20, events 320/320, privacy 0 findings (1 forbidden token = folder prefix,
  replaced by p###). metaDataTags: SubjectID = label, date/time unknown (hdr Date/Time dropped), no free text.
- dataset_description: Name/Authors/License CC-BY-4.0 from DataCite, paper DOI confirmed, SourceDatasets OK.

## Not covered
- Which dyad member (Subject1/2) is parent vs child; paper full text not re-read. probeInfo.mat contents not parsed.
- NEMAR duplicate check (census mirror osf:dr84h is a preprint of the same work, not a separate dataset).

## NEEDS_CODE
1. Include NIRx sets not listed by the census (Subject2 folders) and support a per-person label from two path parts
   (dyad + member), e.g. a `subject_template` / multi-group subject_regex, plus `dyad`/`dyad_member` columns.
2. README positions sentence when probeInfo.mat exists (optionally convert probeInfo template coordinates).
3. Independent event count for converted formats, or reword the README "independently" sentence.

## PROPOSED_CONFIG
```json
{
  "formats": ["nirx"],
  "include_regex": "rawData\\.zip!MCARE_\\d+/Subject[12]/",
  "task": "problemsolving",
  "subjects_expected": 40,
  "subjects_evidence": "rawData.zip holds MCARE_NN/Subject1 and MCARE_NN/Subject2 NIRx sets for 20 dyads (hdr Subject=1/2, distinct signals); CARE_Pipeline.m loads both as sub1/sub2; paper: 20 dyads",
  "not_converted_note": "The 6 .nirs files in the release are Homer2 toolbox sample/test data inside MATLAB scripts/toolboxes.zip, not study recordings. Preprocessed data (Data/procData) and analysis scripts are not converted.",
  "known_gaps": [
    "each recording is one member of a parent-child dyad recorded in hyperscanning (NIRx Subject1/Subject2 folders); which member is the parent or the child is not stated in the recording files",
    "trigger codes: per the release script CARE_getTrl.m, marker 1 = collaboration and marker 2 = individual problem solving (analysed as 120 s blocks); codes 3, 5 and 7 are not documented in the release",
    "optode positions exist in the source NIRx probeInfo.mat files (NIRSite template head) and were not converted"
  ],
  "participants_note": [
    "Paper text on participants (scope as stated in the paper): \"We provide an example dataset of 20 dyads assessed during a cooperative versus individual problem-solving task\"",
    "Paper text on age (children only): \"The children were 5–6 years of age (M = 5 years; 3 months;\""
  ]
}
```
