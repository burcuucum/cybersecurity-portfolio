# Can one group of failures trigger two alerts?

I ran [this KQL test](validate.kql) in Azure Data Explorer on 24 December 2026. All seven scenarios matched the [offline reference](comparison.txt). The most useful check was the second successful sign-in. Counting failures in a rolling window alone could flag both successes. I used the last success as a cut-off so that the same five failures produced one alert.

## Azure Data Explorer results

![Azure Data Explorer results for seven synthetic scenarios, all passed](adx-results.jpg)

I ran the query in a live Azure Data Explorer database using synthetic events defined in KQL. The screenshot shows the original results grid, cropped to exclude the account and connection details.

| Scenario | Expected | Observed | What changed |
|---|---:|---:|---|
| baseline | 1 | 1 | Five distinct failures followed by a success |
| repeat | 1 | 1 | Another success with no new failures |
| reset | 0 | 0 | A success split the failures into two groups |
| duplicate | 0 | 0 | One of five rows repeated an earlier event |
| other_code | 0 | 0 | One failure had a different result code |
| other_ip | 0 | 0 | The success came from another source |
| boundary | 0 | 0 | The success fell exactly at the excluded start of the window |

The two matching alerts belong to separate test cases. These counts cannot establish accuracy on real sign-ins.

## How to repeat the check

Run the entire query in Azure Data Explorer. It builds a temporary dataset in the query itself. Each scenario represents one account. A and B stand for two sources. The query considers successes after minute 10 up to and including minute 15. It counts distinct matching failures in the preceding ten minutes, excluding any at or before the previous success.

I transcribed [the seven result rows](adx-results.csv) from the Azure grid. From the repository root, run the following to check them against the existing Python reference.

```sh
python3 cloud/compare.py cloud-identity-monitoring/case-study/reports/sequence-verification.json
```

The comparison checks counts by scenario. The test uses synthetic data and a simplified schema. It does not validate the separate SigninLogs query, cross-account matching, ingestion delays or a scheduled rule. I did not use Microsoft Sentinel.
