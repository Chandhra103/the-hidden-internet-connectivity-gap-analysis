# Connectivity analysis — supplied dataset

## Source and cleaning

The supplied worksheet contains **120 source rows** and 22 source columns. After conservative parsing, validation and duplicate-ID handling, **120 records** remain. 0 duplicate IDs and 0 rows with missing required keys were removed. No latency values were imputed.

## Observed results

- 10 districts appear in the records, across dates 2026-10-02 to 2026-10-14.
- Network availability is 91.7% of records (110 of 120).
- 29.2% of records report `Digital_Access_Issue = Yes` (35 of 120).
- Mean download speed including measured zeros: 14.98 Mbps. Mean upload: 3.19 Mbps. Mean observed latency, excluding 10 missing readings: 85.87 ms.
- Network categories: {'2G': np.int64(0), '3G': np.int64(12), '4G': np.int64(99), '5G': np.int64(0), 'No Signal': np.int64(9)}. There are no observed 2G or 5G records.
- Area types: {'Rural': np.int64(50), 'Semi-Urban': np.int64(60), 'Urban': np.int64(10)}.

## Interpretation limits

These are record-level descriptions. The source does not provide a sampling design or a statewide household denominator. `Estimated_Unconnected_Households` is not summed across repeated measurements because unique household identity is not present. A composite digital-gap index is not defined by the source and is not manufactured. District map features come from a legacy boundary layer; unmatched labels are disclosed separately.

## District summary

| District | Records | Availability % | Mean download Mbps | Access issue % |
|---|---:|---:|---:|---:|
| Adilabad | 20 | 85.0 | 8.15 | 50.0 |
| Khammam | 10 | 90.0 | 7.71 | 50.0 |
| Nizamabad | 20 | 95.0 | 12.88 | 40.0 |
| Medak | 10 | 60.0 | 5.77 | 40.0 |
| Mahabubnagar | 10 | 100.0 | 20.96 | 20.0 |
| Rangareddy | 10 | 100.0 | 18.24 | 20.0 |
| Sangareddy | 10 | 100.0 | 13.11 | 20.0 |
| Karimnagar | 10 | 90.0 | 18.58 | 10.0 |
| Warangal | 10 | 100.0 | 14.20 | 10.0 |
| Hyderabad | 10 | 100.0 | 39.19 | 0.0 |

Unmatched dataset districts in legacy map layer: Sangareddy.
