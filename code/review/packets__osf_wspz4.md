# Review packet: osf_wspz4

- cid: osf:wspz4 | family: homer_nirs | census format: nirs; nirx | device: NIRx | licence: CC-BY-4.0 | census hours 8.77 | census participants 20
- BIDS tree: <PATH_TO_DATA>
- converter snapshot: <PATH_TO_DATA> (commit c23d9f42a1)
- dataset config: <PATH_TO_DATA>

## Gate report
```json
{
 "id": "osf_wspz4",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 1121,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 760,
   "warning:JSON_KEY_RECOMMENDED": 361
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 40,
  "ok": 40,
  "data_exact": 40,
  "n_times_ok": 40,
  "time_equal": 40,
  "mne_ok": 40
 },
 "events": {
  "expected": 640,
  "tsv": 640,
  "src_stim_rows": 640,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 246,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 246,
 "bytes": 134518484,
 "subjects": 40,
 "hours": 17.543,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format nirx; formats seen {'nirx': 20, 'duplicates_by_fingerprint': 0, 'added_from_listing': 20, 'listing_copies': 0}; selected 40; ok 40; fail 0; subjects 40 (census measured 20); hours 17.543; subject rules {'regex': 40}
- errors: 0
- first and last recordings (of 40):
  - {"bids": "sub-M01S1/nirs/sub-M01S1_task-problemsolving_nirs.snirf", "n_times_src": 12589, "n_times_out": 12589, "n_ch_src": 32, "data_exact": true, "time_equal": true, "events_src": 16, "events_tsv": 16, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1611.39, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 32}}
  - {"bids": "sub-M01S2/nirs/sub-M01S2_task-problemsolving_nirs.snirf", "n_times_src": 12589, "n_times_out": 12589, "n_ch_src": 32, "data_exact": true, "time_equal": true, "events_src": 16, "events_tsv": 16, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1611.39, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 32}}
  - {"bids": "sub-M02S1/nirs/sub-M02S1_task-problemsolving_nirs.snirf", "n_times_src": 12105, "n_times_out": 12105, "n_ch_src": 32, "data_exact": true, "time_equal": true, "events_src": 16, "events_tsv": 16, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1549.44, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 32}}
  - {"bids": "sub-M24S1/nirs/sub-M24S1_task-problemsolving_nirs.snirf", "n_times_src": 13767, "n_times_out": 13767, "n_ch_src": 32, "data_exact": true, "time_equal": true, "events_src": 16, "events_tsv": 16, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1762.18, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 32}}
  - {"bids": "sub-M24S2/nirs/sub-M24S2_task-problemsolving_nirs.snirf", "n_times_src": 13767, "n_times_out": 13767, "n_ch_src": 32, "data_exact": true, "time_equal": true, "events_src": 16, "events_tsv": 16, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 1762.18, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 32}}
- aggregates over recordings: {'data_exact': 40, 'time_equal': 40, 'mne_ok': 40, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 40, 'events_from_reader_stim': 40}

## Tree (top level + first subject; tree total 246 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-M01S1
- sub-M01S2
- sub-M02S1
- sub-M02S2
- sub-M04S1
- sub-M04S2
- sub-M05S1
- sub-M05S2
- sub-M06S1
- sub-M06S2
- sub-M07S1
- sub-M07S2
- sub-M08S1
- sub-M08S2
- sub-M09S1
- sub-M09S2
- sub-M10S1
- sub-M10S2
- sub-M11S1
- sub-M11S2

## dataset_description.json
```
{
  "Name": "A Guide to Parent-Child fNIRS Hyperscanning Data Analysis",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Trinh Nguyen",
    "Pascal Vrticka",
    "Stefanie Hoehl"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.17605/osf.io/wspz4",
    "https://osf.io/wspz4",
    "https://doi.org/10.3390/s21124075"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "c23d9f42a1",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.17605/osf.io/wspz4",
      "URL": "https://osf.io/wspz4"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.3390/s21124075)."
}

```
## participants.tsv
```
participant_id	group
sub-M01S1	01
sub-M01S2	01
sub-M02S1	02
sub-M02S2	02
sub-M04S1	04
sub-M04S2	04
sub-M05S1	05
sub-M05S2	05
sub-M06S1	06
sub-M06S2	06
sub-M07S1	07
sub-M07S2	07
sub-M08S1	08
sub-M08S2	08
sub-M09S1	09
sub-M09S2	09
sub-M10S1	10
sub-M10S2	10
sub-M11S1	11
sub-M11S2	11
sub-M13S1	13
sub-M13S2	13
sub-M14S1	14
sub-M14S2	14
sub-M15S1	15
sub-M15S2	15
sub-M16S1	16
sub-M16S2	16
sub-M17S1	17
sub-M17S2	17
sub-M18S1	18
sub-M18S2	18
sub-M20S1	20
sub-M20S2	20
sub-M22S1	22
sub-M22S2	22
sub-M23S1	23
sub-M23S2	23
sub-M24S1	24
sub-M24S2	24

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "group": {
    "Description": "Group as given in the source"
  }
}

```
## README
```
# A Guide to Parent-Child fNIRS Hyperscanning Data Analysis

NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF).

## Original description (repository metadata, shortened)

Online repository for data and scripts for methods article "A guide to Parent-Child fNIRS Hyperscanning Data Analysis" in

## Source

- Repository: osf (osf:wspz4)
- Dataset DOI: https://doi.org/10.17605/osf.io/wspz4
- URL: https://osf.io/wspz4
- Creators (repository metadata): Trinh Nguyen; Pascal Vrticka; Stefanie Hoehl
- Publication year: 2021
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.3390/s21124075 (A Guide to Parent-Child fNIRS Hyperscanning Data Processing and Analysis) [paper link (confirmed, reverse;title)]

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
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: NIRx export: events from hdr; positions (probeInfo.mat) not converted.

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (a) MNI / template 3D.

