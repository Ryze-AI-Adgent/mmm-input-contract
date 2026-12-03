<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-mmm-input-contract&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze MMM Input Contract</h1>

<p align="center">Check three local CSV files before preparing data for Meridian. The tool finds missing weekly media rows, duplicate keys, and inconsistent KPIs.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-mmm-input-contract&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze MMM Input Contract workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Check that every requested market and channel has data for each week | ✅ | ✅ |
| Identify missing or duplicate rows | ✅ | ✅ |
| Flag inconsistent KPIs and missing channel mappings before modeling | ✅ | ✅ |
| Review weekly spend in connected ad accounts before preparing model inputs | ❌ | ✅ |
| Compare weekly conversions from connected analytics with the local KPI data | ❌ | ✅ |
| Use delivery data from connected accounts to spot missing markets before collecting the final files | ❌ | ✅ |

The tool checks that your weekly model inputs are complete without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling connected ad data before you validate your inputs.

## Quick start

From the repository folder, run with Python 3.11 or later. No installation, account, or credentials are required.

~~~sh
python contract.py examples/calendar.csv examples/channel_map.csv examples/observations.csv --geos north south
~~~

~~~text
Coverage 16/16 expected geo-week-channel cells (2 geos, 4 weeks, 2 channels)
~~~

The example uses invented data. Coverage counts the distinct market, week, and channel combinations present in the requested grid. Check the exit code to confirm whether every validation passed.

## Input and errors

| Input | Exact header | Contract |
| --- | --- | --- |
| Calendar | `week` | Consecutive Monday dates in `YYYY-MM-DD` order |
| Channel map | `channel,model_channel` | Unique source and model channel names |
| Observations | `geo,week,channel,spend,exposure,kpi` | One row per geo, week, and channel. Use finite, nonnegative numbers and the same KPI value across channels in each geo and week. |
| Geography arguments | `--geos north south` | List of geography IDs to validate |

Use `examples/observations_missing.csv` as the observations file to see `MISSING_CELL south/2026-03-23/video`. Use `examples/observations_duplicate.csv` to see `DUPLICATE_CELL north/2026-03-02/search`. Using `examples/channel_map_unmapped.csv` as the map produces `UNMAPPED_CHANNEL channel=search`. Each example exits with code 1. The tool exits with code 0 when coverage is complete and all checks pass.

The check expects a row for each requested market, week, and channel, with one KPI value per market and week. Handle holidays, set lag periods, prepare control variables, and convert the data for Meridian separately. The CLI checks inputs only. It does not fit a model or calculate ROAS.

The [Meridian input-data documentation](https://developers.google.com/meridian/docs/advanced-modeling/input-data) describes the model's dimensions. See [NOTICE](NOTICE) for source details.

## Tests

~~~sh
python -B -m unittest discover -s tests -v
~~~

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Google Ads Claude Skills for Audits, Search Terms, Smart Bidding, Performance Max, and Budget Pacing](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills): Google Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for account audits, search terms, Smart Bidding, and Performance Max.
- [Ryze AI - Conversion Tracking Claude Skills for Google Ads, Meta Ads, and GA4](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills): Claude skills to audit conversion counts, reconcile order IDs and gate checkout tracking changes from exports.
- [Ryze AI - Google Ads + Meta Ads + GA4 - MCP Server](https://github.com/Ryze-AI-Adgent/ryze-google-ads-meta-ads-ga4-mcp-client-guides): Setup guides, example prompts, and a tool reference for using Google Ads, Meta Ads, and GA4 through the hosted [Ryze AI](https://www.get-ryze.ai/) MCP connector.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for attribution.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
