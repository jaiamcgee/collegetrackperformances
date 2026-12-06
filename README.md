# College Track Performances 
ZZZ Let's put our names on this.  I'm always suspicious of anything someone writes and doesn't put their name on ZZZ
ZZZ Make the title more descriptive of what is done in the report ZZZ



ZZZ  Give a statement about the goals and motivation. "In this paper we....." ZZZ
We examined how women’s outdoor track and field performance varied across athletes’ college years at 20 universities from 2016 through 2026. We focused on the 100-meter hurdles (100H), 400-meter hurdles (400H), 400 meters (400m), and long jump. We summarized season bests by reported class and used regression to estimate how season bests differed across outdoor eligibility years. We also tested whether eligibility year helped predict a returning athlete’s next recorded season best.  ZZZ In a sentence or two describe what the reader should expect from the rest of the report. To quote an old friend of mine: a data analysis is not a mystery novel.  Be up front about the results.ZZZ

## Data and school selection

We selected five universities from each of four Division I conferences: the ACC, Big Ten, Big 12, and SEC. We chose these universities because we considered them among the strongest track and field programs in their respective conferences. Using five universities per conference gave each conference equal representation by school. The findings therefore describe athletes at these selected universities. Conference labels follow our project groupings and may differ from a university’s conference membership in some seasons.

<a id="school-selection"></a>

**Table 1: ZZZ**
| Conference | Selected schools | Annual file |
| --- | --- | --- |
| ACC | Clemson, Duke, Florida State, Stanford, Virginia | `data/processed/acc_YYYY.csv` |
| Big Ten | Illinois, Nebraska, Oregon, USC, Washington | `data/processed/bigten_YYYY.csv` |
| Big 12 | Arizona, Baylor, BYU, Iowa State, Texas Tech | `data/processed/big12_YYYY.csv` |
| SEC | Alabama, Florida, Georgia, Kentucky, South Carolina | `data/processed/sec_YYYY.csv` |

