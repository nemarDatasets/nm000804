# A Guide to Parent-Child fNIRS Hyperscanning Data Analysis

In short: fNIRS hyperscanning during cooperative and individual problem solving in mother-child dyads (Nguyen et al. 2021).

[![Paper DOI](https://img.shields.io/badge/Paper%20DOI-10.3390%2Fs21124075-blue)](https://doi.org/10.3390/s21124075)

NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). Please cite the original release.

## Original description (repository metadata, shortened)

Online repository for data and scripts for methods article "A guide to Parent-Child fNIRS Hyperscanning Data Analysis" in


## Citation and contact

Trinh Nguyen, Pascal Vrticka, Stefanie Hoehl. "A Guide to Parent-Child fNIRS Hyperscanning Data Analysis". https://osf.io/wspz4. This deposit is a BIDS-NIRS (SNIRF 1.1) conversion of the raw continuous-wave fNIRS recordings from that release, preserving the original sample values, sampling rates, channel lists, and event markers.

## Source

- Repository: osf (osf:wspz4)
- Dataset DOI: https://doi.org/10.17605/osf.io/wspz4 (Version 1) (Version 1)
- URL: https://osf.io/wspz4
- Creators (repository metadata): Trinh Nguyen; Pascal Vrticka; Stefanie Hoehl
- Publication year: 2021
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.3390/s21124075 (A Guide to Parent-Child fNIRS Hyperscanning Data Processing and Analysis) [paper link (confirmed, reverse;title)]


## Licence and ethics status (2026-12-01)

- Licence recorded for this deposit: CC-BY-4.0 (matching the Creative Commons Attribution 4.0 International licence of the pinned upstream release).
- Ethics approvals recorded in dataset_description.json: The study was conducted according to the guidelines of the Declaration of Helsinki and approved by the Ethics Committee of the University of Leipzig (protocol code: amendment to protocol 138/18-ek; date of approval: 9 October 2018).


## At a glance

- 40 participant(s); 40 SNIRF recording(s); task(s): problemsolving; device (sidecar): NIRx Medizintechnik GmbH NIRScout 16x24; sampling 7.8125 Hz (raw continuous-wave intensity preserved in SNIRF 1.1; details in Conversion below).

## Contents of this copy

- Recordings converted: 40 of 40 selected (nirx files in the release); subjects: 40; total duration: 17.543 h.
- fNIRS recording files found by the census, by format: {'nirx': 20, 'added_from_listing': 20}. Only the nirx files were converted.
- 20 nirx files missing from the census inventory (same name and size as another file but different content) were found in the archive listing and converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'m': 4982, 'mat': 257, 'png': 237, 'c': 115, 'mexa64': 85, 'mexmaci64': 85, 'mexw64': 79, 'mexw32': 74, '': 48, 'tex': 40, 'nii': 37, 'mesh': 35, 'p': 35, 'fig': 32, 'h': 23, 'pdf': 18, 'lut': 13, 'sfp': 13, 'exe': 8, 'bat': 7, 'sh': 7, 'jpg': 7, 'html': 7, 'mexglx': 6, 'mexmaci': 6, 'nirs': 6, 'gii': 6, 'sd': 5, 'man': 5}. They stay available from the source repository.
- The 6 .nirs files in the release are Homer2 toolbox sample/test data inside MATLAB scripts/toolboxes.zip, not study recordings. Preprocessed data (Data/procData) and analysis scripts are not converted.
- Tasks (BIDS task labels): problemsolving.
- Device (census): NIRx.
- Wavelengths (census, nm): 760; 850.
- Signal type (census): raw CW intensity (Homer .nirs d); raw CW intensity (NIRx .wl1/.wl2).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 1280}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 40 converted subjects. Columns group come from the source participants.tsv or the recording file headers (40 subjects).
- Paper text on participants (scope as stated in the paper): "We provide an example dataset of 20 dyads assessed during a cooperative versus individual problem-solving task"
- Paper text on age (children only): "The children were 5–6 years of age (M = 5 years; 3 months;"
- Labels are M<dyad>S<member>: dyad number and NIRx Subject folder (1 or 2) of the release; the group column is the dyad number.

