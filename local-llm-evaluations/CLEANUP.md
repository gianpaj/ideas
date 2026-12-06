# Post-benchmark cleanup — 2026-12-06

At the user’s request, after the reports were committed and pushed, both tested
quantizations were deleted from the benchmark machine:

- UD-IQ2_XS backbone: 12,954,108,000 bytes.
- Shared PLE embedding shard: 11,520,258,240 bytes.
- UD-Q4_K_M backbone: 23,664,328,800 bytes.
- Q4’s symlink to the shared PLE was also removed.

Total unique model data deleted: **48,138,695,040 bytes (44.83 GiB)**.
Deletion freed approximately 48.14 GB of allocated disk space, rather than moving
weights to Trash. All reports, configurations, checksums, download ledgers and raw
benchmark evidence remain available. The reusable inference runtime is retained.
Reproduction now requires downloading the pinned model artifacts again; the
original experiment reports describe their historical retained-at-completion state.

No model server or evaluation process from either run remained at cleanup.
Ports 18081 and 18082 were closed, and GPU memory usage was 2 MiB. No unrelated
services or containers were stopped. This note supersedes model-retention statements
in the original reports without changing their measurements.