We collected results from the [Track & Field Results Reporting System (TFRRS)](https://www.tfrrs.org/) by school, season, and event. The [raw files](https://github.com/jaiamcgee/collegetrackperformances/tree/main/data/raw) contain school-by-year records where available. The [processed files](https://github.com/jaiamcgee/collegetrackperformances/tree/main/data/processed) combine records by conference and year, with separate event files under [by_event](https://github.com/jaiamcgee/collegetrackperformances/tree/main/data/processed/by_event).

The ACC and SEC audits ZZZ did we do an audit?ZZZ compared previously sourced records with the rebuilt TFRRS files using athlete, school, event, and meet details. Older entries without a source link were omitted. Previously sourced entries without a match were kept and labeled `legacy_source_needs_review`. These records could contribute a season best if their mark was valid. The flag identifies records whose athlete, meet, date, and mark still need confirmation against the linked result or an official meet result. The annual reports record the number of matches, retained entries, and omitted entries. [ACC audit](https://github.com/jaiamcgee/collegetrackperformances/blob/main/data/processed/acc_2016_2026_audit.csv) and [SEC audit](https://github.com/jaiamcgee/collegetrackperformances/blob/main/data/processed/sec_2016_2026_audit.csv).

We excluded results without a valid time or distance, including unfinished races and foul jumps. We then selected the fastest recorded race or farthest recorded jump for each athlete, event, and outdoor season. We retained wind-assisted marks. Some wind and round information was missing. An athlete could have a faster race or longer jump at a meet missing from our files, so a season best here is the best mark we observed.

Coverage was especially sparse in 2020. The NCAA canceled its remaining winter and spring championships in March 2020 during the COVID-19 pandemic, and conferences suspended spring competition. In our annual files, the ACC, Big 12, and SEC had no 2020 results and the Big Ten had two marks, both from USC at the March 7 Beach Opener. The 2026 files reflect the results available when we collected the data. [NCAA Board of Governors report](https://ncaaorg.s3.amazonaws.com/committees/d2/mc_mgmt/Apr2020D2MC_Agenda.pdf).

## Season-best counts, averages, and plots

[Table 2](#event-counts) counts athlete-event-season marks by conference group and the reported class attached to each mark. The Big 12 contributed the most marks (889) and the SEC the fewest (641). First-year marks were the largest class group overall (923), and 22 marks had an unknown reported class. A single athlete can contribute marks in multiple events or seasons. Counts reflect participation and the results we collected.

<a id="event-counts"></a>

**Table 2. Counts of recorded season bests by conference group and reported class**

| Conference | First-year | Sophomore | Junior | Senior | Unknown | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ACC | 199 | 201 | 185 | 171 | 4 | 760 |
| Big Ten | 229 | 227 | 174 | 151 | 10 | 791 |
| Big 12 | 285 | 204 | 219 | 173 | 8 | 889 |
| SEC | 210 | 145 | 164 | 122 | 0 | 641 |
| **Total** | **923** | **777** | **742** | **617** | **22** | **3,081** |

[Table 3](#event-averages) shows the average season best by reported class. Average times were faster in each successive class for all three running events. The average long jump rose from 5.71 meters for first-year athletes to 6.00 meters for seniors. The athletes represented in each class can differ, so these are group averages. The descriptive tables and figures summarize the original collection by reported class or recorded season. The regression uses eligibility year and applies the exclusions described in Methods.

<a id="event-averages"></a>

**Table 3. Average recorded season bests by reported class**

| Reported class | 100H (s) | 400H (s) | 400m (s) | Long jump (m) |
| --- | ---: | ---: | ---: | ---: |
| First-year | 14.24 | 61.53 | 56.05 | 5.71 |
| Sophomore | 14.00 | 60.52 | 55.33 | 5.85 |
| Junior | 13.90 | 59.83 | 54.82 | 5.94 |
| Senior | 13.70 | 58.96 | 54.65 | 6.00 |

Each dot in Figures 1–4 shows an athlete’s best recorded mark for one event and season. Year 1 is the earliest outdoor season recorded for that athlete across the four events. A line connects consecutive seasons for the same athlete within the same event, and a gap indicates a season without a recorded mark for that event. The color follows the conference group of the athlete’s first plotted mark in that event. Downward lines indicate faster races, and upward lines indicate longer jumps.

[Figure 1](#fig-100h) shows many 100H performances clustered around 13–15 seconds, with lines moving in both directions. The y-axis is limited to 12–17 seconds to make the main cluster readable. Marks outside that range are beyond the visible panel.

<a id="fig-100h"></a>

![100-meter hurdles athlete season bests](figures/100h_season_bests.png)

*Figure 1. Recorded 100-meter hurdles season bests by athlete.*

[Figure 2](#fig-400h) shows several athletes moving from above 65 seconds toward the cluster around 60 seconds. Other athletes’ times increase between recorded seasons.

<a id="fig-400h"></a>

![400-meter hurdles athlete season bests](figures/400h_season_bests.png)

*Figure 2. Recorded 400-meter hurdles season bests by athlete.*

In [Figure 3](#fig-400m), most 400-meter marks fall between roughly 50 and 60 seconds. Many paths are flat or slope downward, and a few move sharply upward.

<a id="fig-400m"></a>

![400-meter athlete season bests](figures/400m_season_bests.png)

*Figure 3. Recorded 400-meter season bests by athlete.*

In [Figure 4](#fig-longjump), many long jumps cluster around 5.5–6.5 meters. Several athletes jump farther across the first few recorded seasons, while other paths remain flat or decline. Later years in all four plots have fewer observations.

<a id="fig-longjump"></a>

![Long jump athlete season bests](figures/long_jump_season_bests.png)

*Figure 4. Recorded long jump season bests by athlete.*

## Methods

### Preparing the regression data

We modeled season bests to estimate the size of the performance differences across outdoor eligibility years and to see how well those differences predicted future marks. Outdoor eligibility year is the numbered year of an athlete’s outdoor competition eligibility. Reported class describes where the athlete was listed in school and can differ from outdoor eligibility.

We reused linked athlete IDs where the project had already matched name variants or transfers. Where a reviewed ID was unavailable, the preparation grouped records by athlete name. When a name appeared at multiple universities in the same season and the records could not be linked confidently, the affected group was excluded. For eligibility, we used a previously reviewed value for the same athlete and season where available. Otherwise, we used a consistent recorded outdoor class year as a proxy. We excluded cases with unresolved eligibility and cases without a valid mark.

We spot-checked a documented conflict against USC’s 2016 roster and the TFRRS outdoor qualifying list. The TFRRS list identifies Amalie Iuel of USC as Year 3 for the 56.37-second 400H mark, supporting the reviewed Year 3 assignment even though one project record labeled that mark Year 4. Systematic roster verification of the remaining name matches and eligibility values is incomplete. In the prepared data, 314 of the 400H rows, 950 of the 400m rows, and 563 of the long jump rows used the consistent source-year proxy. [USC 2016 roster](https://usctrojans.com/sports/track-and-field/roster/2016) and [TFRRS outdoor qualifying list](https://www.tfrrs.org/archived_lists/1686/2016_NCAA_Div._I_West_Outdoor_Qualifying_%28FINAL%29).

The prepared datasets contain 3,051 athlete-event-season records across the four events. Both main 100H regressions exclude one unusually slow 2024 result that was the athlete’s sole 100H mark in our files for that season. We retained the athlete’s other seasons and left the source record intact. [Table 4](#analysis-counts) shows the prepared and fitted totals.

<a id="analysis-counts"></a>

**Table 4. Prepared records and records used in the main regressions**

| Event | Prepared dataset | Main OLS models |
| --- | --- | --- |
| 100-meter hurdles | 705 | 704 |
| 400-meter hurdles | 501 | 501 |
| 400 meters | 984 | 984 |
| Long jump | 861 | 861 |
| Total | 3,051 | 3,050 |

ZZZ Why is there a difference here between the two columns in Table 4ZZZ

### Two ordinary least squares models

We fit two ordinary least squares (OLS) regressions separately for each event. OLS estimates the coefficients that minimize the sum of squared differences between the observed and fitted outcomes. 
ZZZ explain why we used the 'original-scale' model and the 'log-scale' model.  
The original-scale model uses seconds for races and meters for long jump. Its year coefficients are differences in mean season bests. The log-scale model uses the natural logarithm of the same marks so that year differences can be expressed proportionally. We convert a log-scale coefficient `b` to a percentage with `100 × (exp(b) − 1)`. This compares the geometric means of the two eligibility-year groups.

ZZZ Why are we using the geometric mean?  Explain that to your readers ZZZ
In both models, Year 1 is the reference, and the indicators for Years 2, 3, and 4 each have their own coefficient. For example, the Year 3 coefficient compares Year 3 with Year 1. The original-scale intercept is the Year 1 mean, and exponentiating the log-scale intercept gives the Year 1 geometric mean.

```text
Outcome = intercept + b2 × Year2 + b3 × Year3 + b4 × Year4 + error
```

The earlier notebook used a mixed-effects regression. ZZZ Not sure the reader knows that the earlier notebook was ZZZ.  ZZZ What is a mixed effects model ZZZ
A mixed-effects model includes a shared relationship for eligibility year and an athlete-specific intercept, which lets athletes start from different typical performance levels. In the revised OLS models, each year group has one fitted value for an event and scale. Because an athlete can contribute multiple seasons, we clustered the standard errors by athlete for the 95% confidence intervals. Clustering accounts for possible dependence in the uncertainty estimates. The coefficients describe differences between the observed eligibility-year groups and can reflect differences in which athletes competed in each year.

We report R²  to show how much variation eligibility year explains on each model’s fitted scale. For prediction, we trained on earlier seasons and tested on the next season, advancing one year at a time. ZZZ Not sure that prediction was a goal here.  ZZZ We compared both models with a baseline that predicts a returning athlete will repeat their most recent recorded season best. All three methods were scored on the same returning-athlete records using mean absolute error (MAE) in seconds or meters. We converted log-model predictions back to the original scale using a correction estimated from the training residuals.

## Results

ZZZ A paragraph here about what results you are going to give in this section ZZZ

ZZZ Explain the reason for going through both the original scale and the log scale results for all events ZZZ

### Eligibility-year coefficients

[Table 5](#model-coefficients) shows each year’s estimated difference from Year 1 and the approximate 95% confidence interval for the Year 4 comparison. Negative differences mean faster race times, and positive differences mean longer jumps. Start with the Year 4 column to compare the size of the difference across events.  ZZZ Not sure about start with the Year 4 vs. 1 columnZZZ

<a id="model-coefficients"></a>

**Table 5. Estimated differences from first-year outdoor eligibility**

| Event | Model | Year 2 vs. 1 | Year 3 vs. 1 | Year 4 vs. 1 | 95% interval for Year 4 |
| --- | --- | --- | --- | --- | --- |
| 100-meter hurdles | Original scale | −0.269 s | −0.512 s | −0.580 s | −0.736 s to −0.424 s |
| 100-meter hurdles | Log scale | −1.86% | −3.53% | −3.98% | −5.03% to −2.92% |
| 400-meter hurdles | Original scale | −1.001 s | −1.678 s | −2.538 s | −3.263 s to −1.814 s |
| 400-meter hurdles | Log scale | −1.60% | −2.75% | −4.09% | −5.22% to −2.94% |
| 400 meters | Original scale | −0.660 s | −1.279 s | −1.409 s | −1.888 s to −0.931 s |
| 400 meters | Log scale | −1.15% | −2.25% | −2.49% | −3.32% to −1.65% |
| Long jump | Original scale | +0.134 m | +0.241 m | +0.296 m | +0.211 m to +0.382 m |
| Long jump | Log scale | +2.44% | +4.35% | +5.29% | +3.73% to +6.87% |


Both models estimated better season bests in each successive eligibility-year group across all four events. On the original scale, ZZZ estimated mean ZZZ Year 4 was about 0.58 seconds faster in 100H, 2.54 seconds faster in 400H, and 1.41 seconds faster in the 400 meters. Year 4 long jump marks were about 30 centimeters farther. On the log scale, the Year 4 differences were about 4.0%, 4.1%, and 2.5% faster in the three races and 5.3% farther in long jump. In the 400 meters, most of the estimated difference appeared by Year 3, with a smaller improvement from Year 3 to Year 4.
ZZZ More explanation and interpretation of the output from this table. ZZZ

## Model Fit and Prediction Results
We used the first year of eligibility as the starting point for comparing season-best performances across eligibility years. Table 5 shows the Year 1 estimates from both models. For example, in the 100-meter hurdles, the Year 1 estimate was 14.26 seconds in the original model and 14.23 seconds in the log model after converting it back to seconds. The original model describes differences in seconds or meters, while the log model lets us describe those differences as percentages.  ZZZ Why show readers both.  Need to explain to them why ZZZ

We used R² to see how much of the variation in season-best performances each model explained. Across the four events, eligibility year explained about 4% to 8% of the variation. It explained the most for the 400-meter hurdles and the least for the 400 meters. This means athletes in the same eligibility year could still have very different season-best results.

We also tested how well the models predicted season bests in later seasons. As shown in Table 6, using a returning athlete’s most recent recorded season best gave the lowest average prediction error in all four events. For example, in the 400-meter hurdles, this method was off by about 1.49 seconds on average, while both regression models were off by about 2.42 seconds. For the returning athletes in our study, their own past performance predicted their next recorded season best more accurately than eligibility year alone.
**Table 6. Year 1 fitted values and model R²**

| Event | Original-scale Year 1 mean | Log-scale Year 1 geometric mean | Original-scale R² | Log-scale R² |
| --- | --- | --- | --- | --- |
| 100-meter hurdles | 14.26 s | 14.23 s | 0.068 | 0.069 |
| 400-meter hurdles | 61.52 s | 61.44 s | 0.080 | 0.082 |
| 400 meters | 56.07 s | 55.99 s | 0.041 | 0.041 |
| Long jump | 5.70 m | 5.68 m | 0.060 | 0.061 |

ZZZ Verify the numbering of the tables ZZZ

The most recent recorded season best had the lowest test MAE in all four events ([Table 7](#model-accuracy)). ZZZ Explain what MAE is and why you are using it ZZZ.  For example, in the 400H it missed by about 1.49 seconds on average, compared with about 2.42 seconds for either regression. The original and log models gave nearly identical prediction errors in each event. For returning athletes in this sample, their own earlier results predicted their next recorded season best more accurately than eligibility year alone.


ZZZ Is the table below prediction error or just model error.    ZZZ
<a id="model-accuracy"></a>

**Table 7. Later-season mean absolute prediction error among returning athletes**

| Event | Test records | Original-scale OLS | Log-scale OLS | Most recent recorded result |
| --- | --- | --- | --- | --- |
| 100-meter hurdles | 313 | 0.635 s | 0.635 s | 0.314 s |
| 400-meter hurdles | 229 | 2.418 s | 2.418 s | 1.487 s |
| 400 meters | 411 | 2.071 s | 2.073 s | 1.157 s |
| Long jump | 401 | 0.343 m | 0.342 m | 0.219 m |

### Diagnostic findings that affected interpretation

ZZZ Need more explanation of this paragraph.  What diagnostics were used.  What did they tell you. ZZZ
The 400H regressions still missed several unusually slow marks, and the log transformation left a visible upper tail. The long jump log model had larger departures in the lower tail than the original-scale model. After excluding the extreme 100H record, the Year 4 estimate still indicated faster times. A second check flagging unusually large residuals across all four events also preserved the direction of every Year 4 estimate. The [appendix](#appendix) contains the plots, criteria, and numerical comparisons.

## Conclusion

We collected women’s outdoor track and field results for four events from 20 universities, selected each athlete’s best recorded mark per event and season, and summarized those marks by reported class. We then fit original-scale and log-scale OLS regressions to estimate differences by outdoor eligibility year and tested both on later seasons.

Year 4 marks were faster or farther than Year 1 marks in all four events, and the direction held after screening unusually large residuals. Eligibility year explained a modest share of performance variation. A returning athlete’s most recent recorded mark predicted their next season better than either regression. These are group-level associations. Uneven meet coverage, the selected universities, and unresolved eligibility and identity checks limit how precisely we can interpret the differences or apply them to other athletes.
ZZZ More in this section.  Summarize the full process and conclusions.  How would you use these results as a coach.  Explain the importance of these results to your reader. ZZZ

<a id="appendix"></a>

## Appendix

### Residual checks

A residual is the observed outcome minus the fitted outcome on the model’s scale. A positive residual means a slower race or farther jump than fitted. We checked signed residuals against fitted values for unusually large misses, inspected a normal Q–Q plot for tail departures, and plotted the square root of the absolute standardized residual against the fitted value to compare error spread. The four vertical bands in the fitted-value plots correspond to the four eligibility-year fitted values. In the earlier mixed-effects workflow, the Q–Q plot used the fitted within-athlete covariance to whiten the residuals. Here OLS fits a constant-variance working model, so the normal Q–Q plot uses leverage-standardized OLS residuals. Athlete clustering is used for the coefficient intervals.

[Table A1](#diagnostic-summary) reports the Q–Q alignment and largest standardized residual for each model. A correlation closer to 1 means a straighter Q–Q plot overall. Individual points in the tails can still depart from the line.

<a id="diagnostic-summary"></a>

**Table A1. Residual checks for the main OLS models**

| Event | Q–Q correlation, original | Q–Q correlation, log | Maximum absolute standardized residual, original | Maximum absolute standardized residual, log |
| --- | --- | --- | --- | --- |
| 100-meter hurdles | 0.9749 | 0.9832 | 3.85 | 3.52 |
| 400-meter hurdles | 0.9846 | 0.9909 | 5.17 | 4.71 |
| 400 meters | 0.9910 | 0.9945 | 3.72 | 3.47 |
| Long jump | 0.9969 | 0.9913 | 3.77 | 4.20 |

[Figure A1](#fig-diag-100h). The 100H log fit has better overall Q–Q alignment after the extreme 2024 result is excluded, though some slower marks still sit well above their fitted values.

<a id="fig-diag-100h"></a>

![100-meter hurdles OLS residuals versus fitted, normal Q–Q, and spread versus fitted](figures/100h_regression_diagnostics.png)

*Figure A1. 100-meter hurdles residual diagnostics on the original and log scales.*

[Figure A2](#fig-diag-400h). The 400H plots show an upper tail on both scales. The largest error is in the positive direction, where an observed time was slower than fitted.

<a id="fig-diag-400h"></a>

![400-meter hurdles OLS residuals versus fitted, normal Q–Q, and spread versus fitted](figures/400h_regression_diagnostics.png)

*Figure A2. 400-meter hurdles residual diagnostics on the original and log scales.*

[Figure A3](#fig-diag-400m). The 400-meter fits show mild departures in the tails. Logging changes the size of the largest standardized error only modestly.

<a id="fig-diag-400m"></a>

![400 meters OLS residuals versus fitted, normal Q–Q, and spread versus fitted](figures/400m_regression_diagnostics.png)

*Figure A3. 400 meters residual diagnostics on the original and log scales.*

[Figure A4](#fig-diag-long_jump). The long jump log fit has a more pronounced lower tail and a larger maximum standardized residual. The most negative misses are shorter jumps than fitted.

<a id="fig-diag-long_jump"></a>

![Long jump OLS residuals versus fitted, normal Q–Q, and spread versus fitted](figures/long_jump_regression_diagnostics.png)

*Figure A4. Long jump residual diagnostics on the original and log scales.*

### Outlier sensitivity

For the sensitivity refit, we flagged an athlete-season if its absolute standardized residual exceeded 3 in either main OLS model. We removed the same flagged rows from both scales within each event for one refit, kept the athlete’s remaining seasons, and used no replacement marks. The 100H sensitivity screen started after the removal of the unusually slow 2024 result. In the original-scale 100H fit, removing that one mark reduced the largest standardized residual from 16.86 to 3.85 and changed the estimated Year 3 difference from 0.39 seconds faster to 0.51 seconds faster. The Year 4 point estimate stayed at 0.58 seconds faster. As [Table A2](#sensitivity) shows, this flagged 26 additional records across the four events. All Year 4 differences kept their original direction. The threshold identifies marks that are unusual relative to the model.

<a id="sensitivity"></a>

**Table A2. Year 4 estimates before and after the additional residual screen**

| Event | Additional records flagged | Original scale, main → refit | Log scale, main → refit |
| --- | --- | --- | --- |
| 100-meter hurdles | 9 | -0.580 s → -0.560 s | -3.98% → -3.86% |
| 400-meter hurdles | 3 | -2.538 s → -2.448 s | -4.09% → -3.96% |
| 400 meters | 7 | -1.409 s → -1.356 s | -2.49% → -2.40% |
| Long jump | 7 | +0.296 m → +0.293 m | +5.29% → +5.22% |

### Data fields and analysis files

[Table A3](#data-fields) describes fields in the source and processed CSVs. These fields record the competition setting and provide details needed to review an individual result. Some entries are missing when the source did not provide the information.

<a id="data-fields"></a>

**Table A3. Additional fields in the project data**

| Other fields | What they show |
| --- | --- |
| `unit`, `indoor_outdoor` | Unit of measurement and competition setting |
| `meet`, `meet_date`, `round`, `place`, `wind` | Competition details, when available |
| `birth_date`, `age_at_meet` | Birth date and age, when reliably sourced |
| `source_url`, `data_status` | Source link and review status |

The [repository scripts](https://github.com/jaiamcgee/collegetrackperformances/tree/main/scripts) rebuild and audit the ACC and SEC annual files. The revised analysis was run on the prepared athlete-season snapshot embedded in the [original regression notebook](https://github.com/jaiamcgee/collegetrackperformances/blob/main/All_events_regression_model_checks-2-2.ipynb). The accompanying `ols_analysis.py` reproduces the revised fits and diagnostics. Run `python ols_analysis.py PATH_TO_NOTEBOOK` from the extracted folder (the summary is printed and the diagnostic figures are regenerated) with NumPy, pandas, SciPy, and Matplotlib installed.
