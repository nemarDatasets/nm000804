[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000804-blue)](https://doi.org/10.82901/nemar.nm000804)

# A Guide to Parent-Child fNIRS Hyperscanning Data Analysis

This raw BIDS-NIRS dataset contains simultaneous fNIRS recordings from 20 mother–child dyads solving problems together and individually. Each of the 40 participants has one continuous SNIRF recording.

## Source

Trinh Nguyen, Pascal Vrticka and Stefanie Hoehl released the data on OSF at https://osf.io/wspz4 (DOI [10.17605/osf.io/wspz4](https://doi.org/10.17605/osf.io/wspz4)). The source version is file version 1 of `Data/rawData/rawData.zip` (SHA-256 `46edb4a676c37c119469d71e7558990f85b283493880877514c298caed7c71f4`). The license is CC-BY-4.0, reproduced in `LICENSE`. Please cite the OSF release and the [methods article](https://doi.org/10.3390/s21124075).

## Conversion scope

The conversion covers both NIRx streams for all 20 dyads in the example archive. The larger study, processed data, toolbox examples, plots and upstream analysis packages are outside this release. The original archive and native NIRx headers are omitted, so their acquisition dates and workstation paths are absent from the recording tree. The intensity samples remain at the acquisition rate of 7.8125 Hz (7.81 Hz rounded).

## Participants and events

The `group` column in `participants.tsv` pairs the two participants in each dyad. The S1 and S2 suffixes distinguish recording streams without assigning mother or child roles. There are no separate sessions.

`task-problemsolving` covers both conditions. The OSF script `CARE_getTrl.m` uses code 1 for collaboration and code 2 for individual problem solving, with 120-second analysis windows. The 640 event rows preserve marker onsets. Codes 3, 5 and 7 retain their numeric values without a condition assignment.

## Acquisition

The sidecars retain the NIRx device label NIRScout 16x24. The paper describes a NIRScout 16-16 with 16 sources and 16 detectors shared across a dyad. Each participant has eight sources and eight detectors over bilateral dorsolateral prefrontal and temporoparietal areas. Each of the 16 source–detector pairs contributes two continuous-wave intensity measurements (760 and 850 nm), giving 32 rows in each channels table. Optode coordinates describe a template cap layout. Individual head positions were not digitized.

## Ethics

Nguyen et al. (2021), Institutional Review Board Statement

> The study was conducted according to the guidelines of the Declaration of Helsinki and approved by the Ethics Committee of the University of Leipzig (protocol code: amendment to protocol 138/18-ek; date of approval: 9 October 2018).

## Supporting files

The conversion scripts and historical checks are in `code/`. The template montage is in `derivatives/fnirs-montage/`. The quality report is in `derivatives/neuralreport/report.html`.
