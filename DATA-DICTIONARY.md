# Data dictionary

All files are UTF-8. CSV: comma, one head line, a cell is empty where nothing is known. JSON: `{title, version, licence, sources, rows}`, every value is text, except `days_moved` (a number); an empty cell is `null`. Dates are `YYYY-MM-DD`. Money has no currency sign and no thousands mark.

## paydays-2027

One row is one payment.

| Column | Meaning |
|---|---|
| `id` | Unique name of the payment |
| `country`, `country_name` | ISO code and English name |
| `calendar` | Short name of the calendar, for example `gb-pay-last-day-sc` |
| `kind` | Pay (a real employer), Pay by rule (a common rule, worked out), Pension, Child benefit, Benefit, Housing |
| `payment` | What is paid |
| `every` | How often: month, 2 weeks, 2 months, 3 months. `moves`: only the days that move are listed, so a day that is missing here is paid as usual, not skipped |
| `rule` | The rule in words, and what the calendar leaves out |
| `due` | The day the payment is due by the rule. Empty where the office names only the day itself |
| `date` | The day the money is paid or sent. A bank can show it later |
| `days_moved` | `date` minus `due`, in days |
| `why` | weekend, holiday, weekend+holiday, monday (Kela in Finland pays none on a Monday), office (the office moved it for another reason) |
| `basis` | named: the office names this day. worked out: we applied the rule |
| `source`, `source_2` | Official page for the rule or day, and for the holidays where that is another page |
| `checked` | Day we read the source |

Good to know: some calendars begin in late 2026 or end in early 2028, so that no payment around New Year is missing. `gb-benefits-moved` (State Pension and benefits) has no Christmas 2027, because GOV.UK has not published it; the Child Benefit lists do have it.

### The calendars

| `calendar` | What | Rows | From | To |
|---|---|---|---|---|
| `gb-benefits-moved` | GB: State Pension and benefits, England and Wales: days that move | 6 | 2026-12-31 | 2027-08-27 |
| `gb-child-benefit-moved-ew` | GB: Child Benefit, England and Wales: days that move | 6 | 2027-03-25 | 2027-12-24 |
| `gb-child-benefit-moved-sc` | GB: Child Benefit, Scotland: days that move | 10 | 2027-01-05 | 2027-12-24 |
| `gb-child-benefit-moved-ni` | GB: Child Benefit, Northern Ireland: days that move | 9 | 2026-12-30 | 2027-12-24 |
| `gb-social-security-scotland-moved` | GB: Social Security Scotland: days that move | 12 | 2026-12-31 | 2027-12-31 |
| `gb-pay-25-before-ewni` | GB: Pay on the 25th, or the working day before, England, Wales, Northern Ireland | 14 | 2026-12-24 | 2028-01-25 |
| `gb-pay-last-day-ewni` | GB: Pay on the last working day, England, Wales, Northern Ireland | 14 | 2026-12-31 | 2028-01-31 |
| `gb-pay-25-before-sc` | GB: Pay on the 25th, or the working day before, Scotland | 14 | 2026-12-24 | 2028-01-25 |
| `gb-pay-last-day-sc` | GB: Pay on the last working day, Scotland | 14 | 2026-12-31 | 2028-01-31 |
| `us-pay-federal` | US: Pay of federal employees (GSA payroll) | 27 | 2026-12-31 | 2027-12-30 |
| `us-railroad-retirement` | US: Railroad Retirement | 14 | 2026-12-01 | 2028-01-03 |
| `us-pay-15-before` | US: Pay on the 15th, or the business day before | 14 | 2026-12-15 | 2028-01-14 |
| `us-pay-last-day` | US: Pay on the last business day | 14 | 2026-12-31 | 2028-01-31 |
| `fr-pension-cnav` | FR: Basic pension (Cnav) | 12 | 2027-02-09 | 2028-01-07 |
| `fr-pension-agirc-arrco` | FR: Supplementary pension (Agirc-Arrco) | 12 | 2027-01-04 | 2027-12-01 |
| `fr-pension-alsace-moselle` | FR: Basic pension, Alsace-Moselle (Carsat) | 13 | 2027-01-04 | 2028-01-03 |
| `fr-pension-state` | FR: Pension of State civil servants | 12 | 2027-01-28 | 2027-12-23 |
| `nl-allowances` | NL: Allowances (toeslagen) | 13 | 2026-12-21 | 2027-12-20 |
| `jp-pension` | JP: Public pension | 8 | 2026-12-15 | 2028-02-15 |
| `dk-pension` | DK: State pension (folkepension) | 14 | 2026-12-30 | 2028-01-31 |
| `dk-youth-benefit` | DK: Child benefit, age 15 to 17 (ungeydelse) | 14 | 2026-12-18 | 2028-01-20 |
| `dk-child-benefit` | DK: Child benefit, up to age 14 (børneydelse) | 6 | 2026-10-20 | 2028-01-20 |
| `fi-child-benefit` | FI: Child benefit (lapsilisä) | 14 | 2026-12-23 | 2028-01-26 |
| `fi-national-pension` | FI: National pension and disability benefits (Kela) | 14 | 2026-12-07 | 2028-01-07 |
| `fi-guarantee-pension` | FI: Guarantee pension (Kela) | 14 | 2026-12-22 | 2028-01-21 |
| `fi-pensioner-housing` | FI: Housing allowance for pensioners (Kela) | 14 | 2026-12-04 | 2028-01-04 |
| `fi-housing` | FI: General housing allowance (Kela) | 14 | 2026-12-01 | 2028-01-03 |

