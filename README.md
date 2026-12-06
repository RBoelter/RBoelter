Backend and infrastructure work, mostly behind closed doors.

What is public here are plugins for [Open Journal Systems](https://pkp.sfu.ca/software/ojs/)
and its siblings OMP and OPS, the open-source software that many scholarly journals and
university presses run on.

<!-- plugins:start -->
| Plugin | What it does | For | 3.1 | 3.2 | 3.3 | 3.4 | 3.5 | Latest |
| :-- | :-- | :-- | :-: | :-: | :-: | :-: | :-: | :-- |
| [citations](https://github.com/RBoelter/citations) | Scopus and Crossref citations plugin | OJS | ✓ | ✓ | ✓ | ✓ | ✓ | [3.5.0.3](https://github.com/RBoelter/citations/releases/tag/v3_5_0-3) · 2026-12 |
| [mostViewed](https://github.com/RBoelter/mostViewed) | Most viewed articles plugin | OJS | ✓ | ✓ | ✓ |  |  | [3.2.0.1](https://github.com/RBoelter/mostViewed/releases/tag/v3_2_0-1) · 2020-11 |
| [announcementsBlock](https://github.com/RBoelter/announcementsBlock) | Sidebar block plugin that shows the latest announcements | OJS, OMP, OPS | ✓ | ✓ | ✓ | ✓ | ✓ | [3.5.0.1](https://github.com/RBoelter/announcementsBlock/releases/tag/v3_5_0-1) · 2026-09 |
| [socialFeedBlock](https://github.com/RBoelter/socialFeedBlock) | Mastodon and Bluesky sidebar block | OJS |  |  |  |  | ✓ | [3.5.0.1](https://github.com/RBoelter/socialFeedBlock/releases/tag/v3_5_0-1) · 2026-12 |
<!-- plugins:end -->
<sub>The table rebuilds itself every week from branches and releases. A ✓ means there is a
`stable-3_X` branch or a release for that OJS line. Issues and pull requests are welcome.</sub>

<br>

I also run [convert.boelter.dev](https://convert.boelter.dev), a collection of browser-based utilities for everyday developer and document tasks. I built it because pasting production tokens, internal SQL queries, or server logs into random web formatters is a bad habit. Everything runs locally in your browser tab without uploads or tracking.

| Area | Tools | What they do |
| :-- | :-- | :-- |
| **Documents** | [Markdown to Teams & Word](https://convert.boelter.dev/markdown-to-rich-text) · [Rich Text to Markdown](https://convert.boelter.dev/rich-text-to-markdown) · [Clean Up Text](https://convert.boelter.dev/clean-up-text) · [Text Diff Checker](https://convert.boelter.dev/compare-text) | Copy AI chat output cleanly into Office apps, convert formatted docs back to Markdown, strip broken PDF line breaks and hidden characters, or diff two texts by line and word. |
| **Data** | [JSON](https://convert.boelter.dev/json-formatter) · [YAML](https://convert.boelter.dev/yaml-formatter) · [TOML](https://convert.boelter.dev/toml-formatter) · [XML](https://convert.boelter.dev/xml-formatter) · [SQL Formatter](https://convert.boelter.dev/sql-formatter) | Format, validate, and convert between JSON, YAML (preserving comments), and TOML. Format XML and dialect-specific SQL for PostgreSQL, MySQL, MariaDB, T-SQL, and Oracle. |
| **Security** | [JWT Decoder](https://convert.boelter.dev/jwt-decoder) · [SSL Certificate & CSR Decoder](https://convert.boelter.dev/certificate-decoder) · [Log Redactor](https://convert.boelter.dev/log-redactor) | Inspect JWT claims and verify signatures locally against PEM, JWK, or JWKS. Read X.509 certificates without querying revocation servers, and mask API keys or IPs in logs before sharing. |
| **Encoding** | [Base64](https://convert.boelter.dev/base64) · [UUID v4 & v7](https://convert.boelter.dev/uuid-generator) · [QR Code Generator](https://convert.boelter.dev/qr-code-generator) | Encode and decode UTF-8 Base64 and base64url, generate or inspect timestamps in v7 UUIDs, and create static SVG/PNG QR codes for links and Wi-Fi without redirect tracking. |
| **Time** | [Cron Explainer](https://convert.boelter.dev/cron-expression) · [Unix Timestamp Converter](https://convert.boelter.dev/timestamp-converter) | Translate 5-to-7 field cron expressions into plain English with next run times, and convert Unix epoch timestamps and ISO 8601 dates across time zones. |

<sub>Enforced via strict Content-Security-Policy (`connect-src` locked down). Once a tool is loaded, you can switch on flight mode and keep working.</sub>

<br>

<p align="right">
  <img src="https://komarev.com/ghpvc/?username=RBoelter&label=views%2C%20including%20my%20own&color=555555&style=flat-square" alt="Profile views">
</p>
