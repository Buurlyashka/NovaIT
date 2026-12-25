# NovaIT — Outbound Campaign Hourly Report

Скрипт `campaign_report.py` читає CSV з `attachments/case4_outbound_campaign_hourly.csv` та виводить у консоль:
- години, де `abandon_rate_pct` перевищує `3`;
- години, де `avg_talk_time_sec` відхиляється від медіани по всіх годинах більш ніж на `40%`.

## Запуск
```bash
python campaign_report.py
Set-Location C:\Users\Admin\Desktop\NovaIT\NovaIT
git checkout feature/report

@'
# NovaIT — Outbound Campaign Hourly Report

Скрипт `campaign_report.py` читає CSV з `attachments/case4_outbound_campaign_hourly.csv` та виводить у консоль:
- години, де `abandon_rate_pct` перевищує `3`;
- години, де `avg_talk_time_sec` відхиляється від медіани по всіх годинах більш ніж на `40%`.

## Запуск
```bash
python campaign_report.py
Set-Location C:\Users\Admin\Desktop\NovaIT\NovaIT
git checkout feature/report

@'
# NovaIT — Outbound Campaign Hourly Report

Скрипт `campaign_report.py` читає CSV з `attachments/case4_outbound_campaign_hourly.csv` та виводить у консоль:
- години, де `abandon_rate_pct` перевищує `3`;
- години, де `avg_talk_time_sec` відхиляється від медіани по всіх годинах більш ніж на `40%`.

## Запуск

Базовий запуск:
    python campaign_report.py

З явним шляхом до файлу:
    python campaign_report.py attachments/case4_outbound_campaign_hourly.csv
