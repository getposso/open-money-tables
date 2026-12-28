# When money comes, and how much: open tables for 2027

**For reporters:** the full new State Pension is set to go from £241.30 to £250.70 a week in April 2027. [281 British rates, old and new](data/uk-april-2027.csv), one official source each.<br>
**For programmers:** whoever is paid on the last working day gets the money for May 2027 on Friday 28 May, because Monday 31 May is a bank holiday in the United Kingdom. [342 paydays and benefit days in 7 countries](data/paydays-2027.csv), with the reason for every move.<br>
**For anyone comparing jobs:** a newly qualified nurse in England (band 5, £32,073) keeps £2,040 a month after pension, tax and National Insurance. [730 British public pay points after tax and pension](data/uk-public-pay-2026-27.csv).

Free for everything, also for work. Name the source: `Posso open tables, https://getposso.com/ (CC BY 4.0)`.

```python
import pandas as pd
april = pd.read_csv("data/uk-april-2027.csv")
print(april[april.headline == "yes"][["topic", "item", "until_march_2027", "from_april_2027", "per"]])
```

## What changes in April 2027

| | until March | from April | change | how firm |
|---|---|---|---|---|
| New State Pension, full rate, a week | £241.30 | £250.70 | +3.9 % | [proposed](https://www.gov.uk/government/publications/benefit-and-pension-rates-2027-to-2028/proposed-benefit-and-pension-rates-2027-to-2028) |
| Universal Credit, single, 25 or over, a month | £424.90 | £443.21 | +4.3 % | [proposed](https://www.gov.uk/government/publications/benefit-and-pension-rates-2027-to-2028/proposed-benefit-and-pension-rates-2027-to-2028) |
| Child Benefit, first child, a week | £27.05 | £28.00 | +3.5 % | [provisional](https://www.gov.uk/government/publications/rates-and-allowances-tax-credits-child-benefit-and-guardians-allowance/tax-credits-child-benefit-and-guardians-allowance) |
| Scottish Child Payment, a week | £28.20 | £29.20 | +3.5 % | [draft regulations](https://www.gov.scot/publications/draft-social-security-up-rating-miscellaneous-amendments-scotland-regulations-2027-policy-note/pages/8/) |
| Minimum wage, 21 and over, an hour | £12.71 | £13.21 | +3.9 % | [announced](https://www.gov.uk/national-minimum-wage-rates) |
| Income Tax on savings interest above the tax-free allowance, basic rate | 20 % | 24 % | +4 points | [announced](https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances) |
| Car tax, most cars since April 2017, a year | £200 | £210 | +5.0 % | [announced](https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances) |
| Personal allowance, a year | £12,570 | £12,570 | none | [announced](https://www.gov.uk/government/publications/budget-2026-overview-of-tax-legislation-and-rates-ootlar/annex-a-rates-and-allowances) |

TV licence, energy price cap, Council Tax and two student loan thresholds are not known yet. [What is missing and when it is expected](data/uk-april-2027-still-to-come.csv).

## The tables

Each one is there as CSV and as JSON, with the same content.

| Table | Rows | What is in it |
|---|---|---|
| [paydays-2027](data/paydays-2027.csv) | 342 | Pay, pensions, child benefit and other benefits: the day due, the day paid, why it moved. United Kingdom, United States, France, Netherlands, Denmark, Finland, Japan |
| [uk-april-2027](data/uk-april-2027.csv) | 281 | Benefits, pensions, minimum wage, tax, car tax, flight tax, student loans: old, new, change |
| [uk-april-2027-still-to-come](data/uk-april-2027-still-to-come.csv) | 5 | What the April table cannot say yet |
| [uk-public-pay-2026-27](data/uk-public-pay-2026-27.csv) | 730 | Teachers, NHS, doctors, police, prison officers, Armed Forces, councils in Scotland, civil service: pay, pension, tax, National Insurance, what is left |

Every column is explained in [DATA-DICTIONARY.md](DATA-DICTIONARY.md). Every source, its day and its licence is in [SOURCES.md](SOURCES.md).

## Read this before you quote a number

- **How firm is it?** `announced`: published as decided. `proposed`: benefits and pensions, until Parliament agrees. `provisional`: the office itself says so. `draft regulations`: Scotland, until its Parliament agrees.
- **Four pay scales are from 2025**, because no newer one is published: police in England and Wales, and police, teachers and health staff in Northern Ireland. The column `note` says so in every row. Resident doctors: the figures come from the Government offer that was accepted.
- **A payday is the day the money is sent.** A bank can show it later, and your employer can have its own rule.
- **After tax** means after pension, Income Tax and National Insurance, for one full-time job without a student loan.

## Check it yourself

```
python3 scripts/check.py
```

It needs Python 3.8 and nothing else. It compares CSV with JSON, works out every change, every moved day, and the tax on all 730 pay points again. On 28 December 2026 a second program of ours also found every April rate and every pay amount again in its official source.

Found a mistake, or a question before you print? Open an issue, or write to support@getposso.com.

## On the web

- [Payday calendar](https://getposso.com/open/): 14 countries, to add to your own calendar
- [Public pay after tax](https://getposso.com/pay/), and [any salary after tax](https://getposso.com/pay/after-tax/)
- [Read a British payslip](https://getposso.com/payslip/)

Made by [Posso](https://getposso.com/), the budget app that looks ahead. The offices named here have nothing to do with it and have not approved it.
