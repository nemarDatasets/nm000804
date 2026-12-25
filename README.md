# A Guide to Parent-Child fNIRS Hyperscanning Data Analysis

The original source files (sourcedata/) are not part of this NEMAR copy: they were removed on 2026-12-25. Statements below about sourcedata/ describe earlier versions.

The H1 is the `dataset_description.json` `Name`, verbatim: **A Guide to Parent-Child fNIRS Hyperscanning Data Analysis**.

NEMAR BIDS-NIRS dataset, converted from OSF `10.17605/osf.io/wspz4` (Version 1). The deposit contains raw continuous-wave fNIRS recordings for parent-child dyads performing cooperative and individual problem solving.

## Dataset facts

- Subjects: 40. The subject IDs listed in `participants.tsv` span `sub-M01S1`–`sub-M24S2` (40 IDs total).
- Sessions: 0; there are no `ses-*` entities.
- Recordings: 40 SNIRF recordings, one per subject, all with task label `task-problemsolving`.
- Channels: 32 per recording, as specified by each `*_channels.tsv`.
- Sampling: 7.81 Hz (exact sidecar value 7.8125 Hz) for every recording, as specified by each `*_nirs.json`.
- Device: NIRx Medizintechnik GmbH NIRScout 16x24; wavelengths 760 nm and 850 nm.
- Signal: raw continuous-wave intensity preserved in SNIRF 1.1.
- License: CC-BY-4.0. See `LICENSE`.
- Dataset version: 1.0.22.

## Per-recording metadata

All 40 subjects listed in `participants.tsv` (spanning `sub-M01S1`–`sub-M24S2`) have exactly one `task-problemsolving` recording. Each recording's `*_channels.tsv` has exactly 32 data rows; its matching `*_nirs.json` reports `NIRSChannelCount: 32` and the exact `SamplingFrequency: 7.8125` Hz (7.81 Hz rounded to two decimals). There are no session directories.

## Source, derivatives, and code

- `sourcedata/` contains the pinned source-release manifest, screening record, source license notes, and associated paper text.
- `derivatives/fnirs-montage/` contains montage derivative metadata and optode tables.
- `derivatives/neuralreport/` contains the quality-control report.
- `code/` contains conversion, processing, QC, review, and paper-match materials.
- `participants.tsv` and `participants.json` describe the 40 subjects.
- `CHANGES` records repository changes using tab-separated version/date headers.

## Directory layout

The layout below lists every repository root item and uses patterns only for the repeated, validated subject trees. Git's internal `.git/` directory is excluded.

### Root

The root files are `.bidsignore`, `.gitattributes`, `.gitignore`, `CHANGES`, `LICENSE`, `README.md`, `dataset_description.json`, `participants.json`, `participants.tsv`, and `task-problemsolving_events.json`. The root directories are `.github/`, `.nemar/`, `code/`, `derivatives/`, `sourcedata/`, and the 40 subject directories named by their `sub-M..S..` identifiers.

### Raw recordings

Each of the 40 subjects listed in `participants.tsv` has one subject-specific `nirs/` directory; for example, `sub-M01S1/nirs/` contains:

```text
sub-M01S1/nirs/sub-M01S1_coordsystem.json
sub-M01S1/nirs/sub-M01S1_optodes.tsv
sub-M01S1/nirs/sub-M01S1_task-problemsolving_channels.tsv
sub-M01S1/nirs/sub-M01S1_task-problemsolving_events.tsv
sub-M01S1/nirs/sub-M01S1_task-problemsolving_nirs.json
sub-M01S1/nirs/sub-M01S1_task-problemsolving_nirs.snirf
```

### Derivatives

`derivatives/fnirs-montage/` contains the exact root files `README.md`, `dataset_description.json`, `montage_recordings.tsv`, and `montages.tsv`, plus `montages/` and one subject-specific `nirs/` directory per subject. `montages/` contains `channels.json`, `m0146e8b48445a619_channels.tsv`, and `m0146e8b48445a619_optodes.tsv`. The `sub-M01S1` derivative directory contains:

```text
derivatives/fnirs-montage/sub-M01S1/nirs/sub-M01S1_space-fsaverage_coordsystem.json
derivatives/fnirs-montage/sub-M01S1/nirs/sub-M01S1_space-fsaverage_optodes.tsv
```

`derivatives/neuralreport/` contains exactly `README.md`, `dataset_description.json`, `report.html`, and `summary.json`.

### Source data

`sourcedata/` contains `LICENCE-source.txt`, `README`, `osf_wspz4/EXCLUDED.tsv`, `osf_wspz4/MANIFEST.tsv`, `paper/10.3390_s21124075.txt`, and `paper/LICENSE.txt`.

### Code

`code/` contains `README`, `summary.json`, and the directories `conversion/`, `paper_match/`, `pipeline/`, `processing/`, `qc/`, `review/`, and `track2/`.