## Conversion

- NIRx exports (.hdr + .wl1/.wl2) were written to SNIRF 1.1: channels are the S-D-Mask pairs in S-D-Key order, time = sample index / SamplingRate, events from the header marker table (or .evt file); durations are n/a.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 40 of 40 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Notes from the readers: NIRx export: events from hdr; positions taken from probeInfo.mat (see Optode positions).

## Optode positions

- The recording files now carry 3D optode positions (SNIRF probe/sourcePos3D and detectorPos3D, millimetres) and optodes.tsv lists the same coordinates.
- Source: the NIRStar `*_probeInfo.mat` files of the release (next to the recordings in Data/rawData/rawData.zip, MCARE_*/Subject*/MCARE_*_probeInfo.mat; fields probeInfo.probes.coords_s3 and coords_d3; the files do not name the head model). All 20 probeInfo files of the release hold the same optode coordinates (8 sources, 8 detectors), so one layout is used for every recording.
- These are template positions of the cap layout on a standard head model written by the acquisition software. They were not digitised per participant. The probeInfo files carry no unit field; the values are centimetres (the convention of this NIRx format, as read by MNE-Python's NIRx reader, and the only reading under which the distances match the nominal values of the NIRStar headers) and are written here in millimetres. coordsystem.json says Other because the files do not state the exact template variant or coordinate frame.
- Source-detector distances computed from these positions: 26.6-42.8 mm for the regular channels (the NIRStar headers give nominal 30 mm).
- The 2D layout coordinates of probeInfo (coords_s2/coords_d2, unitless drawing coordinates) are not converted.

## Events

- 640 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Condition labels found by the census (in the release files; not necessarily in events.tsv): 1; 2; 3; 5; 7.

## Known gaps

- each recording is one member of a parent-child dyad recorded in hyperscanning (NIRx Subject1/Subject2 folders); which member is the parent or the child is not stated in the recording files.
- trigger codes: per the release script CARE_getTrl.m, marker 1 = collaboration and marker 2 = individual problem solving (analysed as 120 s blocks); codes 3, 5 and 7 are not documented in the release.
- optode positions of the source NIRx probeInfo.mat files were added on 2026-11-28 (see Optode positions).

## Source data, code and quality checks (version 1.0.2)

- sourcedata/osf_wspz4/: upstream release manifest (`MANIFEST.tsv`) and screening log (`EXCLUDED.tsv`); the redundant upstream raw archive, processed `.mat` files, figure TIFFs, analysis scripts, and `subject_map.tsv` are omitted (available at https://doi.org/10.17605/osf.io/wspz4; see `sourcedata/README`).
- derivatives/neuralreport/: 4-file NeuralReport quality-control summary (`dataset_description.json`, `README.md`, `summary.json`, `report.html`).
- code/: the conversion code and inputs used for this copy, run.sh to reproduce it from sourcedata/, review and gate reports.
- code/processing/: one-command fNIRS processing (`python code/processing/fnirs_pipeline.py --config code/processing/config.py`), see code/processing/README.
- code/qc/: unit check OK; channel layout CONSISTENT, 3 outlier recordings.

## Paper and verification

- Paper: Trinh Nguyen (first author) (2021). A Guide to Parent-Child fNIRS Hyperscanning Data Processing and Analysis. Sensors. https://doi.org/10.3390/s21124075
- Association with this dataset: confirmed (data statement: OSF wspz4 record titled after the guide; the paper provides the example dataset / deposit ReferencesAndLinks doi:10.17605/osf.io/wspz4 and doi:1 [...]; N: 20 mother-preschool child dyads (40 people) / deposit 40 sub-* folders (20 groups of 2); task: cooperative versus individual problem solving / deposit TaskName problemsolving; device: NIRScout 16-16 shared by two interactants, 760/850, 7.81 Hz, 16 channels / deposit NIRScout 16x24, 8 src, 8 det, 16 pairs per person, 7.8125 Hz, 760/850; authors: Nguyen T., Hoehl S., Vrticka P. (Sensors 2021) / deposit Authors: Trinh Nguyen; Pascal Vrticka; Stefanie Hoehl).
- Checked against this deposit at commit 643dbd596a19 (match in code/paper_match/match.json; every fact with deposit value, paper value, verdict, quote and source/page in code/paper_match/MATCH.md).
- Agrees (5): device.make (NIRx); device.wavelengths_nm (760, 850); device.sampling_rate_hz (7.81); placement.n_channels (16); participants.n (40).
- Filled in from the paper (1): NIRSPlacementScheme = montage relative to the 10-20 system, over bilateral dorsolateral prefrontal cortex, bilateral temporo-parietal junction [...] in *_nirs.json (40 files) (doi:10.3390/s21124075, page 4, paragraph 19; note: 10-20 landmarks shown on the optode map (Figure 1B); no anchor named in the text; rule: descriptive).
- Stated by the paper, not in the BIDS metadata of this deposit (documented in MATCH.md, not written into data or participant files) (8): placement.regions (bilateral dorsolateral prefrontal cortex, bilateral temporo-parietal junction); placement.holder (standardized EEG caps aligned to nasion and inion); placement.digitized (no); participants.age_mean (mothers_years: 37.2; children_months: 63); participants.age_sd (mothers_years: 3.51; children_months: 1.5); participants.age_range (children_years: 5, 6); participants.age_unit (years (mothers); years and months (children)); participants.population (adults (mothers), children (preschool, 5-6 years)).
- Disagrees (3): device.model: deposit NIRScout 16x24, paper NIRScout 16-16; placement.n_sources: deposit 8, paper 16; placement.n_detectors: deposit 8, paper 16. The data were kept; see Known issues.
- Ethics: "The study was conducted according to the guidelines of the Declaration of Helsinki and approved by the Ethics Committee of the University of Leipzig (protocol code: amendment to protocol 138/18-ek; date of approval: 9 October 2018)." (doi:10.3390/s21124075, Institutional Review Board Statement).

## Known issues

- Paper/report check, device.model: the paper states NIRScout 16-16 (doi:10.3390/s21124075, page 4, paragraph 19); the deposited data show NIRScout 16x24. The data were kept as released (raw data are the reference).
- Paper/report check, placement.n_sources: the paper states 16 (doi:10.3390/s21124075, page 4, paragraph 19); the deposited data show 8 (match note: 16 sources per system, divided between the two members of a dyad). The data were kept as released (raw data are the reference).
- Paper/report check, placement.n_detectors: the paper states 16 (doi:10.3390/s21124075, page 4, paragraph 19); the deposited data show 8 (match note: 16 detectors per system, divided between the two members of a dyad). The data were kept as released (raw data are the reference).

## Identifier-screen and scope note

All 40 converted BIDS SNIRF recordings (`sub-M*S*/nirs/*_nirs.snirf`) store `MeasurementDate="unknown"` and relative paths only. Redundant upstream source archives (`rawData.zip`), preprocessed MATLAB `.mat` outputs, figure `.tif` images, `omitted historical file (sourcedata subject_map.tsv)`, and upstream `MATLAB scripts/*.m` (which contained hard-coded author workstation paths) are omitted from this BIDS repository and remain available from the pinned OSF release (https://doi.org/10.17605/osf.io/wspz4).


## Directory layout

- `sub-M01S1/` .. `sub-M24S2/` (`40` subjects): BIDS subject directories holding SNIRF recording files, sidecar JSONs, channels, events, and optode tables.
- `participants.tsv`, `participants.json`: Participant metadata for all `40` subjects.
- `derivatives/neuralreport/`: 4-file NeuralReport QC summary.
- `dataset_description.json`, `CHANGES`, `LICENSE`, `README.md`: Root BIDS metadata.