## uk-april-2027

One row is one rate.

| Column | Meaning |
|---|---|
| `id` | Unique name of the rate |
| `kind` | benefit, pension, tax, wage, bill |
| `topic`, `item` | What it is |
| `headline` | yes for the 25 rates most people ask about |
| `unit` | GBP or percent |
| `per` | week, month, year, hour, flight; winter (paid once each winter), once (a single payment), lifetime (a limit for your whole life), first year (car tax of a new car). Empty for percentages and for sums without a period |
| `until_march_2027`, `from_april_2027` | Old and new rate |
| `change` | New minus old, in `unit`. For percent these are percentage points |
| `change_percent` | Change in percent. Empty for rates that are themselves a percentage, and where the old rate was 0 |
| `starts` | First day. `2027-04` where the office does not name the day |
| `applies_in` | Part of the United Kingdom |
| `status` | proposed (benefits, until Parliament agrees), provisional, announced, draft regulations (Scotland) |
| `source`, `where`, `checked` | Official page, place on it, day we read it |

Good to know:

- In Scotland the Adult Disability Payment, Child Disability Payment, Carer Support Payment and Pension Age Disability Payment take the place of the Personal Independence Payment, Disability Living Allowance, Carer's Allowance and Attendance Allowance.
- Fuel Duty is not here: it rises on 1 July 2027, not in April.
- The heads of GOV.UK's table of flight tax for 2027 to 2028 still said "1 April 2026" when we read it. We took the table for what its title says.

## uk-april-2027-still-to-come

| Column | Meaning |
|---|---|
| `item`, `per`, `applies_in` | What is missing |
| `until_march_2027` | The rate today |
| `known_so_far` | What is official already |
| `expected` | When the number should come, or when it came last year |
| `who` | Who decides |
| `source`, `checked` | Official page, day we read it |

## uk-public-pay-2026-27

One row is one point on an official pay scale, for one full-time job.

| Column | Meaning |
|---|---|
| `scale`, `scale_name` | The scale |
| `group`, `point`, `point_name` | Place on the scale |
| `pay_year` | Official yearly pay before anything comes off, in pounds |
| `pension_year` | What the member pays into the usual pension scheme |
| `income_tax_year` | Income Tax 2026-27 with the standard allowance |
| `national_insurance_year` | National Insurance of the employee |
| `net_year`, `net_month` | What is left, and a twelfth of it |
| `tax_region` | Scotland has its own Income Tax bands |
| `tax_year` | Always 2026-27, also where the scale itself is older |
| `pay_from` | Day this pay counts from |
| `pension_scheme` | The scheme used in the sum |
| `source`, `source_file`, `where`, `checked` | Official page, file, day we read it. `where` names the places for the whole scale, not for the single row |
| `note` | What to know before quoting the row |

Good to know:

- Not counted: student loans, extra hours, allowances, a second job, a pension other than the usual one.
- Teachers, police and health staff in Northern Ireland and police in England and Wales: the newest published table is from 2025. More can be owed since then.
- Scottish councils round the pension rate to a tenth of a percent, so a payslip can differ by up to 0.05 % of pay.
- Armed Forces members pay nothing into their pension. Tax is worked out with the bands of England; members who are Scottish taxpayers pay by the Scottish bands.
