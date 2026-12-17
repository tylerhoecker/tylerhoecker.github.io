---
permalink: /research/risk/
title: "Wildfire risk and fire planning"
header:
  teaser: /assets/images/research/cwi_burn_days_maps.jpg
description: "Seasonal hazard, structure exposure modeling, validation against observed fires, and prescribed-fire opportunity analysis."
---

Agencies use risk models to decide where to spend mitigation money, but few of those models have been checked against later fires. At Pyrologix and Vibrant Planet I build structure exposure and risk models and measure how well they discriminate exposed from unexposed structures in subsequent fires. The same fire-behavior and weather models can also describe fire under the conditions a manager actually faces in a given season, including when it is safe to burn on purpose.

## Testing structure exposure against later fires

We scored the Structure Exposure Score (SES), mapped for 2017 landscape conditions, against fires that burned across the western US from 2017 to 2022. Exposed structures had mean SES values 79% higher than unexposed structures. Mean per-fire AUC was 0.83 and overall AUC was 0.76. The gap between the two comes from fires that moved from wildlands into towns, where exposure is hardest to predict. Burn probability alone performed about as well as SES, so it is enough where the pattern of exposure is the question. SES is the better choice where the magnitude of exposure matters. Ember load alone also separated exposed from unexposed structures (per-fire AUC 0.76), consistent with the role of embers in structure loss. Full results are in the [preprint](https://doi.org/10.31223/x5b78z).

{% include figure image_path="/assets/images/research/ses_validation.jpg" alt="Distributions of SES for exposed and unexposed structures, and per-fire AUC plotted against mean SES" caption="SES separates exposed from unexposed structures (B), and prediction is strongest in fires with high mean exposure (C). From Hoecker et al. 2026, EarthArXiv preprint, CC BY-NC." %}

## Fire behavior for the season you're planning in

Most risk assessments simulate fire under the high-spread weather that drives the most damaging wildfires. That is the right lens for multi-year planning, but it says little about the fire a manager would see in May, or on an ordinary August afternoon. We classified hourly weather from 2011 to 2023 into the 216 wind and fuel-moisture scenarios that WildEST, Pyrologix's fire-behavior modeling utility, simulates, at 120-m resolution, and weighted each scenario's simulated intensity by how often it actually occurs in each month.

{% include figure image_path="/assets/images/research/seasonal_scenario_weighting.jpg" alt="Diagram: scenario frequency weights times scenario fire intensity, summed into a scenario-weighted hazard layer" caption="Scenario-weighted hazard: the observed frequency of each weather scenario, multiplied by the fire intensity simulated under it and summed cell by cell." %}

The choice of conditions can flip the answer. For a birding viewshed, simulated fire under seasonally typical conditions produces a net benefit in every month from April through November. Under the high-spread conditions used in standard risk assessments, the same fire produces a net loss.

{% include figure image_path="/assets/images/research/seasonal_vs_high_spread.jpg" alt="Monthly distributions of net value change for a birding viewshed under seasonally typical and high-spread conditions" caption="Net value change in a birding viewshed by month, under seasonally typical conditions (left) and high-spread conditions (right). From a 2025 Association for Fire Ecology talk." %}

## When can managers burn?

Prescribed fire is limited by terrain and access, fire behavior, weather, fire danger, and crews, and each constraint binds at different times and places. Across the 3.2-million-acre Central Washington Initiative landscape, a Wildfire Crisis Strategy priority landscape on and around the [Okanogan-Wenatchee National Forest](https://www.fs.usda.gov/r06/okanogan-wenatchee), we modeled every hour from 2011 to 2023 and calibrated access and safety thresholds against about 4,900 observed prescribed burns.

Two-thirds of burnable ground (68%, 2.1 million acres) is near a road, away from structures, and gentle enough to burn. That footprint contains 87% of the area burned in the observed prescribed fires. On that ground, an average location has a burn window on 211 days a year, defined as at least 3 consecutive afternoon hours with simulated flame length of 12 ft or less. Requiring a second window the next day for mop-up leaves 182 days. Requiring fire danger that is low or falling leaves 126. The fire-danger requirement removes the most days, 31% of those remaining, and shifts the best burning from July and August to April, May, and October, the months when most prescribed burning happens.

{% include figure image_path="/assets/images/research/cwi_burn_days.jpg" alt="Monthly burn days per location, split into burnable days with and without crews available and days lost to each filter, with a month-by-stage heatmap" caption="Burn days per location by month, 2011–2023. (A) Burnable days split by whether regional crews were free that day, with days lost to fire danger and to the mop-up requirement stacked above. (B) Days surviving each filter: 211, 182, 126, and 86 a year." %}

{% include figure image_path="/assets/images/research/cwi_burn_days_maps.jpg" alt="Maps of burn days in each location's best month at three constraint levels" caption="Burn days in each location's best month as constraints stack up: burn windows (mean 28.8), plus a next-day window (27.7), plus low or falling fire danger (19.5). Lower row zooms on the Wenatchee–Leavenworth–Entiat corridor." %}

Crews are the last constraint. Of the 126 burnable days, 86 (69%) fall on days when fewer than 10 Northwest crews are committed to wildfires. Nearly all spring opportunity is free of that conflict, and almost none in August is. Weather and terrain are not what limits prescribed fire in this landscape.

{% include figure image_path="/assets/images/research/cwi_workforce.jpg" alt="Monthly opportunity days split by suppression commitment, with mean committed crews" caption="Opportunity days by month, split by Northwest suppression commitment on the same day (IMSR, 2015–2023). Spring is conflict-free, August almost fully committed, and October is the release window." %}

Thinning adds opportunity where flame length is the binding limit. Where fuels change, treatment adds about 13 burnable days a year, and it raises the wind speed at which flame length reaches 12 ft by 8.5 to 10.5 mph. Half the added hours are concentrated in about 81,000 acres.

{% include figure image_path="/assets/images/research/cwi_treatment.jpg" alt="Map of prescribed-fire hours added by thinning over existing opportunity" caption="Prescribed-fire hours added by thinning (colors) over existing opportunity under no action (grey)." %}

## Decision support

At Vibrant Planet I develop the fire modeling and risk analyses behind our [wildfire planning platform](https://vibrantplanet.com/platform), which lets planners compare treatment scenarios by how much they reduce hazard and exposure to the things people care about. The platform's design is described in [Safford et al. (2025)](https://doi.org/10.1016/j.ecolmodel.2025.111464) in *Ecological Modelling*. In 2026, [CAL FIRE began deploying it](https://vibrantplanet.com/insights/cal-fire-and-vibrant-planet-a-statewide-partnership-to-transform-wildfire-planning) across all 21 of its Units and six Contract Counties to build and track Unit Fire Plans ([LinkedIn](https://www.linkedin.com/feed/update/urn:li:share:7457116097776078849/)). For the Amador-El Dorado Unit, the platform evaluated 2 million acres and identified about 117,000 acres, roughly 6% of the area, where treatment would capture more than half of the modeled risk reduction ([LinkedIn](https://www.linkedin.com/feed/update/urn:li:activity:7509277127381405699/)).

{% include figure image_path="/assets/images/research/vp_platform.jpg" alt="Map of treatment projects with a panel comparing pre- and post-treatment outcomes" caption="Comparing treatment scenarios in the Vibrant Planet platform. Image: Vibrant Planet." %}

I also contribute to a decision model for when and where to use fire as a management tool ([Russell et al. 2024](https://doi.org/10.1016/j.crsus.2024.100125), *Cell Reports Sustainability*).

## Publications

{% include pub-list.html ids="W7163695392,W7117542802,W4400014898" %}
