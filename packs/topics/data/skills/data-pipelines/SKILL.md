---
name: data-pipelines
description: How to build reports and data flows people can trust: sources, daily loads, corrections, definitions, tests and personal data. Use for reporting, data warehouses, ETL and business numbers.
---

# Reports and data pipelines

## First the questions

Which decisions, who reads, how fresh (day, hour, minute: each step costs more), how exact? Write each number as a definition, approved by the user: "Revenue = paid orders without tax, minus refunds, by payment date, Europe/Berlin".

## Size of the solution

| Situation | Enough |
|---|---|
| One database, few reports | Views or prepared tables, on a read copy |
| Several sources, daily | A warehouse (Postgres, BigQuery, Snowflake, ClickHouse, DuckDB for small) with dbt |
| Many sources | A loading tool (Airbyte, Fivetran) instead of own code for each |
| Seconds | Streams. Only if somebody really acts within seconds |

Heavy reports never run on the live database during the day.

## Build

1. **Raw:** saved as it came, with load time. Never changed. Everything else can be made again from it.
2. **Clean:** types, names, no duplicates, time zone.
3. **Ready:** tables by business words, one row means one thing. Write what.

- Load what changed, by update time **with overlap**, because late rows come. Deleted rows need a mark or a full comparison.
- Each run for a day replaces that day. Twice gives the same result.
- History: did the customer live in Berlin **then**? Keep valid from and to, where it matters.
- Changed columns at the source stop the load with a clear message, not with empty numbers.

## Tests in each run

Keys unique, nothing missing, allowed values, number of rows near normal, sum equals the source, data is fresh. A failed test stops the new table and tells somebody. The report shows "as of".

## Personal data

Only what is needed. Hash or remove names. Rights by role. Deletion requests must reach here too, also raw data and exports. Test systems get invented data.

## Cost

By scanned data: partitions by day, only needed columns, limits and alarm. One forgotten dashboard that renews each minute can be the largest cost.

## Check

Compare three numbers by hand with the source. Run a day twice. A late row, a deleted row, a change of clocks, an empty source.