## Events

- 640 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- Condition labels found by the census (in the release files; not necessarily in events.tsv): 1; 2; 3; 5; 7.

## Known gaps

- each recording is one member of a parent-child dyad recorded in hyperscanning (NIRx Subject1/Subject2 folders); which member is the parent or the child is not stated in the recording files.
- trigger codes: per the release script CARE_getTrl.m, marker 1 = collaboration and marker 2 = individual problem solving (analysed as 120 s blocks); codes 3, 5 and 7 are not documented in the release.
- optode positions exist in the source NIRx probeInfo.mat files (NIRSite template head) and were not converted.


```
## sample sub-M01S1/nirs/sub-M01S1_task-problemsolving_nirs.json
```
{
  "TaskName": "problemsolving",
  "SamplingFrequency": 7.8125,
  "NIRSChannelCount": 32,
  "NIRSSourceOptodeCount": 8,
  "NIRSDetectorOptodeCount": 8,
  "RecordingDuration": 1611.39,
  "RecordingType": "continuous",
  "Manufacturer": "NIRx Medizintechnik GmbH",
  "ManufacturersModelName": "NIRScout 16x24"
}

```
## sample sub-M01S1/nirs/sub-M01S1_task-problemsolving_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 760	NIRSCWAMPLITUDE	S1	D1	760.0	n/a	good
S1_D1 850	NIRSCWAMPLITUDE	S1	D1	850.0	n/a	good
S1_D2 760	NIRSCWAMPLITUDE	S1	D2	760.0	n/a	good
S1_D2 850	NIRSCWAMPLITUDE	S1	D2	850.0	n/a	good
S2_D1 760	NIRSCWAMPLITUDE	S2	D1	760.0	n/a	good
S2_D1 850	NIRSCWAMPLITUDE	S2	D1	850.0	n/a	good
S2_D2 760	NIRSCWAMPLITUDE	S2	D2	760.0	n/a	good
S2_D2 850	NIRSCWAMPLITUDE	S2	D2	850.0	n/a	good
S3_D3 760	NIRSCWAMPLITUDE	S3	D3	760.0	n/a	good
S3_D3 850	NIRSCWAMPLITUDE	S3	D3	850.0	n/a	good
S3_D4 760	NIRSCWAMPLITUDE	S3	D4	760.0	n/a	good
S3_D4 850	NIRSCWAMPLITUDE	S3	D4	850.0	n/a	good
S4_D3 760	NIRSCWAMPLITUDE	S4	D3	760.0	n/a	good
S4_D3 850	NIRSCWAMPLITUDE	S4	D3	850.0	n/a	good
S4_D4 760	NIRSCWAMPLITUDE	S4	D4	760.0	n/a	good
S4_D4 850	NIRSCWAMPLITUDE	S4	D4	850.0	n/a	good
S5_D5 760	NIRSCWAMPLITUDE	S5	D5	760.0	n/a	good
S5_D5 850	NIRSCWAMPLITUDE	S5	D5	850.0	n/a	good
S5_D6 760	NIRSCWAMPLITUDE	S5	D6	760.0	n/a	good
S5_D6 850	NIRSCWAMPLITUDE	S5	D6	850.0	n/a	good
S6_D5 760	NIRSCWAMPLITUDE	S6	D5	760.0	n/a	good
S6_D5 850	NIRSCWAMPLITUDE	S6	D5	850.0	n/a	good
S6_D6 760	NIRSCWAMPLITUDE	S6	D6	760.0	n/a	good
S6_D6 850	NIRSCWAMPLITUDE	S6	D6	850.0	n/a	good
S7_D7 760	NIRSCWAMPLITUDE	S7	D7	760.0	n/a	good
S7_D7 850	NIRSCWAMPLITUDE	S7	D7	850.0	n/a	good
S7_D8 760	NIRSCWAMPLITUDE	S7	D8	760.0	n/a	good
S7_D8 850	NIRSCWAMPLITUDE	S7	D8	850.0	n/a	good
S8_D7 760	NIRSCWAMPLITUDE	S8	D7	760.0	n/a	good
S8_D7 850	NIRSCWAMPLITUDE	S8	D7	850.0	n/a	good
S8_D8 760	NIRSCWAMPLITUDE	S8	D8	
```
## sample sub-M01S1/nirs/sub-M01S1_task-problemsolving_events.tsv
```
onset	duration	trial_type	value
124.288	n/a	1	1.0
243.584	n/a	5	1.0
279.424	n/a	3	1.0
358.656	n/a	5	1.0
495.872	n/a	2	1.0
615.168	n/a	5	1.0
659.072	n/a	3	1.0
738.304	n/a	5	1.0
768.0	n/a	1	1.0
887.296	n/a	5	1.0
932.48	n/a	3	1.0
1011.712	n/a	5	1.0
1083.264	n/a	2	1.0
1202.56	n/a	5	1.0
1301.12	n/a	7	1.0
1600.384	n/a	5	1.0

```
## sample sub-M01S1/nirs/sub-M01S1_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a
D3	detector	n/a	n/a	n/a	n/a	n/a	n/a
D4	detector	n/a	n/a	n/a	n/a	n/a	n/a
D5	detector	n/a	n/a	n/a	n/a	n/a	n/a
D6	detector	n/a	n/a	n/a	n/a	n/a	n/a
D7	detector	n/a	n/a	n/a	n/a	n/a	n/a
D8	detector	n/a	n/a	n/a	n/a	n/a	n/a

```
## sample sub-M01S1/nirs/sub-M01S1_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
